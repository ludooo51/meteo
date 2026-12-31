# Météo perso (appli PWA pour Samsung)

- Ludo, Billy-le-Grand (49.06 N, 4.47 E). Répondre en français, clair et direct. Pas de fichiers Office.
- Ne pas lire `site/data.json` (8 Mo, régénéré, non versionné).

## Fichiers
- `build_data.py` : choisit le dernier run commun ECMWF/GFS (00 ou 12 UTC), télécharge, écrit `site/data.json` (Int16 base64, grille 0,5°, 75 échéances : 3 h jusqu'à +144 h, 6 h jusqu'à +240 h, puis 12 h jusqu'à +360 h (15 jours)). Test rapide : `--max-step 12`.
- Variables : t2m, t850, u10, v10, msl, pr (mm/h), cloud (%, ECMWF `tcc`, GFS `TCDC entire atmosphere`). Vent affiché en m/s. Symboles météo (soleil/nuages/pluie/neige) et jour par jour calculés dans la page (`sym`, `days`, `sunUp`).
- `build_data.py` écrit aussi `site/world.json` (monde, 2,5°, pas 6 h puis 12 h, octets u8 : valeur = off + octet/sc), chargé seulement en mode « Monde ».
- `verify.py` (+ `.github/workflows/verify.yml`, chaque lundi) : un an de prévisions archivées (Open-Meteo Previous Runs) contre la station Météo-France de Vatry -> `VERIF.md` + `site/correction.json` (biais modèle/J/saison/créneau 3 h, mélange, termes lunaires testés hors échantillon). La page corrige t2m et vent à moins de 60 km de la station.
- Radar « Pluie dans l'heure » (`rvLoad`, `rvDraw` dans index.html) : tuiles RainViewer (zoom 7, 3×3, palette Universal Blue décodée en dBZ puis mm/h). RainViewer ne donne plus de prévision : déplacement mesuré entre l'image -30 min et la dernière, prolongé à +15/+30/+45/+60 min. Carte radar Leaflet (`rmInit`, `rmLayers`) : fond Esri World_Street_Map type « Google Maps », toujours clair (CARTO exige une clé), une couche par image passée, la prévision = dernière image décalée en CSS (`rmShift`). Zoom entier (zoom fractionnaire = lignes entre tuiles).
- `coast.py`, `icons.py` : à relancer seulement si on change la zone ou l'icône (résultats versionnés).
- `site/` : `index.html` (tout le JS ; seule bibliothèque : Leaflet 1.9.4 embarqué dans `site/lib/` pour la carte radar), `sw.js` (hors connexion, réseau d'abord), `manifest.webmanifest`.
- `.github/workflows/update.yml` : 08:40, 20:40 et 02:20 UTC, régénère et publie sur GitHub Pages. Un push qui ne touche pas au code météo reprend les données en ligne (`reuse_data.sh`, moins de 13 h).

- `build_regional.py` : écrit `site/france.json` (Nord-Est, 0,1°, pas de 3 h jusqu'à +120 h, octets, 255 = vide/hors portée) avec 5 modèles : ECMWF et GFS (repris de data.json, interpolés), AROME (SP1+SP2, ≈ +51 h) et ARPEGE 0,1° (SP1, ≈ +102 h) via le stockage Météo-France `meteofrance-pnt.s3.rbx.io.cloud.ovh.net` (listing S3 + paquets de 6 ou 12 h, ~1 Go par build), ICON-EU via `opendata.dwd.de/weather/nwp/v1/m/icon-eu/p/<VAR>/r/<run>/s/` (grille icosaédrique -> plus proche cellule avec CLAT/CLON). Un modèle en échec est ignoré. Zone « France » de la page (`AREAS.fr`), boutons de modèles dans `syncModels`.
- Carte principale : isobares (tous les 4 hPa, `isoCompute`/`drawIso`, marching squares sur msl lissée) et centres H/L (`drawHL`) avec le bouton « Isobares » ; palette `wx` (style wxcharts) pour t850 ; étiquette de valeur sur le point choisi (fin de `overlay`). L'APK est une coque qui ouvre https://ludooo51.github.io/meteo/ : pas besoin de le reconstruire, un push sur main suffit.
- Carte radar : fond Esri satellite + couche de noms (pane `names`), bouton Plan/Satellite, 1 h passée + prévision +2 h (15 min).

## Pièges
- Grille ECMWF open data commence à 180° E (décalage des colonnes). `tp` ECMWF cumulée. GFS `PRATE` absent à +0.
- Heures en Europe/Paris via Intl (format fr « 0 h » : utiliser parseInt).

## À faire ensuite (ordre)
1. Lire le premier VERIF.md produit par Actions ; ajuster si besoin. Monde : prévision détaillée au point (Open-Meteo depuis le téléphone).
2. Ensembles ECMWF ENS / GEFS : fourchettes et probabilités à 7-14 jours.
3. Radar : déplacement par zones (pas un seul vecteur) si besoin. 4. Fiabilité mesurée. 5. Plus beau (fond de carte). 6. Alléger data.json.

- Carte plein écran 15 jours : bouton `#cmopen` → overlay `#cm` (IIFE avant `init();` dans site/index.html), Mercator, couches 850 hPa/Sol 2 m/Pluie, isobares via `isoCompute(m,s)`, courbe 15 j, curseur 75 échéances.
- Pluie GFS : moyenne sur la période (PRATE « ave fcst »), plus l'instantané ×durée (bug du 18 déc.). Voir `build_data.py`.
- `site/casino/` : Casino du Nouvel An (Blackjack + roulette 3D, en points). `index.html` = table sur la télé, `m.html` = manette téléphone (QR code, salle), synchro Supabase Realtime broadcast (clé anon publique, pas de base de données). Soirée : pas de liste de noms, chaque joueur crée son profil ; registre des joueurs tenu par la télé principale (localStorage `casino-soiree`, canal `casino-bank-<code 4 chiffres>`), la 2e télé s’y relie via « Invités ». Le nombre de joueurs choisi au départ doit être assis avant la 1re donne. Cadeaux à 350 puis 1000 pts (départ 50), 2 max par joueur ; compte retrouvé par prénom ou par identifiant du téléphone (localStorage, pas l’IP), le joueur reprend ses points ; feu d’artifice + « Tire un indice ».
- Casino, croupier blagueur (`quip`, `GEN`, `PERSO_BLOB` dans index.html) : relances si un joueur traîne (25 s à la mise, 20 s à son tour), blagues Blackjack/carte de trop/doublé/plein. Les infos des invités sont chiffrées (AES-GCM, PBKDF2) car le dépôt est public : mot de passe saisi une fois dans « Invités », gardé en localStorage `casino-perso`. Source en clair hors dépôt.
- Casino, deux vrais pots de papiers (`potH`, `gageAsk`, `gageDone` dans index.html, `gageV` dans m.html) : plus de jetons → « va tirer un papier dans le pot à gages », « Gage réussi » redonne les points de départ ; palier atteint → pot à cadeaux. Paliers 350 puis 1000. Aperçus : `?demo=gage`, `?demo=cadeau`.
- Casino, télé (TV Bro, 960×540, sans synthèse vocale) : mise en page compacte (`body.tel`), seules les cartes du croupier sont visibles sur la télé ; celles des joueurs au téléphone restent de dos (`handH`, `hid`) puis se retournent quand la banque joue, le téléphone ne montre pas celles du croupier. Croupier 3D : avatars Microsoft Rocketbox (MIT) `tete.glb` + `corps.glb` (deux squelettes alignés sur le cou, gilet reteint), `GLTFLoader.js` r128 ; bras en IK (`poseArm`), visage par `morph` (8 formes actives max en r128), regard par les os des yeux.
- Casino, voix enregistrée : `casino_voice.py` (Qwen3-TTS, voix inventée `casino_voix.flac`, jamais la voix d'une vraie personne) fabrique `voice.bin` (public, sans prénom) et `voice-p.bin` (prénoms, chiffré). Sans mot de passe, les phrases « champion » sont dites sans prénom (`SANS`). À relancer dès qu'une phrase du croupier change, sinon elle reste muette.
- Casino, bruitages : `sfx.bin` (même format que voice.bin) = vrais sons de cartes et jetons Kenney « Casino Audio » (CC0), joués par `fx`/`snd` ; tout le son passe par `audio()` (`VX.out` : limiteur, grande réserve, signal inaudible permanent pour la prise HDMI), jamais directement vers `destination` ; rythme de la donne : `CARDMS`, `DEALMS`, animation `.new`.
- Casino, roulette fluide sur la télé : décor calculé une fois (`bake`, 2e canvas dessous), à chaque image seuls `rot` et la bille sont dessinés ; ne pas remettre d’ombres ni de matériaux « Physical » sur la roue. Pendant le lancer : `body.rspin` (roue agrandie, tapis caché).
