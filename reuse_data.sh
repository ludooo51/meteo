#!/bin/bash
# Push qui ne touche pas à la météo : reprend les données déjà en ligne (moins de 13 h) au lieu de tout recalculer.
# Écrit « ok=1 » dans $GITHUB_OUTPUT si c'est possible ; au moindre doute, rien : calcul complet.
U=https://ludooo51.github.io/meteo
[ "$EVENT" = push ] || exit 0
C=$(git diff --name-only "$BEFORE" HEAD 2>/dev/null) || { echo "Historique incomplet : calcul complet."; exit 0; }
if echo "$C" | grep -qE '^(build_.*\.py|coast\.py|requirements\.txt|site/coast.*)$'; then echo "Code météo modifié : calcul complet."; exit 0; fi
for f in data world france; do
  curl -sfL --retry 3 -o "site/$f.json" "$U/$f.json" || { echo "$f.json indisponible : calcul complet."; rm -f site/{data,world,france}.json; exit 0; }
done
python3 - <<'PY' && echo "ok=1" >> "$GITHUB_OUTPUT" || { rm -f site/{data,world,france}.json; echo "Données trop vieilles ou illisibles : calcul complet."; }
import json, datetime as d, sys
j = {f: json.load(open(f"site/{f}.json")) for f in ("data", "world", "france")}
age = (d.datetime.now(d.timezone.utc) - d.datetime.fromisoformat(j["data"]["built"].replace("Z", "+00:00"))).total_seconds() / 3600
print(f"Météo en ligne : {age:.1f} h")
sys.exit(age > 13)
PY
exit 0
