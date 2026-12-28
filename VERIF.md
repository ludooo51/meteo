# Vérification sur un an : ECMWF, GFS, AROME, ARPEGE et ICON-EU contre la réalité

Période : 2025-12-27 au 2026-12-26. Vérité : Météo-France, station VATRY-AERO (48.777 N, 4.165 E). Prévisions : Open-Meteo Previous Runs (même point).

Méthode : on apprend les biais sur une semaine sur deux et on mesure le gain sur les autres semaines (jamais vues).
Erreur = écart moyen absolu. J+0 = prévision du jour même, J+3 = faite 3 jours avant.

## Température 2 m (°C)

| Échéance | Modèle | Biais moyen | Erreur brute | Erreur corrigée | + Lune |
|---|---|---|---|---|---|
| J+0 | ECMWF | 0,30 | 0,88 | **0,78** | 0,79 |
| J+0 | GFS | 0,15 | 1,16 | **1,08** | 1,09 |
| J+0 | AROME | -0,02 | 0,58 | **0,56** | 0,57 |
| J+0 | ARPEGE | 0,27 | 1,08 | **0,92** | 0,93 |
| J+0 | ICON | 0,67 | 0,99 | **0,82** | 0,83 |
| J+1 | ECMWF | 0,13 | 1,07 | **0,98** | 0,99 |
| J+1 | GFS | 0,06 | 1,37 | **1,31** | 1,32 |
| J+1 | AROME | 0,19 | 1,17 | **1,12** | 1,15 |
| J+1 | ARPEGE | 0,64 | 1,57 | **1,25** | 1,30 |
| J+1 | ICON | 0,55 | 1,12 | **0,99** | 0,99 |
| J+2 | ECMWF | 0,05 | 1,19 | **1,14** | 1,15 |
| J+2 | GFS | -0,03 | 1,44 | **1,37** | 1,36 |
| J+2 | ARPEGE | 0,79 | 1,79 | **1,43** | 1,51 |
| J+2 | ICON | 0,50 | 1,22 | **1,10** | 1,09 |
| J+3 | ECMWF | -0,04 | 1,31 | **1,27** | 1,27 |
| J+3 | GFS | -0,12 | 1,58 | **1,51** | 1,51 |
| J+3 | ARPEGE | 0,85 | 1,98 | **1,53** | 1,66 |
| J+3 | ICON | 0,48 | 1,39 | **1,27** | 1,27 |
| J+4 | ECMWF | -0,03 | 1,46 | **1,42** | 1,41 |
| J+4 | GFS | -0,08 | 1,79 | **1,73** | 1,74 |
| J+4 | ICON | 0,60 | 1,66 | **1,55** | 1,55 |
| J+5 | ECMWF | -0,08 | 1,80 | **1,76** | 1,76 |
| J+5 | GFS | 0,00 | 2,03 | **2,01** | 2,05 |
| J+6 | ECMWF | -0,09 | 2,14 | **2,06** | 2,10 |
| J+6 | GFS | 0,21 | 2,30 | **2,27** | 2,30 |
| J+7 | ECMWF | -0,09 | 2,33 | **2,22** | 2,27 |
| J+7 | GFS | 0,27 | 2,63 | **2,65** | 2,69 |

Meilleur mélange de tous les modèles (poids appris sur une moitié des semaines, erreur mesurée sur l'autre) :

- J+0 : 74 % AROME + 18 % ICON + 8 % ECMWF -> erreur **0,54** (meilleur modèle seul : AROME 0,56 ; 1455 mesures)
- J+1 : 45 % ECMWF + 36 % ICON + 19 % AROME -> erreur **0,88** (meilleur modèle seul : ECMWF 0,98 ; 1455 mesures)
- J+2 : 50 % ECMWF + 35 % ICON + 11 % ARPEGE -> erreur **1,02** (meilleur modèle seul : ICON 1,09 ; 1432 mesures)
- J+3 : 58 % ECMWF + 28 % ICON + 8 % ARPEGE + 6 % GFS -> erreur **1,15** (meilleur modèle seul : ECMWF 1,27 ; 1455 mesures)
- J+4 : 62 % ECMWF + 22 % ICON + 15 % GFS -> erreur **1,30** (meilleur modèle seul : ECMWF 1,40 ; 1424 mesures)
- J+5 : 66 % ECMWF + 34 % GFS -> erreur **1,65** (meilleur modèle seul : ECMWF 1,76 ; 1455 mesures)
- J+6 : 72 % ECMWF + 28 % GFS -> erreur **1,91** (meilleur modèle seul : ECMWF 2,06 ; 1455 mesures)
- J+7 : 69 % ECMWF + 31 % GFS -> erreur **2,10** (meilleur modèle seul : ECMWF 2,22 ; 1455 mesures)

Meilleur mélange ECMWF/GFS seuls (part d'ECMWF, après correction) : J+0 80 % (erreur 0,77), J+1 80 % (erreur 0,95), J+2 70 % (erreur 1,09), J+3 70 % (erreur 1,22), J+4 70 % (erreur 1,37), J+5 60 % (erreur 1,65), J+6 60 % (erreur 1,90), J+7 70 % (erreur 2,10)

Lune : aucun gain mesurable hors échantillon (écart moyen -0,02 °C), termes mis à zéro dans l'appli.

## Vent 10 m (m/s)

| Échéance | Modèle | Biais moyen | Erreur brute | Erreur corrigée | + Lune |
|---|---|---|---|---|---|
| J+0 | ECMWF | -0,94 | 1,15 | **0,85** | 0,85 |
| J+0 | GFS | -0,41 | 0,90 | **0,84** | 0,83 |
| J+0 | AROME | -0,40 | 0,76 | **0,68** | 0,68 |
| J+0 | ARPEGE | -0,35 | 0,91 | **0,84** | 0,84 |
| J+0 | ICON | -0,93 | 1,12 | **0,82** | 0,82 |
| J+1 | ECMWF | -0,93 | 1,19 | **0,93** | 0,93 |
| J+1 | GFS | -0,35 | 1,00 | **0,97** | 0,97 |
| J+1 | AROME | -0,48 | 0,97 | **0,89** | 0,89 |
| J+1 | ARPEGE | -0,30 | 0,98 | **0,98** | 0,98 |
| J+1 | ICON | -0,94 | 1,21 | **0,94** | 0,94 |
| J+2 | ECMWF | -0,96 | 1,26 | **0,99** | 1,00 |
| J+2 | GFS | -0,36 | 1,09 | **1,06** | 1,06 |
| J+2 | ARPEGE | -0,19 | 1,09 | **1,10** | 1,09 |
| J+2 | ICON | -0,96 | 1,30 | **1,02** | 1,02 |
| J+3 | ECMWF | -1,01 | 1,37 | **1,11** | 1,11 |
| J+3 | GFS | -0,33 | 1,15 | **1,16** | 1,16 |
| J+3 | ARPEGE | -0,18 | 1,10 | **1,12** | 1,10 |
| J+3 | ICON | -0,93 | 1,37 | **1,12** | 1,13 |
| J+4 | ECMWF | -0,99 | 1,45 | **1,21** | 1,21 |
| J+4 | GFS | -0,40 | 1,37 | **1,35** | 1,36 |
| J+4 | ICON | -0,94 | 1,51 | **1,34** | 1,35 |
| J+5 | ECMWF | -0,88 | 1,52 | **1,43** | 1,43 |
| J+5 | GFS | -0,32 | 1,51 | **1,56** | 1,56 |
| J+6 | ECMWF | -0,99 | 1,76 | **1,66** | 1,66 |
| J+6 | GFS | -0,36 | 1,66 | **1,69** | 1,69 |
| J+7 | ECMWF | -0,99 | 1,87 | **1,83** | 1,84 |
| J+7 | GFS | -0,26 | 1,84 | **1,90** | 1,90 |

Meilleur mélange de tous les modèles (poids appris sur une moitié des semaines, erreur mesurée sur l'autre) :

- J+0 : 52 % AROME + 18 % ICON + 14 % ARPEGE + 12 % ECMWF + 5 % GFS -> erreur **0,62** (meilleur modèle seul : AROME 0,68 ; 1455 mesures)
- J+1 : 28 % ECMWF + 25 % AROME + 23 % ICON + 14 % GFS + 10 % ARPEGE -> erreur **0,80** (meilleur modèle seul : AROME 0,89 ; 559 mesures)
- J+2 : 41 % ECMWF + 27 % ICON + 22 % ARPEGE + 10 % GFS -> erreur **0,94** (meilleur modèle seul : ECMWF 1,06 ; 559 mesures)
- J+3 : 37 % ECMWF + 27 % ARPEGE + 26 % GFS + 10 % ICON -> erreur **0,99** (meilleur modèle seul : ARPEGE 1,12 ; 559 mesures)
- J+4 : 48 % ECMWF + 32 % ICON + 20 % GFS -> erreur **1,15** (meilleur modèle seul : ECMWF 1,22 ; 1424 mesures)
- J+5 : 72 % ECMWF + 28 % GFS -> erreur **1,35** (meilleur modèle seul : ECMWF 1,43 ; 1455 mesures)
- J+6 : 72 % ECMWF + 28 % GFS -> erreur **1,54** (meilleur modèle seul : ECMWF 1,66 ; 1455 mesures)
- J+7 : 63 % ECMWF + 37 % GFS -> erreur **1,69** (meilleur modèle seul : ECMWF 1,83 ; 1455 mesures)

Meilleur mélange ECMWF/GFS seuls (part d'ECMWF, après correction) : J+0 50 % (erreur 0,77), J+1 50 % (erreur 0,87), J+2 60 % (erreur 0,93), J+3 50 % (erreur 1,04), J+4 70 % (erreur 1,17), J+5 60 % (erreur 1,35), J+6 50 % (erreur 1,51), J+7 60 % (erreur 1,69)

Lune : aucun gain mesurable hors échantillon (écart moyen -0,00 m/s), termes mis à zéro dans l'appli.

## Pluie (cumul par jour)

| Échéance | Modèle | Jours | Erreur (mm/j) | Rapport cumul prévu/observé | Jour de pluie ≥ 1 mm bien prévu |
|---|---|---|---|---|---|
| J+0 | AROME | 354 | 0,77 | 1,18 | 90 % |
| J+0 | ARPEGE | 354 | 0,91 | 1,18 | 86 % |
| J+0 | ECMWF | 354 | 0,99 | 1,39 | 87 % |
| J+0 | GFS | 354 | 1,05 | 1,26 | 88 % |
| J+0 | ICON | 354 | 1,16 | 1,43 | 90 % |
| J+1 | AROME | 354 | 1,02 | 1,28 | 88 % |
| J+1 | ARPEGE | 354 | 0,93 | 1,15 | 85 % |
| J+1 | ECMWF | 354 | 1,12 | 1,33 | 87 % |
| J+1 | GFS | 354 | 1,13 | 1,21 | 88 % |
| J+1 | ICON | 354 | 1,11 | 1,27 | 88 % |
| J+2 | ARPEGE | 354 | 1,16 | 1,23 | 86 % |
| J+2 | ECMWF | 354 | 1,14 | 1,32 | 87 % |
| J+2 | GFS | 354 | 1,25 | 1,31 | 86 % |
| J+2 | ICON | 354 | 1,11 | 1,23 | 85 % |
| J+3 | ARPEGE | 354 | 1,15 | 1,23 | 84 % |
| J+3 | ECMWF | 354 | 1,29 | 1,42 | 84 % |
| J+3 | GFS | 354 | 1,19 | 1,21 | 85 % |
| J+3 | ICON | 349 | 1,27 | 1,24 | 85 % |
| J+4 | ECMWF | 354 | 1,45 | 1,45 | 82 % |
| J+4 | GFS | 354 | 1,46 | 1,27 | 81 % |
| J+4 | ICON | 354 | 1,41 | 1,34 | 79 % |
| J+5 | ECMWF | 348 | 1,35 | 1,20 | 80 % |
| J+5 | GFS | 354 | 1,42 | 0,92 | 81 % |
| J+6 | ECMWF | 354 | 1,62 | 1,42 | 72 % |
| J+6 | GFS | 354 | 1,50 | 0,80 | 79 % |
| J+7 | ECMWF | 348 | 1,88 | 1,43 | 72 % |
| J+7 | GFS | 354 | 1,39 | 0,68 | 77 % |
