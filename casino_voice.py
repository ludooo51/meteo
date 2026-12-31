"""Fabrique la voix du croupier (site/casino/voice.bin et voice-p.bin).
Usage : python casino_voice.py <perso.json>
perso.json (prénoms, blagues) reste hors dépôt : voice-p.bin est chiffré avec une clé tirée de son contenu.
À relancer si une phrase du croupier change dans site/casino/index.html. Besoin : qwen-tts, num2words, cryptography, node, ffmpeg ; environ 1 h 30 sur 4 cœurs (reprend où il s'était arrêté).
"""
import sys, re, json, struct, hashlib, os, subprocess, tempfile, unicodedata, itertools
import time, torch, soundfile as sf
from num2words import num2words
from qwen_tts import Qwen3TTSModel
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "casino")
perso = json.load(open(sys.argv[1], encoding="utf8"))
html = open(D + "/index.html", encoding="utf8").read()
def js(name):
    i = html.index(f"const {name}={{"); j = html.index("]};", i) + 2
    return json.loads(subprocess.check_output(["node", "-e", html[i:j] + f";console.log(JSON.stringify({name}))"]))
GEN = js("GEN")

def key(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t) if not 0x300 <= ord(c) <= 0x36f).lower().replace("œ", "oe")
    return re.sub(r"[^a-z0-9]+", " ", t).strip()
split = lambda t: re.findall(r"[^.!?…:]+[.!?…:]*", t)
NUM = {"t": range(22, 31), "prev": range(17, 21), "x": range(0, 37)}
ppl = {p["n"]: p for p in perso["people"].values()}

def expand(tpl, base, out):
    for part in split(tpl):
        v = [k for k in NUM if "{" + k + "}" in part]
        if v and "{n}" in part and "," in part: subs = [c + "," if i < part.count(",") else c for i, c in enumerate(part.split(","))]
        else: subs = [part]
        for s in subs:
            v = [k for k in NUM if "{" + k + "}" in s]
            for combo in itertools.product(*(NUM[k] for k in v)):
                r = s
                for k, x in {**base, **dict(zip(v, combo))}.items(): r = r.replace("{" + k + "}", str(x))
                if key(r) and "{" not in r: out.setdefault(key(r), r.strip())

FIX = ["c'est à vous !", "Assurance, mesdames et messieurs ?", "Attendez la fin du coup pour changer de joueurs.", "Attendez la fin du coup pour changer de table.", "Attendez la fin du coup.",
 "Bienvenue à la roulette. Faites vos jeux, mesdames et messieurs.", "Blackjack de la banque !", "Le croupier vérifie sa carte…", "Les jeux sont faits. Rien ne va plus !",
 "Mélange d'un nouveau sabot de six jeux.", "La carte de coupe est sortie, nouveau sabot au prochain coup. Faites vos jeux !", "Faites vos jeux. Faites vos jeux, mesdames et messieurs.",
 "Pas de Blackjack. L'assurance est perdue.", "Certaines mises n'ont pas pu être rejouées.", "Tout le monde est installé. Faites vos jeux, mesdames et messieurs : je lance la partie dès que chacun est prêt.",
 "Je tire un numéro dans le pot à cadeaux…", "Je tire un numéro dans le pot à gages…", "Tous les cadeaux sont déjà partis…", "Zéro !", "il ne vous reste pas assez de jetons.", "Gage réussi ! Gage validé !", "la banque est bonne joueuse : 50 points !"]
FIX += [f"main {i}," for i in range(1, 5)] + [f"vous avez {i}." for i in range(3, 22)] + [f"La banque a {i}." for i in range(2, 27)] + [f"La banque reste à {i}." for i in range(17, 22)]
FIX += [f"Le {i}." for i in range(1, 37)] + [f"{a}, {b} et {c}." for a in ("Rouge", "Noir") for b in ("pair", "impair") for c in ("manque", "passe")]
FIX += [f"{k} joueur{'s' if k > 1 else ''} sur {n}, on attend les autres." for n in range(2, 10) for k in range(1, n)] + [f"{i} points !" for i in (130, 200, 350, 500, 1000)] + [f"Numéro {i} !" for i in range(1, 28)]
NAMED = ["{n},", "{n} double.", "{n} n'a plus de jetons !", "{n} n'est plus connecté : il reste.", "{n} sépare.", "{n} s'installe à la table.", "Bienvenue {n} !", "Bravo {n} !",
 "{n} quitte la table.", "{n} récupère 50 points.", "Bravo {n}, la banque est bonne joueuse :", "{n} remonte en selle."]

pub, priv = {}, {}
for t in FIX: expand(t, {}, pub)
for t in NAMED + sum(GEN.values(), []): expand(t, {"n": "champion"}, pub)
for n, p in ppl.items():
    b = {"n": n, **{k: p[k] for k in "pk" if k in p}}
    for t in NAMED + sum(GEN.values(), []) + sum(perso["lines"][p["tag"]].values(), []): expand(t, b, priv)
priv = {k: v for k, v in priv.items() if k not in pub}
# Prénom inconnu ou mot de passe pas saisi : la page cherche « champion », on dit la phrase sans prénom ("" = rien).
SANS = {"champion,": "",
 "champion double.": "On double la mise !",
 "champion n'a plus de jetons !": "Plus de jetons !",
 "champion n'est plus connecté :": "Un téléphone n'est plus connecté.",
 "champion sépare.": "On sépare la paire.",
 "champion s'installe à la table.": "Un nouveau joueur s'installe à la table.",
 "Bienvenue champion !": "Bienvenue à la table !",
 "Bravo champion !": "Bravo !",
 "champion quitte la table.": "Un joueur quitte la table.",
 "champion récupère 50 points.": "Et hop, cinquante points de retour.",
 "Bravo champion, la banque est bonne joueuse :": "Bravo, la banque est bonne joueuse.",
 "champion remonte en selle.": "Et on remonte en selle.",
 "Allez champion, tu dors ou quoi ?": "Allez, tu dors ou quoi ?",
 "champion, on n'attend plus que toi !": "On n'attend plus que toi !",
 "Ho ho, champion ?": "Ho ho, il y a quelqu'un ?",
 "champion, minuit approche…": "Dites, minuit approche…",
 "Tout le monde est prêt sauf champion.": "Tout le monde est prêt, sauf un.",
 "champion, carte ou pas carte ?": "Alors, carte ou pas carte ?",
 "champion, réfléchir c'est bien, jouer c'est mieux.": "Réfléchir c'est bien, jouer c'est mieux.",
 "jusqu'à l'année prochaine, champion !": "jusqu'à l'année prochaine !",
 "Blackjack pour champion !": "Et c'est un Blackjack !",
 "Blackjack d'entrée pour champion !": "Blackjack d'entrée !",
 "champion sort le Blackjack !": "Voilà un beau Blackjack !",
 "Oh champion…": "Oh là là…",
 "champion saute !": "Aïe, une carte de trop !",
 "sérieusement champion ?": "sérieusement ?",
 "c'était bien pourtant champion…": "c'était bien pourtant…",
 "champion double et gagne !": "Doublé et gagné !",
 "champion, tu as des nerfs d'acier.": "Tu as des nerfs d'acier.",
 "champion a doublé…": "C'était doublé…",
 "Le doublé de champion tombe à l'eau.": "Aïe, le doublé est perdu.",
 "Bien joué champion, la banque paie.": "Bien joué, la banque paie.",
 "champion gagne !": "C'est gagné !",
 "champion, tu lis dans la bille ?": "Dis donc, tu lis dans la bille ?",
 "champion touche le plein, 35 fois la mise !": "Le plein ! Trente-cinq fois la mise !",
 "champion est à sec…": "Nous voilà à sec…",
 "Plus un jeton pour champion.": "Plus un seul jeton.",
 "champion avait 17 et en voulait encore…": "17, et on en voulait encore…",
 "champion avait 18 et en voulait encore…": "18, et on en voulait encore…",
 "champion avait 19 et en voulait encore…": "19, et on en voulait encore…",
 "champion avait 20 et en voulait encore…": "20, et on en voulait encore…"}
pub = {k: SANS.get(t, t) for k, t in pub.items() if SANS.get(t, t)}
assert not any('champion' in t.lower() for t in pub.values()), [t for t in pub.values() if 'champion' in t.lower()]
print(len(pub), "phrases publiques,", len(priv), "privées", flush=True)
json.dump([pub, priv], open(tempfile.gettempdir() + "/voice-list.json", "w"), ensure_ascii=False)

# Voix inventée de toutes pièces par Qwen3-TTS VoiceDesign (« baryton, quarante ans, chaleureux et malicieux ») : ce n'est la voix de personne.
REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "casino_voix.flac")
REFT = "Mesdames et messieurs, bonsoir et bienvenue à ma table ! Installez-vous confortablement, je m'occupe de tout. Alors, on joue, ou on admire la décoration ? Allez, faites vos jeux... Rien ne va plus !"
CACHE = os.environ.get("CASINO_CACHE", tempfile.gettempdir() + "/casino-voix2"); os.makedirs(CACHE, exist_ok=True)
path = lambda t: f"{CACHE}/{hashlib.md5(t.encode()).hexdigest()}"
def spoken(t):
    t = t.replace("7 joueurs sur 8, on attend les autres", "Plus qu'un seul joueur à attendre").replace("7 joueurs sur 9, on attend les autres", "Plus que deux joueurs à attendre")  # « sept » mal prononcé
    t = re.sub(r"\d+", lambda m: num2words(int(m[0]), lang="fr"), t).replace("Blackjack", "Black Jack").replace("…", "...").strip()
    t = re.sub(r"[«»()]", "", t); t = t[0].upper() + t[1:]
    return t if t[-1] in ".!?" else t.rstrip(",: ") + "."
def ogg(t):
    cut = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path(t) + ".wav", "-af", f"{cut},areverse,{cut.replace('0.03','0.14')},areverse,loudnorm=I=-15:TP=-1:LRA=9",
                    "-ar", "24000", "-ac", "1", "-c:a", "libopus", "-b:a", "32k", path(t) + ".ogg"], check=True)
def make(todo, seed=1):
    global M, PR
    if not todo: return
    if "M" not in globals():
        torch.set_num_threads(os.cpu_count()); M = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.bfloat16)
        PR = M.create_voice_clone_prompt(ref_audio=REF, ref_text=REFT)
    torch.manual_seed(seed); todo = sorted(todo, key=lambda t: len(spoken(t))); t0 = time.time()
    for i in range(0, len(todo), 8):
        b = todo[i:i + 8]; tx = [spoken(t) for t in b]
        w, sr = M.generate_voice_clone(text=tx, language=["French"] * len(b), voice_clone_prompt=PR, max_new_tokens=int(18 + max(map(len, tx)) * 1.1))
        for t, x in zip(b, w): sf.write(path(t) + ".wav", x, sr); ogg(t)
        print(i + len(b), "/", len(todo), round(time.time() - t0), "s", flush=True)
def pack(m):
    L = [(k, open(path(t) + ".ogg", "rb").read()) for k, t in m.items()]
    ix, blob = [], b""
    for k, b in L: ix.append([k, len(blob), len(b)]); blob += b
    j = json.dumps(ix, separators=(",", ":")).encode()
    return struct.pack("<I", len(j)) + j + blob
first = [t for t in priv.values() if re.search("Ludo|Alicia", t)]
for grp in (pub.values(), first, priv.values()): make([t for t in dict.fromkeys(grp) if not os.path.exists(path(t) + ".ogg")])
if "--clips" in sys.argv: sys.exit()
open(D + "/voice.bin", "wb").write(pack(pub))
kb = hashlib.sha256(json.dumps(perso["lines"], ensure_ascii=False, separators=(",", ":")).encode()).digest(); iv = os.urandom(12)
open(D + "/voice-p.bin", "wb").write(iv + AESGCM(kb).encrypt(iv, pack(priv), None))
