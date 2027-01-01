---
name: film-3d-realiste
description: Méthode gratuite pour rendre un film 3D fait avec Blender réaliste et naturel (style film d'animation), une étape à la fois. À utiliser avant de fabriquer ou d'améliorer un film ou une scène 3D, ou quand on entend « réaliste », « naturel », « ça fait faux », « c'est flou » ou « ça bug ».
---

# Film 3D réaliste, une étape à la fois

Ne jamais se contenter de « rends-le réaliste ». On ajoute **une seule chose
précise**, on fait une image de contrôle, on la regarde, puis on passe à la
suivante.

Exemple complet : `video/films-3d/essai-v2/` (film « L'assiette »).

## L'ordre

1. **Formes** : de vrais objets plutôt que des boîtes. Poly Haven (gratuit,
   libre de droits CC0) : `https://api.polyhaven.com/assets?t=models`, puis
   `/files/<nom>`. Mettre quelques objets de vie : plante, casserole, fruits.
2. **Matières photographiées** : bois, mur, parquet, tissu (fonction `pbr()` de
   `riche.py`). Régler l'échelle jusqu'à voir la vraie taille des mailles.
3. **Défauts** : rien n'est uniforme. Petites variations de teint et de
   brillance, grain, relief.
4. **Peau** (`peau.py`) : lumière qui entre un peu dans la peau, moins de rouge,
   relief photographié, brillance irrégulière.
5. **Visage** (`style.py`, `tex.py`) : yeux un peu plus grands, iris détaillé.
   Coin intérieur des sourcils **relevé**, sinon le personnage a l'air fâché.
6. **Lumière** : un seul endroit vraiment lumineux par plan, le reste plus
   sombre. Chaud d'un côté, froid de l'autre. Lumière douce de face sur un
   sourire : une lumière du haut le rend moqueur.
7. **Air et pluie** : gouttes fines et nombreuses, jamais de gros ovales.
8. **Mouvement** : départ et arrêt en douceur, petit recul avant un grand geste,
   le corps qui respire, des clignements irréguliers.
9. **Caméra** : savoir où elle commence, où elle finit et pourquoi elle bouge.
10. **Son** : chaque grand geste a son bruit, et un moment fort a le silence.
11. **Étalonnage** : contraste léger, grain discret, en tout dernier.

## Pièges déjà rencontrés

- **Flou** : dessiner directement en 1080×1920. Ne jamais agrandir.
- **Saccades** : 24 vraies images par seconde. Pas d'images inventées
  (`minterpolate`) : elles déforment la pluie, les mains et les visages.
- **Sauts de caméra** : chaque image doit être indépendante de la précédente.
  Contrôler avec `cont.py` avant le dessin complet.
- **Enfant** : toujours clairement habillé (pyjama à manches longues, col fermé).
- Dessin complet : environ 45 secondes par image avec 4 dessins en parallèle,
  donc plusieurs heures pour 1 min 45. Toujours pouvoir reprendre après un arrêt.

## Contrôle final

Regarder une fois **sans le son**, écouter une fois **sans l'image**, puis
corriger ce qui sonne faux. Ne rien publier sans l'accord de la personne.

## D'où viennent ces idées

Cinq Reels envoyés le 1er janvier 2027 : omeraksu.ai (10 étapes du train de
nuit), geo_decodes (13 mots-clés), varunmahaan_ (mouvement, lumière, caméra,
son), un Reel « 8 étapes » Claude + Blender, et nick_saraev (outils gratuits).
Écarté : Hunyuan3D demande une grosse carte graphique (environ 16 Go), que la
machine de Claude n'a pas.
