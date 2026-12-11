# Vérification sur un an : ECMWF, GFS, AROME, ARPEGE et ICON-EU contre la réalité

Période : 2025-12-10 au 2026-12-09. Vérité : Météo-France, station VATRY-AERO (48.777 N, 4.165 E). Prévisions : Open-Meteo Previous Runs (même point).

Méthode : on apprend les biais sur une semaine sur deux et on mesure le gain sur les autres semaines (jamais vues).
Erreur = écart moyen absolu. J+0 = prévision du jour même, J+3 = faite 3 jours avant.

## Température 2 m (°C)

| Échéance | Modèle | Biais moyen | Erreur brute | Erreur corrigée | + Lune |
|---|---|---|---|---|---|
| J+0 | ECMWF | 0,30 | 0,88 | **0,79** | 0,79 |
| J+0 | GFS | 0,17 | 1,17 | **1,09** | 1,10 |
| J+0 | AROME | -0,03 | 0,59 | **0,56** | 0,57 |
| J+0 | ARPEGE | 0,26 | 1,09 | **0,92** | 0,94 |
| J+0 | ICON | 0,68 | 1,00 | **0,83** | 0,83 |
| J+1 | ECMWF | 0,15 | 1,07 | **0,98** | 0,99 |
| J+1 | GFS | 0,09 | 1,39 | **1,32** | 1,33 |
| J+1 | AROME | 0,20 | 1,18 | **1,13** | 1,16 |
| J+1 | ARPEGE | 0,65 | 1,58 | **1,27** | 1,31 |
| J+1 | ICON | 0,58 | 1,13 | **0,99** | 0,99 |
| J+2 | ECMWF | 0,07 | 1,19 | **1,14** | 1,15 |
| J+2 | GFS | 0,00 | 1,44 | **1,36** | 1,36 |
| J+2 | ARPEGE | 0,80 | 1,79 | **1,45** | 1,53 |
| J+2 | ICON | 0,53 | 1,21 | **1,09** | 1,08 |
| J+3 | ECMWF | -0,03 | 1,30 | **1,27** | 1,28 |
| J+3 | GFS | -0,09 | 1,59 | **1,55** | 1,56 |
| J+3 | ARPEGE | 0,85 | 1,99 | **1,57** | 1,68 |
| J+3 | ICON | 0,49 | 1,39 | **1,27** | 1,27 |
| J+4 | ECMWF | -0,01 | 1,45 | **1,42** | 1,41 |
| J+4 | GFS | -0,04 | 1,78 | **1,73** | 1,76 |
| J+4 | ICON | 0,61 | 1,68 | **1,56** | 1,56 |
| J+5 | ECMWF | -0,12 | 1,80 | **1,76** | 1,77 |
| J+5 | GFS | -0,00 | 2,05 | **2,03** | 2,07 |
| J+6 | ECMWF | -0,12 | 2,17 | **2,09** | 2,14 |
| J+6 | GFS | 0,19 | 2,33 | **2,30** | 2,32 |
| J+7 | ECMWF | -0,08 | 2,34 | **2,24** | 2,31 |
| J+7 | GFS | 0,27 | 2,65 | **2,66** | 2,69 |

Meilleur mélange de tous les modèles (poids appris sur une moitié des semaines, erreur mesurée sur l'autre) :

- J+0 : 72 % AROME + 19 % ICON + 8 % ECMWF -> erreur **0,54** (meilleur modèle seul : AROME 0,56 ; 1455 mesures)
- J+1 : 43 % ECMWF + 35 % ICON + 19 % AROME -> erreur **0,88** (meilleur modèle seul : ECMWF 0,98 ; 1455 mesures)
- J+2 : 47 % ECMWF + 33 % ICON + 13 % ARPEGE + 6 % GFS -> erreur **1,01** (meilleur modèle seul : ICON 1,08 ; 1432 mesures)
- J+3 : 56 % ECMWF + 28 % ICON + 9 % ARPEGE + 8 % GFS -> erreur **1,15** (meilleur modèle seul : ECMWF 1,27 ; 1455 mesures)
- J+4 : 62 % ECMWF + 22 % ICON + 15 % GFS -> erreur **1,30** (meilleur modèle seul : ECMWF 1,40 ; 1424 mesures)
- J+5 : 65 % ECMWF + 35 % GFS -> erreur **1,66** (meilleur modèle seul : ECMWF 1,76 ; 1455 mesures)
- J+6 : 71 % ECMWF + 29 % GFS -> erreur **1,94** (meilleur modèle seul : ECMWF 2,09 ; 1455 mesures)
- J+7 : 68 % ECMWF + 32 % GFS -> erreur **2,13** (meilleur modèle seul : ECMWF 2,24 ; 1455 mesures)

Meilleur mélange ECMWF/GFS seuls (part d'ECMWF, après correction) : J+0 80 % (erreur 0,77), J+1 80 % (erreur 0,95), J+2 70 % (erreur 1,09), J+3 70 % (erreur 1,22), J+4 80 % (erreur 1,37), J+5 70 % (erreur 1,66), J+6 60 % (erreur 1,93), J+7 70 % (erreur 2,13)

Lune : aucun gain mesurable hors échantillon (écart moyen -0,02 °C), termes mis à zéro dans l'appli.

## Vent 10 m (m/s)

| Échéance | Modèle | Biais moyen | Erreur brute | Erreur corrigée | + Lune |
|---|---|---|---|---|---|
| J+0 | ECMWF | -0,92 | 1,14 | **0,84** | 0,84 |
| J+0 | GFS | -0,42 | 0,90 | **0,83** | 0,83 |
| J+0 | AROME | -0,40 | 0,76 | **0,68** | 0,68 |
| J+0 | ARPEGE | -0,36 | 0,91 | **0,84** | 0,84 |
| J+0 | ICON | -0,93 | 1,13 | **0,82** | 0,82 |
| J+1 | ECMWF | -0,92 | 1,18 | **0,92** | 0,92 |
| J+1 | GFS | -0,36 | 1,00 | **0,96** | 0,96 |
| J+1 | AROME | -0,50 | 0,98 | **0,90** | 0,91 |
| J+1 | ARPEGE | -0,37 | 0,97 | **0,96** | 0,97 |
| J+1 | ICON | -0,94 | 1,20 | **0,93** | 0,94 |
| J+2 | ECMWF | -0,95 | 1,25 | **0,99** | 0,99 |
| J+2 | GFS | -0,37 | 1,09 | **1,05** | 1,05 |
| J+2 | ARPEGE | -0,26 | 1,10 | **1,11** | 1,10 |
| J+2 | ICON | -0,96 | 1,30 | **1,01** | 1,02 |
| J+3 | ECMWF | -1,00 | 1,35 | **1,09** | 1,10 |
| J+3 | GFS | -0,36 | 1,17 | **1,15** | 1,16 |
| J+3 | ARPEGE | -0,24 | 1,11 | **1,13** | 1,12 |
| J+3 | ICON | -0,93 | 1,36 | **1,11** | 1,12 |
| J+4 | ECMWF | -0,99 | 1,44 | **1,19** | 1,19 |
| J+4 | GFS | -0,40 | 1,37 | **1,33** | 1,35 |
| J+4 | ICON | -0,93 | 1,50 | **1,32** | 1,32 |
| J+5 | ECMWF | -0,91 | 1,52 | **1,39** | 1,40 |
| J+5 | GFS | -0,36 | 1,50 | **1,52** | 1,51 |
| J+6 | ECMWF | -1,00 | 1,75 | **1,60** | 1,60 |
| J+6 | GFS | -0,40 | 1,65 | **1,64** | 1,64 |
| J+7 | ECMWF | -1,02 | 1,84 | **1,76** | 1,77 |
| J+7 | GFS | -0,27 | 1,84 | **1,86** | 1,87 |

Meilleur mélange de tous les modèles (poids appris sur une moitié des semaines, erreur mesurée sur l'autre) :

- J+0 : 49 % AROME + 20 % ICON + 13 % ARPEGE + 11 % ECMWF + 7 % GFS -> erreur **0,62** (meilleur modèle seul : AROME 0,68 ; 1455 mesures)
- J+1 : 28 % ECMWF + 27 % ICON + 21 % AROME + 17 % GFS + 7 % ARPEGE -> erreur **0,79** (meilleur modèle seul : AROME 0,90 ; 503 mesures)
- J+2 : 37 % ECMWF + 33 % ICON + 23 % ARPEGE + 7 % GFS -> erreur **0,93** (meilleur modèle seul : ECMWF 1,05 ; 503 mesures)
- J+3 : 42 % ECMWF + 28 % GFS + 22 % ARPEGE + 9 % ICON -> erreur **1,01** (meilleur modèle seul : ARPEGE 1,13 ; 503 mesures)
- J+4 : 45 % ECMWF + 35 % ICON + 20 % GFS -> erreur **1,13** (meilleur modèle seul : ECMWF 1,20 ; 1424 mesures)
- J+5 : 69 % ECMWF + 31 % GFS -> erreur **1,32** (meilleur modèle seul : ECMWF 1,39 ; 1455 mesures)
- J+6 : 71 % ECMWF + 29 % GFS -> erreur **1,48** (meilleur modèle seul : ECMWF 1,60 ; 1455 mesures)
- J+7 : 65 % ECMWF + 35 % GFS -> erreur **1,63** (meilleur modèle seul : ECMWF 1,76 ; 1455 mesures)

Meilleur mélange ECMWF/GFS seuls (part d'ECMWF, après correction) : J+0 50 % (erreur 0,77), J+1 50 % (erreur 0,86), J+2 60 % (erreur 0,93), J+3 60 % (erreur 1,02), J+4 70 % (erreur 1,15), J+5 60 % (erreur 1,32), J+6 50 % (erreur 1,45), J+7 60 % (erreur 1,63)

Lune : aucun gain mesurable hors échantillon (écart moyen -0,00 m/s), termes mis à zéro dans l'appli.

## Pluie (cumul par jour)

| Échéance | Modèle | Jours | Erreur (mm/j) | Rapport cumul prévu/observé | Jour de pluie ≥ 1 mm bien prévu |
|---|---|---|---|---|---|
| J+0 | AROME | 354 | 0,74 | 1,14 | 90 % |
| J+0 | ARPEGE | 354 | 0,87 | 1,16 | 87 % |
| J+0 | ECMWF | 354 | 0,97 | 1,38 | 87 % |
| J+0 | GFS | 354 | 1,03 | 1,26 | 88 % |
| J+0 | ICON | 354 | 1,12 | 1,42 | 90 % |
| J+1 | AROME | 354 | 0,98 | 1,26 | 89 % |
| J+1 | ARPEGE | 354 | 0,88 | 1,14 | 85 % |
| J+1 | ECMWF | 354 | 1,08 | 1,33 | 87 % |
| J+1 | GFS | 354 | 1,09 | 1,21 | 88 % |
| J+1 | ICON | 354 | 1,06 | 1,25 | 88 % |
| J+2 | ARPEGE | 354 | 1,14 | 1,23 | 86 % |
| J+2 | ECMWF | 354 | 1,13 | 1,34 | 87 % |
| J+2 | GFS | 354 | 1,25 | 1,34 | 86 % |
| J+2 | ICON | 354 | 1,11 | 1,25 | 86 % |
| J+3 | ARPEGE | 354 | 1,09 | 1,19 | 84 % |
| J+3 | ECMWF | 354 | 1,24 | 1,39 | 85 % |
| J+3 | GFS | 354 | 1,21 | 1,25 | 85 % |
| J+3 | ICON | 349 | 1,22 | 1,22 | 85 % |
| J+4 | ECMWF | 354 | 1,44 | 1,47 | 82 % |
| J+4 | GFS | 354 | 1,47 | 1,30 | 81 % |
| J+4 | ICON | 354 | 1,39 | 1,33 | 79 % |
| J+5 | ECMWF | 348 | 1,26 | 1,16 | 80 % |
| J+5 | GFS | 354 | 1,29 | 0,81 | 81 % |
| J+6 | ECMWF | 354 | 1,59 | 1,40 | 73 % |
| J+6 | GFS | 354 | 1,45 | 0,75 | 80 % |
| J+7 | ECMWF | 348 | 1,85 | 1,42 | 72 % |
| J+7 | GFS | 354 | 1,34 | 0,65 | 78 % |
