# La famille Lumière

Des personnages, deux décors et des gestes déjà prêts. Une histoire = un fichier `.json` avec une liste de plans.
Il n'y a plus de mouvement à recoder pour chaque film.

## Ce qui existe

- **Personnages** : `Enfant` (petite fille, environ 0,92 m, tête à peine plus large que celle des parents, toujours en pyjama fermé), `Daniel` (`N`), `Grace` (`R`, jupe qui suit ses jambes).
- **Lieux** : `salon` (soir de pluie), `chambre` (nuit de neige, ramenée en mètres).
- **Gestes des adultes** : `debout`, `marcher`, `assis`, `lever`, `asseoir`, `prier` (`"options":{"assise":true}` pour assis), `pleurer`, `serrer` (deux adultes), `accueillir` (à genoux, pour l'enfant).
- **Gestes de l'enfant** : `debout`, `marcher`, `assis` (canapé, ou `"options":{"sol":true}`), `prier`, `pleurer`, `sauter`, `serrer` (court dans les bras du parent).
- **Visages** : `neutre`, `sourire`, `joie`, `triste`, `pleure` (larmes), `tendre`, `paisible` (yeux fermés), `surpris`.
  Un visage qui change : `["triste","sourire",1.0,2.0]` (de 1 s à 2 s).
- **Caméra** : `cadre` = `gros`, `moyen` ou `large` ; `sur` = qui on voit ; `angle` en degrés ; `avance` (zoom lent). Le cadrage se règle tout seul.

## Écrire un plan

```json
{"plan":"calin","lieu":"salon","duree":3,
 "gens":{"Daniel":{"place":[-0.3,-1.1],"tourne":"Enfant","fait":"accueillir","visage":"tendre","regarde":"Enfant"},
         "Enfant":{"place":[0.06,-1.1],"tourne":"Daniel","fait":"serrer","visage":"paisible"}},
 "camera":{"cadre":"moyen","sur":["Daniel","Enfant"],"angle":-28}}
```

Distances en mètres. Câlin de deux adultes : 33 cm entre eux. Parent à genoux et enfant : 36 cm.
Pour marcher, donner `vers` (le point d'arrivée) ; les pieds posés ne glissent pas.

## Lancer

Depuis le dossier de travail de Daniel et Grace (il faut `jeu4.py`, `dg2.py`, `anime2.py`, `tete2.py`, les deux `.blend` et le dossier `toon/` de la petite fille à côté) :

```bash
bash an/ess.sh calin:60            # une image d'essai, 30 s
bash an/mvt.sh calin               # le mouvement en petit
HISTOIRE=an/histoire.json TH=2 EXP=.65 python an/famille.py calin 0,1 sortie/ 12 1280 --r   # le plan entier
```
