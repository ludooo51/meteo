# Vérification sur un an : ECMWF, GFS, AROME, ARPEGE et ICON-EU contre la réalité

Période : 2025-12-20 au 2026-12-19. Vérité : Météo-France, station VATRY-AERO (48.777 N, 4.165 E). Prévisions : Open-Meteo Previous Runs (même point).

Méthode : on apprend les biais sur une semaine sur deux et on mesure le gain sur les autres semaines (jamais vues).
Erreur = écart moyen absolu. J+0 = prévision du jour même, J+3 = faite 3 jours avant.

## Température 2 m (°C)

| Échéance | Modèle | Biais moyen | Erreur brute | Erreur corrigée | + Lune |
|---|---|---|---|---|---|
| J+0 | ECMWF | 0,30 | 0,88 | **0,78** | 0,79 |
| J+0 | GFS | 0,15 | 1,16 | **1,09** | 1,09 |
| J+0 | AROME | -0,02 | 0,58 | **0,56** | 0,57 |
| J+0 | ARPEGE | 0,27 | 1,08 | **0,92** | 0,93 |
| J+0 | ICON | 0,67 | 0,99 | **0,82** | 0,83 |
| J+1 | ECMWF | 0,13 | 1,07 | **0,98** | 0,99 |
| J+1 | GFS | 0,06 | 1,37 | **1,31** | 1,32 |
| J+1 | AROME | 0,19 | 1,17 | **1,11** | 1,15 |
| J+1 | ARPEGE | 0,64 | 1,57 | **1,25** | 1,29 |
| J+1 | ICON | 0,55 | 1,12 | **0,99** | 0,99 |
| J+2 | ECMWF | 0,05 | 1,19 | **1,14** | 1,15 |
| J+2 | GFS | -0,03 | 1,44 | **1,37** | 1,37 |
| J+2 | ARPEGE | 0,78 | 1,79 | **1,43** | 1,52 |
| J+2 | ICON | 0,50 | 1,22 | **1,10** | 1,09 |
| J+3 | ECMWF | -0,05 | 1,31 | **1,27** | 1,28 |
| J+3 | GFS | -0,12 | 1,58 | **1,53** | 1,53 |
| J+3 | ARPEGE | 0,83 | 1,98 | **1,54** | 1,67 |
| J+3 | ICON | 0,47 | 1,39 | **1,27** | 1,27 |
| J+4 | ECMWF | -0,04 | 1,46 | **1,43** | 1,42 |
| J+4 | GFS | -0,08 | 1,78 | **1,73** | 1,75 |
| J+4 | ICON | 0,59 | 1,66 | **1,55** | 1,55 |
| J+5 | ECMWF | -0,10 | 1,81 | **1,76** | 1,77 |
| J+5 | GFS | -0,02 | 2,04 | **2,02** | 2,05 |
| J+6 | ECMWF | -0,14 | 2,17 | **2,08** | 2,12 |
| J+6 | GFS | 0,18 | 2,31 | **2,28** | 2,31 |
| J+7 | ECMWF | -0,10 | 2,34 | **2,23** | 2,27 |
| J+7 | GFS | 0,26 | 2,64 | **2,65** | 2,67 |

Meilleur mélange de tous les modèles (poids appris sur une moitié des semaines, erreur mesurée sur l'autre) :

- J+0 : 72 % AROME + 19 % ICON + 9 % ECMWF -> erreur **0,54** (meilleur modèle seul : AROME 0,56 ; 1463 mesures)
- J+1 : 45 % ECMWF + 35 % ICON + 18 % AROME -> erreur **0,88** (meilleur modèle seul : ECMWF 0,98 ; 1463 mesures)
- J+2 : 49 % ECMWF + 34 % ICON + 12 % ARPEGE + 5 % GFS -> erreur **1,01** (meilleur modèle seul : ICON 1,09 ; 1440 mesures)
- J+3 : 57 % ECMWF + 27 % ICON + 8 % GFS + 8 % ARPEGE -> erreur **1,15** (meilleur modèle seul : ECMWF 1,27 ; 1463 mesures)
- J+4 : 62 % ECMWF + 23 % ICON + 15 % GFS -> erreur **1,30** (meilleur modèle seul : ECMWF 1,41 ; 1432 mesures)
- J+5 : 66 % ECMWF + 34 % GFS -> erreur **1,66** (meilleur modèle seul : ECMWF 1,76 ; 1463 mesures)
- J+6 : 71 % ECMWF + 29 % GFS -> erreur **1,93** (meilleur modèle seul : ECMWF 2,08 ; 1463 mesures)
- J+7 : 69 % ECMWF + 31 % GFS -> erreur **2,11** (meilleur modèle seul : ECMWF 2,23 ; 1463 mesures)

Meilleur mélange ECMWF/GFS seuls (part d'ECMWF, après correction) : J+0 80 % (erreur 0,77), J+1 80 % (erreur 0,95), J+2 70 % (erreur 1,09), J+3 70 % (erreur 1,22), J+4 70 % (erreur 1,38), J+5 70 % (erreur 1,66), J+6 60 % (erreur 1,92), J+7 70 % (erreur 2,11)

Lune : aucun gain mesurable hors échantillon (écart moyen -0,02 °C), termes mis à zéro dans l'appli.

## Vent 10 m (m/s)

| Échéance | Modèle | Biais moyen | Erreur brute | Erreur corrigée | + Lune |
|---|---|---|---|---|---|
| J+0 | ECMWF | -0,93 | 1,14 | **0,85** | 0,85 |
| J+0 | GFS | -0,41 | 0,90 | **0,83** | 0,83 |
| J+0 | AROME | -0,39 | 0,76 | **0,68** | 0,68 |
| J+0 | ARPEGE | -0,35 | 0,91 | **0,84** | 0,84 |
| J+0 | ICON | -0,92 | 1,12 | **0,82** | 0,82 |
| J+1 | ECMWF | -0,92 | 1,18 | **0,93** | 0,93 |
| J+1 | GFS | -0,35 | 1,00 | **0,96** | 0,96 |
| J+1 | AROME | -0,48 | 0,96 | **0,88** | 0,89 |
| J+1 | ARPEGE | -0,30 | 0,97 | **0,97** | 0,98 |
| J+1 | ICON | -0,94 | 1,20 | **0,93** | 0,94 |
| J+2 | ECMWF | -0,95 | 1,25 | **0,99** | 0,99 |
| J+2 | GFS | -0,36 | 1,09 | **1,05** | 1,05 |
| J+2 | ARPEGE | -0,21 | 1,08 | **1,09** | 1,09 |
| J+2 | ICON | -0,96 | 1,29 | **1,01** | 1,02 |
| J+3 | ECMWF | -1,01 | 1,36 | **1,10** | 1,10 |
| J+3 | GFS | -0,34 | 1,15 | **1,14** | 1,14 |
| J+3 | ARPEGE | -0,18 | 1,09 | **1,13** | 1,13 |
| J+3 | ICON | -0,92 | 1,36 | **1,12** | 1,12 |
| J+4 | ECMWF | -0,97 | 1,43 | **1,21** | 1,20 |
| J+4 | GFS | -0,38 | 1,36 | **1,33** | 1,34 |
| J+4 | ICON | -0,93 | 1,50 | **1,33** | 1,33 |
| J+5 | ECMWF | -0,87 | 1,51 | **1,43** | 1,43 |
| J+5 | GFS | -0,31 | 1,50 | **1,55** | 1,54 |
| J+6 | ECMWF | -0,99 | 1,75 | **1,66** | 1,66 |
| J+6 | GFS | -0,37 | 1,66 | **1,66** | 1,66 |
| J+7 | ECMWF | -1,01 | 1,86 | **1,81** | 1,82 |
| J+7 | GFS | -0,27 | 1,84 | **1,88** | 1,88 |

Meilleur mélange de tous les modèles (poids appris sur une moitié des semaines, erreur mesurée sur l'autre) :

- J+0 : 51 % AROME + 19 % ICON + 13 % ARPEGE + 12 % ECMWF + 5 % GFS -> erreur **0,62** (meilleur modèle seul : AROME 0,68 ; 1463 mesures)
- J+1 : 29 % ICON + 27 % ECMWF + 23 % AROME + 14 % GFS + 7 % ARPEGE -> erreur **0,79** (meilleur modèle seul : AROME 0,88 ; 551 mesures)
- J+2 : 36 % ECMWF + 32 % ICON + 24 % ARPEGE + 8 % GFS -> erreur **0,93** (meilleur modèle seul : ECMWF 1,05 ; 551 mesures)
- J+3 : 43 % ECMWF + 25 % GFS + 23 % ARPEGE + 8 % ICON -> erreur **1,00** (meilleur modèle seul : ARPEGE 1,13 ; 551 mesures)
- J+4 : 49 % ECMWF + 33 % ICON + 18 % GFS -> erreur **1,14** (meilleur modèle seul : ECMWF 1,21 ; 1432 mesures)
- J+5 : 72 % ECMWF + 28 % GFS -> erreur **1,35** (meilleur modèle seul : ECMWF 1,43 ; 1463 mesures)
- J+6 : 72 % ECMWF + 28 % GFS -> erreur **1,53** (meilleur modèle seul : ECMWF 1,66 ; 1463 mesures)
- J+7 : 64 % ECMWF + 36 % GFS -> erreur **1,68** (meilleur modèle seul : ECMWF 1,81 ; 1463 mesures)

Meilleur mélange ECMWF/GFS seuls (part d'ECMWF, après correction) : J+0 50 % (erreur 0,77), J+1 50 % (erreur 0,86), J+2 60 % (erreur 0,93), J+3 50 % (erreur 1,03), J+4 70 % (erreur 1,16), J+5 60 % (erreur 1,35), J+6 50 % (erreur 1,49), J+7 60 % (erreur 1,67)

Lune : aucun gain mesurable hors échantillon (écart moyen -0,00 m/s), termes mis à zéro dans l'appli.

## Pluie (cumul par jour)

| Échéance | Modèle | Jours | Erreur (mm/j) | Rapport cumul prévu/observé | Jour de pluie ≥ 1 mm bien prévu |
|---|---|---|---|---|---|
| J+0 | AROME | 354 | 0,75 | 1,16 | 90 % |
| J+0 | ARPEGE | 354 | 0,89 | 1,18 | 87 % |
| J+0 | ECMWF | 354 | 0,98 | 1,39 | 87 % |
| J+0 | GFS | 354 | 1,05 | 1,27 | 87 % |
| J+0 | ICON | 354 | 1,13 | 1,43 | 90 % |
| J+1 | AROME | 354 | 0,99 | 1,25 | 88 % |
| J+1 | ARPEGE | 354 | 0,91 | 1,13 | 85 % |
| J+1 | ECMWF | 354 | 1,10 | 1,34 | 87 % |
| J+1 | GFS | 354 | 1,11 | 1,21 | 88 % |
| J+1 | ICON | 354 | 1,07 | 1,24 | 88 % |
| J+2 | ARPEGE | 354 | 1,15 | 1,22 | 86 % |
| J+2 | ECMWF | 354 | 1,13 | 1,33 | 88 % |
| J+2 | GFS | 354 | 1,25 | 1,33 | 86 % |
| J+2 | ICON | 354 | 1,10 | 1,22 | 85 % |
| J+3 | ARPEGE | 354 | 1,12 | 1,22 | 84 % |
| J+3 | ECMWF | 354 | 1,26 | 1,39 | 84 % |
| J+3 | GFS | 354 | 1,22 | 1,25 | 85 % |
| J+3 | ICON | 349 | 1,24 | 1,22 | 85 % |
| J+4 | ECMWF | 354 | 1,41 | 1,42 | 83 % |
| J+4 | GFS | 354 | 1,47 | 1,30 | 80 % |
| J+4 | ICON | 354 | 1,38 | 1,32 | 79 % |
| J+5 | ECMWF | 348 | 1,32 | 1,20 | 80 % |
| J+5 | GFS | 354 | 1,40 | 0,93 | 81 % |
| J+6 | ECMWF | 354 | 1,60 | 1,41 | 73 % |
| J+6 | GFS | 354 | 1,49 | 0,80 | 79 % |
| J+7 | ECMWF | 348 | 1,85 | 1,41 | 72 % |
| J+7 | GFS | 354 | 1,40 | 0,68 | 77 % |
