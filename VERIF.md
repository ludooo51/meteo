# Vérification sur un an : ECMWF et GFS contre la réalité

Période : 2025-12-06 au 2026-12-05. Vérité : Météo-France, station VATRY-AERO (48.777 N, 4.165 E). Prévisions : Open-Meteo Previous Runs (même point).

Méthode : on apprend les biais sur une semaine sur deux et on mesure le gain sur les autres semaines (jamais vues).
Erreur = écart moyen absolu. J+0 = prévision du jour même, J+3 = faite 3 jours avant.

## Température 2 m (°C)

| Échéance | Modèle | Biais moyen | Erreur brute | Erreur corrigée | + Lune |
|---|---|---|---|---|---|
| J+0 | ECMWF | 0,30 | 0,87 | **0,78** | 0,78 |
| J+0 | GFS | 0,17 | 1,16 | **1,08** | 1,09 |
| J+1 | ECMWF | 0,15 | 1,06 | **0,97** | 0,98 |
| J+1 | GFS | 0,08 | 1,37 | **1,30** | 1,31 |
| J+2 | ECMWF | 0,07 | 1,18 | **1,12** | 1,13 |
| J+2 | GFS | -0,01 | 1,42 | **1,33** | 1,34 |
| J+3 | ECMWF | -0,03 | 1,29 | **1,25** | 1,25 |
| J+3 | GFS | -0,11 | 1,58 | **1,51** | 1,52 |
| J+4 | ECMWF | -0,02 | 1,44 | **1,41** | 1,40 |
| J+4 | GFS | -0,05 | 1,77 | **1,71** | 1,72 |
| J+5 | ECMWF | -0,12 | 1,79 | **1,75** | 1,75 |
| J+5 | GFS | -0,02 | 2,03 | **2,01** | 2,03 |
| J+6 | ECMWF | -0,15 | 2,18 | **2,08** | 2,12 |
| J+6 | GFS | 0,15 | 2,33 | **2,29** | 2,30 |
| J+7 | ECMWF | -0,09 | 2,33 | **2,23** | 2,29 |
| J+7 | GFS | 0,23 | 2,65 | **2,67** | 2,68 |

Meilleur mélange (part d'ECMWF, après correction) : J+0 80 % (erreur 0,76), J+1 80 % (erreur 0,94), J+2 70 % (erreur 1,07), J+3 70 % (erreur 1,20), J+4 70 % (erreur 1,36), J+5 70 % (erreur 1,64), J+6 60 % (erreur 1,93), J+7 70 % (erreur 2,12)

Lune : aucun gain mesurable hors échantillon (écart moyen -0,01 °C), termes mis à zéro dans l'appli.

## Vent 10 m (m/s)

| Échéance | Modèle | Biais moyen | Erreur brute | Erreur corrigée | + Lune |
|---|---|---|---|---|---|
| J+0 | ECMWF | -0,93 | 1,14 | **0,84** | 0,84 |
| J+0 | GFS | -0,42 | 0,90 | **0,83** | 0,83 |
| J+1 | ECMWF | -0,92 | 1,18 | **0,92** | 0,92 |
| J+1 | GFS | -0,37 | 1,00 | **0,96** | 0,96 |
| J+2 | ECMWF | -0,96 | 1,26 | **0,99** | 0,99 |
| J+2 | GFS | -0,37 | 1,09 | **1,05** | 1,05 |
| J+3 | ECMWF | -1,01 | 1,36 | **1,09** | 1,10 |
| J+3 | GFS | -0,36 | 1,16 | **1,15** | 1,16 |
| J+4 | ECMWF | -1,00 | 1,45 | **1,20** | 1,19 |
| J+4 | GFS | -0,41 | 1,37 | **1,33** | 1,35 |
| J+5 | ECMWF | -0,92 | 1,53 | **1,40** | 1,40 |
| J+5 | GFS | -0,37 | 1,50 | **1,52** | 1,51 |
| J+6 | ECMWF | -1,02 | 1,76 | **1,61** | 1,61 |
| J+6 | GFS | -0,42 | 1,67 | **1,65** | 1,65 |
| J+7 | ECMWF | -1,03 | 1,85 | **1,77** | 1,79 |
| J+7 | GFS | -0,31 | 1,85 | **1,86** | 1,87 |

Meilleur mélange (part d'ECMWF, après correction) : J+0 50 % (erreur 0,76), J+1 60 % (erreur 0,86), J+2 60 % (erreur 0,92), J+3 60 % (erreur 1,03), J+4 70 % (erreur 1,15), J+5 60 % (erreur 1,32), J+6 50 % (erreur 1,46), J+7 60 % (erreur 1,63)

Lune : aucun gain mesurable hors échantillon (écart moyen -0,00 m/s), termes mis à zéro dans l'appli.

## Pluie (cumul par jour)

| Échéance | Modèle | Jours | Erreur (mm/j) | Rapport cumul prévu/observé | Jour de pluie ≥ 1 mm bien prévu |
|---|---|---|---|---|---|
| J+0 | ECMWF | 354 | 0,98 | 1,38 | 87 % |
| J+0 | GFS | 354 | 1,04 | 1,25 | 87 % |
| J+1 | ECMWF | 354 | 1,11 | 1,34 | 87 % |
| J+1 | GFS | 354 | 1,10 | 1,21 | 88 % |
| J+2 | ECMWF | 354 | 1,15 | 1,33 | 87 % |
| J+2 | GFS | 354 | 1,27 | 1,34 | 86 % |
| J+3 | ECMWF | 354 | 1,24 | 1,37 | 85 % |
| J+3 | GFS | 354 | 1,22 | 1,24 | 85 % |
| J+4 | ECMWF | 354 | 1,44 | 1,44 | 82 % |
| J+4 | GFS | 354 | 1,47 | 1,30 | 81 % |
| J+5 | ECMWF | 348 | 1,27 | 1,16 | 81 % |
| J+5 | GFS | 354 | 1,31 | 0,79 | 81 % |
| J+6 | ECMWF | 354 | 1,54 | 1,35 | 74 % |
| J+6 | GFS | 354 | 1,47 | 0,74 | 80 % |
| J+7 | ECMWF | 348 | 1,86 | 1,40 | 73 % |
| J+7 | GFS | 354 | 1,37 | 0,64 | 78 % |
