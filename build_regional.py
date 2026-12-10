"""Écrit site/france.json : détail Nord-Est de la France (0,1°, pas de 3 h, jusqu'à +120 h) pour
ECMWF et GFS (repris de site/data.json), AROME et ARPEGE (Météo-France, open data) et ICON-EU (DWD).

Usage : python build_regional.py [--data site/data.json] [--out site/france.json] [--max-step 120]
Chaque modèle utilise son dernier run complet ; les échéances hors de sa portée restent vides (NaN, octet 255).
Un modèle indisponible n'arrête pas le script : il est simplement absent du fichier.
"""
import argparse, base64, json, os, re, sys, tempfile, time, urllib.request
import concurrent.futures as cf
import datetime as dt
import numpy as np
import eccodes
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree

ap = argparse.ArgumentParser()
here = os.path.dirname(os.path.abspath(__file__))
ap.add_argument("--data", default=os.path.join(here, "site", "data.json"))
ap.add_argument("--out", default=os.path.join(here, "site", "france.json"))
ap.add_argument("--max-step", type=int, default=120)
ap.add_argument("--only", default="", help="ex. arome,icon (tests)")
args = ap.parse_args()

LATS = np.round(np.arange(51.0, 45.99, -0.1), 3)
LONS = np.round(np.arange(-2.0, 8.01, 0.1), 3)
LA, LO = np.meshgrid(LATS, LONS, indexing="ij")
VARS = ["t2m", "u10", "v10", "msl", "pr", "cloud"]
MF = "https://meteofrance-pnt.s3.rbx.io.cloud.ovh.net"
DWD = "https://opendata.dwd.de/weather/nwp/v1/m/icon-eu/p"
UTC = dt.timezone.utc


def log(*a):
    print(*a, flush=True)


def fetch(url, tries=4, binary=True, timeout=120):
    for t in range(tries):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url), timeout=timeout).read()
            return r if binary else r.decode()
        except Exception as e:
            if t == tries - 1:
                raise
            time.sleep(2 + 3 * t)


def exists(url):
    try:
        urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=40)
        return True
    except Exception:
        return False


def download(url, path, tries=4):
    for t in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r, open(path, "wb") as f:
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    f.write(b)
            return
        except Exception:
            if t == tries - 1:
                raise
            time.sleep(3 + 4 * t)


def blank():
    return {k: np.full((NS, len(LATS), len(LONS)), np.nan, dtype=np.float32) for k in VARS}


# --- ECMWF / GFS : repris de data.json (0,5°) et interpolés ---------------------
D = json.load(open(args.data))
RUN = dt.datetime.strptime(D["run"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
STEPS = [s for s in D["steps"] if s % 3 == 0 and s <= args.max_step]
NS = len(STEPS)
dlat, dlon = np.array(D["lats"]), np.array(D["lons"])
log("run de référence :", D["run"], "| échéances :", NS)


def frac_idx(lat_axis, lon_axis):  # indices fractionnaires des points cibles dans la grille source (lat décroissante)
    fy = (lat_axis[0] - LA) / (lat_axis[0] - lat_axis[1])
    fx = (LO - lon_axis[0]) / (lon_axis[1] - lon_axis[0])
    return np.array([fy, fx])


def interp(field, coords):
    return map_coordinates(field.astype(np.float64), coords, order=1, mode="nearest")


out = {}
try:
    co = frac_idx(dlat, dlon)
    for m in ("ecmwf", "gfs"):
        arr = blank()
        for k in VARS:
            sc = D["scale"][k]
            raw = np.frombuffer(base64.b64decode(D["data"][m][k]), dtype="<i2").astype(np.float32) / sc
            raw = raw.reshape(len(D["steps"]), len(dlat), len(dlon))
            for i, s in enumerate(STEPS):
                arr[k][i] = interp(raw[D["steps"].index(s)], co)
        out[m] = arr
        log(m, "interpolé")
except Exception as e:
    log("ECMWF/GFS ignorés :", e)


def hour_index(run_m, horizon):
    """pour chaque échéance de la page : heure de prévision du modèle (ou None si hors portée)"""
    off = int((RUN - run_m).total_seconds() // 3600)
    return [(s + off) if 0 <= s + off <= horizon else None for s in STEPS], off


def to_pr(cum, hrs):
    """cumuls (dict heure -> champ, mm) -> intensité moyenne mm/h sur la période de 3 h qui finit à l'échéance"""
    res = np.full((NS, len(LATS), len(LONS)), np.nan, dtype=np.float32)
    for i, h in enumerate(hrs):
        if h is None:
            continue
        if h == 0:
            res[i] = 0
        elif h in cum and (h - 3) in cum:
            res[i] = np.maximum(cum[h] - cum[h - 3], 0) / 3
        elif h in cum and h < 3:
            res[i] = np.maximum(cum[h], 0) / h
    return res


def mf_runs(prefix_model, nback=10):
    """runs Météo-France présents (du plus récent au plus ancien), avec leurs paquets SP1"""
    now = dt.datetime.now(UTC).replace(minute=0, second=0, microsecond=0)
    r = now - dt.timedelta(hours=now.hour % 3)
    for _ in range(nback * 3):
        yield r
        r -= dt.timedelta(hours=3)


def mf_list(run, model, grid, pkg):
    pre = "pnt/%s/%s/%s/%s/" % (run.strftime("%Y-%m-%dT%H:00:00Z"), model, grid, pkg)
    x = fetch("%s/?list-type=2&prefix=%s&max-keys=200" % (MF, pre), binary=False)
    keys = re.findall(r"<Key>([^<]+)</Key>", x)
    res = []
    for k in keys:
        m = re.search(r"__(\d+)H(\d+)H__", k)
        if m:
            res.append((int(m.group(1)), int(m.group(2)), k))
    return sorted(res)


def mf_read(model, grid, run, pkgs, horizon_min, want):
    """télécharge les paquets et extrait les champs voulus. want(g) -> nom de variable ou None.
    Retourne {var: {heure: champ interpolé sur la grille cible}}"""
    got, hmax = {}, 0
    first = None
    for pkg in pkgs:
        files = mf_list(run, model, grid, pkg)
        files = [f for f in files if f[0] <= horizon_min]
        for a, b, key in files:
            tmp = os.path.join(tempfile.gettempdir(), "mf_%s_%s_%d.grib2" % (model, pkg, a))
            download("%s/%s" % (MF, key), tmp)
            with open(tmp, "rb") as fh:
                while True:
                    g = eccodes.codes_grib_new_from_file(fh)
                    if g is None:
                        break
                    name = want(g)
                    if name:
                        h = eccodes.codes_get(g, "endStep")
                        if first is None:
                            first = {x: eccodes.codes_get(g, x) for x in
                                     ("Ni", "Nj", "latitudeOfFirstGridPointInDegrees", "longitudeOfFirstGridPointInDegrees",
                                      "iDirectionIncrementInDegrees", "jDirectionIncrementInDegrees")}
                        got.setdefault(name, {})[h] = eccodes.codes_get_values(g).astype(np.float64)
                        hmax = max(hmax, h)
                    eccodes.codes_release(g)
            os.remove(tmp)
            log("  ", model, pkg, a, "H ok")
    return got, first, hmax


def mf_grid(first):
    ni, nj = first["Ni"], first["Nj"]
    lat0, lon0 = first["latitudeOfFirstGridPointInDegrees"], first["longitudeOfFirstGridPointInDegrees"]
    di, dj = first["iDirectionIncrementInDegrees"], first["jDirectionIncrementInDegrees"]
    if lon0 > 180:
        lon0 -= 360
    fy = (lat0 - LA) / dj
    fx = (LO - lon0) / di
    return ni, nj, np.array([fy, fx])


def build_mf(name, model, grid, pkgs, horizon_min, want, convert):
    for run in mf_runs(model):
        try:
            ok = mf_list(run, model, grid, pkgs[0])
        except Exception:
            continue
        if ok and ok[-1][1] >= 48 and ok[-1][0] <= horizon_min:
            break
    else:
        raise RuntimeError("aucun run %s" % model)
    log(name, "run", run.isoformat())
    got, first, hmax = mf_read(model, grid, run, pkgs, horizon_min, want)
    ni, nj, co = mf_grid(first)
    hrs, off = hour_index(run, hmax)
    arr = blank()
    cache = {}

    def fld(var, h):
        key = (var, h)
        if key not in cache:
            cache[key] = interp(got[var][h].reshape(nj, ni), co)
        return cache[key]

    for i, h in enumerate(hrs):
        if h is None:
            continue
        for var in ("2t", "10u", "10v", "prmsl"):
            if h in got.get(var, {}):
                tgt = {"2t": "t2m", "10u": "u10", "10v": "v10", "prmsl": "msl"}[var]
                arr[tgt][i] = convert(var, fld(var, h))
        if "cloud" in got and h in got["cloud"]:
            arr["cloud"][i] = fld("cloud", h)
        elif "lcc" in got and h in got["lcc"]:
            tot = 1.0
            for var in ("lcc", "mcc", "hcc"):
                v = got[var][h].copy()
                v[v >= 9999] = np.nan
                tot *= 1 - np.clip(interp(np.nan_to_num(v, nan=0).reshape(nj, ni), co), 0, 100) / 100
            arr["cloud"][i] = (1 - tot) * 100
    cum = {h: fld("tp", h) for h in got.get("tp", {})}
    arr["pr"] = to_pr(cum, hrs)
    return arr, run


def conv(var, x):
    return x - 273.15 if var == "2t" else x / 100 if var == "prmsl" else x


# AROME -------------------------------------------------------------------------
def want_arome(g):
    sn = eccodes.codes_get(g, "shortName")
    lv = eccodes.codes_get(g, "typeOfLevel")
    if sn in ("2t", "10u", "10v", "prmsl"):
        return sn
    if sn == "tp" and lv == "surface":
        return "tp"
    if sn in ("lcc", "mcc", "hcc"):
        return sn
    return None


def want_arpege(g):
    sn = eccodes.codes_get(g, "shortName")
    lv = eccodes.codes_get(g, "typeOfLevel")
    if sn in ("2t", "10u", "10v", "prmsl"):
        return sn
    if sn == "tp" and lv == "surface":
        return "tp"
    if sn == "unknown" and lv == "surface" and (eccodes.codes_get(g, "discipline"), eccodes.codes_get(g, "parameterCategory"),
                                                 eccodes.codes_get(g, "parameterNumber")) == (0, 6, 1):
        return "cloud"  # nébulosité totale (%)
    return None


# ICON-EU ------------------------------------------------------------------------
def build_icon():
    now = dt.datetime.now(UTC)
    run = None
    r = now.replace(minute=0, second=0, microsecond=0)
    r -= dt.timedelta(hours=r.hour % 6)
    for _ in range(6):
        ts = r.strftime("%Y-%m-%dT%H%%3A00")
        if exists("%s/TOT_PREC/r/%s/s/PT120H00M.grib2" % (DWD, ts)):
            run = r
            break
        r -= dt.timedelta(hours=6)
    if run is None:
        raise RuntimeError("aucun run ICON-EU complet")
    ts = run.strftime("%Y-%m-%dT%H%%3A00")
    log("icon run", run.isoformat())

    def grib_values(url):
        g = eccodes.codes_new_from_message(fetch(url))
        v = eccodes.codes_get_values(g)
        eccodes.codes_release(g)
        return v

    clat = grib_values("%s/CLAT/r/%s/s/PT000H00M.grib2" % (DWD, ts))
    clon = grib_values("%s/CLON/r/%s/s/PT000H00M.grib2" % (DWD, ts))
    sel = (clat > 43) & (clat < 54) & (clon > -6) & (clon < 12)
    idx = np.where(sel)[0]
    la, lo = np.radians(clat[idx]), np.radians(clon[idx])
    xyz = np.c_[np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)]
    tla, tlo = np.radians(LA.ravel()), np.radians(LO.ravel())
    txyz = np.c_[np.cos(tla) * np.cos(tlo), np.cos(tla) * np.sin(tlo), np.sin(tla)]
    nn = idx[cKDTree(xyz).query(txyz)[1]]  # cellule ICON la plus proche de chaque point cible
    hrs, off = hour_index(run, 120)
    names = {"T_2M": "t2m", "U_10M": "u10", "V_10M": "v10", "PMSL": "msl", "CLCT": "cloud", "TOT_PREC": "tp"}
    need = sorted({h for h in hrs if h is not None} | {h - 3 for h in hrs if h is not None and h >= 3})

    def job(a):
        var, h = a
        try:
            v = grib_values("%s/%s/r/%s/s/PT%03dH00M.grib2" % (DWD, var, ts, h))
            return var, h, v[nn].reshape(LA.shape)
        except Exception:
            return var, h, None

    res = {}
    with cf.ThreadPoolExecutor(8) as ex:
        for var, h, v in ex.map(job, [(v, h) for v in names for h in need]):
            if v is not None:
                res.setdefault(var, {})[h] = v
    arr = blank()
    for i, h in enumerate(hrs):
        if h is None:
            continue
        for var, tgt in (("T_2M", "t2m"), ("U_10M", "u10"), ("V_10M", "v10"), ("PMSL", "msl"), ("CLCT", "cloud")):
            if h in res.get(var, {}):
                v = res[var][h]
                arr[tgt][i] = v - 273.15 if tgt == "t2m" else v / 100 if tgt == "msl" else v
    arr["pr"] = to_pr(res.get("TOT_PREC", {}), hrs)
    return arr, run


jobs = {
    "arome": lambda: build_mf("arome", "arome", "0025", ["SP1", "SP2"], 51, want_arome, conv),
    "arpege": lambda: build_mf("arpege", "arpege", "01", ["SP1"], 102, want_arpege, conv),
    "icon": build_icon,
}
runs = {"ecmwf": D["run"], "gfs": D["run"]}
only = [x for x in args.only.split(",") if x]
for name, fn in jobs.items():
    if only and name not in only:
        continue
    try:
        arr, run = fn()
        out[name] = arr
        runs[name] = run.strftime("%Y-%m-%dT%H:00:00Z")
        log(name, "ok")
    except Exception as e:
        log("!!", name, "indisponible :", repr(e))

# --- écriture : octets, 255 = vide ----------------------------------------------
U8 = {"t2m": (-30, 3.3), "u10": (-40, 3.2), "v10": (-40, 3.2), "msl": (940, 2.4), "pr": (0, 10), "cloud": (0, 2.5)}
pay = {"steps": STEPS, "lats": [float(x) for x in LATS], "lons": [float(x) for x in LONS], "run": D["run"],
       "built": dt.datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), "runs": runs,
       "u8": {k: [o, s, 1] for k, (o, s) in U8.items()}, "data": {}}
for m, arr in out.items():
    pay["data"][m] = {}
    for k in VARS:
        a = arr[k]
        o, s = U8[k]
        q = np.clip(np.round((a - o) * s), 0, 254)
        q[np.isnan(a)] = 255
        pay["data"][m][k] = base64.b64encode(q.astype("u1").tobytes()).decode()
        ok = a[~np.isnan(a)]
        log(m, k, "valeurs :", ok.size, "min/moy/max", *(round(float(f(ok)), 1) for f in (np.min, np.mean, np.max)) if ok.size else "")
os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
with open(args.out + ".tmp", "w") as fh:
    json.dump(pay, fh, separators=(",", ":"))
os.replace(args.out + ".tmp", args.out)
log("écrit :", args.out, round(os.path.getsize(args.out) / 1e6, 1), "Mo ; modèles :", ", ".join(out))
