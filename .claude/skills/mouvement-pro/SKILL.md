---
name: mouvement-pro
description: Titres, cartons de fin, logos animés, chiffres et graphiques en mouvement d'aspect professionnel, gratuits et faits en code, plus le contrôle d'export d'un Reel (couleurs, zone sûre, son). À utiliser pour tout texte, logo ou graphique animé (Résonance Studio, OneLine Labs, Lumière pour ton cœur), et avant de publier n'importe quelle vidéo verticale. Ne sert pas à animer des personnages (voir film-3d-realiste).
---

# Mouvement professionnel

Adapté du pack « motion-graphics-skills » de Charlie Hills (licence MIT, copie dans
`references/`). Nous gardons les idées utiles, pas les 15 skills, qui se répètent.

## Avant de commencer

- Marque : Résonance Studio = nuit `#0b242b`, orange `#ff9d1e`, jaune `#ffd069`, vert d'eau
  `#62c6b8`, police Figtree. Autres projets : reprendre les couleurs de leurs vidéos déjà
  publiées. Ne jamais inventer une couleur et l'appeler « la marque ».
- Chiffres, témoignages, prix : seulement des vrais, avec leur source. Sinon « exemple » à l'écran.
- D'une vidéo de référence, prendre le rythme et l'idée. Jamais son logo, son texte, ses personnages.

## Les règles qui font « pro »

1. **Un objet se transforme en un autre.** Un micro devient un téléphone. Un simple fondu d'une
   image à l'autre fait bon marché.
2. **Un seul changement à la fois**, et l'objet principal remplit 60 à 70 % de l'image.
3. **Décaler** : lettres, cartes et lignes partent l'une après l'autre, jamais toutes ensemble.
4. **Jamais de mouvement à vitesse constante.** Départ et arrivée doux, ou un petit ressort.
5. **Une trace du départ** (contour léger) aide l'œil à suivre.
6. **Tenir l'image finie** au moins 1,2 s (3 s pour un nom ou un contact), avec une petite
   chose encore vivante.
7. **Au plus 5 mots** à la fois sur un carton. Petits textes : 34 px minimum en 1080 × 1920.
8. Interdits : lueurs partout, rebonds exagérés, lettres tapées une à une sur un titre,
   dégradé dans le texte, icônes toutes faites.
9. **La voix passe avant les bruitages.** Peu de sons : seulement une action visible.

## Choisir un effet

`references/effets.md` décrit 16 effets, avec le minutage. Les plus utiles pour nous :

| Besoin | Effet |
|---|---|
| Fin de vidéo avec le nom ou le logo | 16 Particle logo, ou un objet qui se transforme |
| Titre d'un épisode | 09 Masked type |
| Montrer une app ou un skill (OneLine Labs) | 01 Button → player, 02 Search → results |
| Faire lire une seule phrase | 14 Glass focus |
| Un podcast qui devient plusieurs Reels | 15 Flowing paths |
| Un vrai résultat chiffré | 05 Chart morph, 06 Dashboard zoom |

Les boucles de 8 s sont trop lentes dans un Reel : garder le mouvement (1 à 2 s), puis tenir.

## Fabriquer

Une page HTML autonome avec `window.seek(secondes)` : chaque image dépend seulement du temps
(pas de hasard sans graine, pas d'animation CSS qui tourne seule, police incluse).

```
node scripts/rendre_html.cjs page.html images/ 5
ffmpeg -framerate 30 -i images/%05d.png -pix_fmt yuv420p -crf 16 brut.mp4
scripts/export_reel.sh brut.mp4 final.mp4
```

Exemple complet : `video/resonance-fin/page.html` (le micro devient un téléphone, 5 s), la fin
animée de Résonance Studio.

HyperFrames et Remotion, déjà installés, conviennent aussi pour une vidéo plus longue.

## Zone sûre d'un Reel (1080 × 1920)

Instagram pose ses boutons et sa légende sur l'image. Mots et logos : entre y 360 et y 1420, et
pas dans les 120 px de droite. Repères donnés par l'auteur du pack, pas par Instagram : en cas
de doute, regarder le Reel en ligne sur un téléphone.

## Export : toujours vérifier

`export_reel.sh` écrit l'étiquette de couleur **bt709**. Sans elle, le téléphone devine, et les
oranges et les peaux peuvent changer un peu. Nos vidéos d'avant le 2 janvier 2027 ne l'avaient
pas. Depuis des PNG, on peut aussi le faire directement dans ffmpeg :
`scale=out_color_matrix=bt709:out_range=tv` puis `-colorspace bt709 -color_primaries bt709
-color_trc bt709 -color_range tv`.

## Contrôle avant de montrer

- Images au début, au milieu du mouvement, à l'arrivée et à la fin : rien de coupé, rien qui se
  chevauche, chaque mot exact.
- Une image réduite à 200 px de large : on comprend encore ?
- Les 3 premières secondes arrêteraient-elles **ton** pouce ? Sinon, les refaire d'abord.
- Une correction à la fois, en gardant la version d'avant.
