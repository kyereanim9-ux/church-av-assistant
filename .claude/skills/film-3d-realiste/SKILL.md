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

## Deux styles possibles

- **Réaliste** (`video/films-3d/essai-v2/`) : vrais corps humains, longues heures
  de dessin, le moindre défaut se voit.
- **Dessin animé 3D** (`video/films-3d/essai-dessin-anime/`) : formes rondes, grandes
  émotions, plus facile à rendre vivant. Personnages toujours **inventés**,
  jamais copiés d'un autre créateur.

## Des yeux qui ne font pas peur

- Peu de blanc autour de l'iris : iris large, paupière posée dessus.
- Un grand reflet et un petit, pas plus. Pas de reflet carré de lampe.
- Iris plus clair en bas qu'en haut, avec de fines fibres.
- Le regard **saute** en moins d'un dixième de seconde puis se pose. Il ne
  glisse jamais lentement. Les yeux partent avant la tête.

## Un mouvement qui n'est pas robotique

- Préparation (petit recul), geste, dépassement léger, retour au calme.
- Rien ne bouge en même temps : yeux, tête, corps, puis cheveux et tissu.
- Pieds fixés au sol ; quand l'épaule avance, la hanche opposée recule.
- Pour marcher, s'asseoir ou porter : partir de **mouvements de vraies
  personnes** (captation de mouvement), par exemple ACCAD, Ohio State
  University (CC BY 3.0 : citer la source), plutôt que de tout inventer.
- Tissus et cheveux : une vraie simulation, même légère.

Ça marche (1er janvier 2027) : `mocap.py` lit les fichiers BVH de l'ACCAD
(`https://accad.osu.edu/sites/accad.osu.edu/files/Female1_bvh.zip`, `Male1_bvh.zip`,
`Male2_bvh.zip`, environ 300 mouvements). `vivant.py` les pose sur la petite fille
de dessin animé, `mocap_rig.py` sur les personnages réalistes.
- `python mocap.py <nom> <nom>` dessine les mouvements en bâtons pour choisir.
- Pour un personnage immobile, ajouter les petits mouvements de
  `Female1_D2_Wait` au lieu de sinus réguliers.
- Citer dans la légende : « Mouvements : Open Motion Project, ACCAD, The Ohio
  State University (CC BY 3.0), modifiés ».

## Caméra et pluie

- Un seul mouvement de caméra par plan : avancer = intimité, reculer = solitude,
  par-dessus l'épaule = dialogue, mise au point qui change = révélation.
- Pluie crédible : sol mouillé plus foncé, flaques, ronds dans l'eau, pluie
  éclairée de derrière, reflets étirés, buée, lumière chaude à l'intérieur.

## Pièges déjà rencontrés

- **Flou** : dessiner directement en 1080×1920. Ne jamais agrandir.
- **Saccades** : 24 vraies images par seconde. Pas d'images inventées
  (`minterpolate`) : elles déforment la pluie, les mains et les visages.
- **Sauts de caméra** : chaque image doit être indépendante de la précédente.
  Contrôler avec `cont.py` avant le dessin complet.
- **Enfant** : toujours clairement habillé (pyjama à manches longues, col fermé).
- Dessin complet : environ 45 secondes par image avec 4 dessins en parallèle,
  donc plusieurs heures pour 1 min 45. Toujours pouvoir reprendre après un arrêt.

## Retour du 1er janvier 2027 : ce qui faisait encore « faux »

- **Pixels qui bougent** : 3 échantillons par image + débruitage image par image = grain qui scintille. Au moins 4 échantillons, lumière indirecte limitée (`sample_clamp_indirect=2`), puis `stable.py` : chaque image est moyennée avec ses voisines recalées sur le mouvement (scintillement divisé par 3 sur l'essai, sans flou visible).
- **Fenêtre plate comme une photo** : jamais un simple panneau derrière un cadre. Percer le mur, donner de l'épaisseur, et construire le dehors pour de vrai (maisons, sapins, neige, lune au loin) : il glisse alors quand la caméra bouge.
- **Accroupi bizarre** : un geste doit avoir un but. Choisir une capture avec une action (marcher vers un objet, le ramasser, le serrer), pas juste « s'asseoir ».
- **Sourire collé** : sourire petit et fermé ; les joues montent, les paupières suivent. `perso.py` déforme la tête avec le sourire.
- **Un seul plan = pas un film** : cinq plans courts (large, au ras du sol, latéral, gros plan, dehors par la fenêtre), chacun avec un mouvement de caméra lent et une raison.
- Toujours un brouillon petit format de TOUS les plans, une image sur deux, avant le rendu final : il a montré une caméra qui traversait un mur et un doudou qui quittait les mains.
- Les positions des bras dans `Vivante` sont relatives au bassin : ajouter `f['hip']` pour placer un objet dans les mains.

## Contrôle final

Regarder une fois **sans le son**, écouter une fois **sans l'image**, puis
corriger ce qui sonne faux. Ne rien publier sans l'accord de la personne.

## D'où viennent ces idées

Cinq Reels envoyés le 1er janvier 2027 : omeraksu.ai (10 étapes du train de
nuit), geo_decodes (13 mots-clés), varunmahaan_ (mouvement, lumière, caméra,
son), un Reel « 8 étapes » Claude + Blender, et nick_saraev (outils gratuits).
Écarté : Hunyuan3D demande une grosse carte graphique (environ 16 Go), que la
machine de Claude n'a pas.

Dix-sept autres Reels le même jour, surtout : « Mac » de Mukaram Hussain (dessin
animé 3D avec Claude et Blender), 15 mots du mouvement (Wukong), mots de la
pluie, mouvements de caméra, chapter28 (peau, yeux, mains et tissu par le code ;
vraie captation de mouvement ACCAD ; carte graphique nécessaire).
Outils payants vus, à ne jamais utiliser sans donner le prix et attendre un
oui : Higgsfield, Magnific. Skill gratuit vu, à relire avant toute
installation : `sanskarprajapati/claude-2D-animation` (demande un générateur
d'images à côté).

## Leçons du 1er janvier au soir (taille, tremblements, lumière)

- **Taille d'un enfant** : mesurer, ne pas juger à l'œil. Enfant de 4 ans = 1,05 m ; porte 2,05 m (deux fois sa taille) ;
  rebord de fenêtre vers 0,90 m (85 % de sa taille) ; lit 1,90 m de long. Toujours mettre une porte ou un meuble d'adulte
  dans le plan large, et filmer à hauteur d'adulte : une caméra basse et proche transforme un enfant en géant.
- **Réduire le personnage, pas la chambre** : un objet vide parent (personnage + accessoires) réduit autour d'un point du sol.
- **Tremblements** : ils viennent des détails fins (boucles, tricot, mains, rideaux) calculés avec trop peu d'échantillons.
  `tremble.py` montre où ça bouge. Au moins 16 échantillons, relief du tissu faible, mouvements lissés, puis `stable.py`.
- **Lumière de contour + halo doux** (Reel Dhc7XVkoCci) : une lampe chaude et une froide derrière le personnage, halo ajouté
  après le calcul (`col.py`), donc sans bruit.
- **Regard** : borner les yeux par rapport à la tête. **Luminosité** : regarder l'image finale sur fond clair, éclaircir si besoin.
- **Service gratuit Kaggle** : conditions = usage non commercial seulement (lu le 1er janvier 2027).

## Style « film animé » des adultes (1er janvier, Daniel et Grace)

- **Ne pas étirer un visage réaliste** pour faire « animé » : le résultat fait peur. Mettre une vraie tête de dessin animé
  (celle de la petite fille, forme et coiffure adaptées) sur le corps réaliste : `essai-daniel-grace/anime/tete.py`.
- Barbe et cheveux = une forme nette, jamais des poils collés. Cou = tube recalculé à chaque image entre la tête et le buste.
- **Pieds** : mesurer le point le plus bas des chaussures à chaque image et poser le personnage dessus (`au_sol`).
- **Mains qui se touchent** : vérifier en gros plan qu'une main est posée sur l'autre, jamais dedans.
- Manches et mains des femmes : affiner (bras 0,7, mains 0,8), sinon le pull standard donne des bras d'homme.
- Finir sur un gros plan du sourire : en plan large, on ne le voit pas.

## La famille Lumière (2 janvier 2027) : partir de là pour toute nouvelle histoire

`video/films-3d/famille-lumiere/` : petite fille, Daniel, Grace, salon, chambre et gestes prêts (marcher, s'asseoir, prier,
pleurer, sourire, se serrer dans les bras). Une histoire = un fichier `.json`. Lire `LISEZMOI.md` avant de coder quoi que ce soit.

Leçons du jour :

- **Pas de mouvement d'adulte sur un enfant** : il marche alors « comme une grand-mère ». Petits pas vifs, dos droit,
  genoux qui plient pour s'accroupir.
- **Marche d'un petit enfant** (mesurée sur de vraies vidéos envoyées le 2 janvier) : environ 3 pas par seconde, pas courts ;
  bras presque immobiles, un peu écartés du corps, avec un **petit** balancement ; le corps penche de 2 à 4° vers le pied posé ;
  tête stable ; talon d'abord, pointe levée ; il s'arrête, regarde, repart. Plus l'enfant est grand, plus les bras balancent.
- **Bras et jambes opposés** : jambe droite devant = bras gauche devant. Le mesurer (corrélation pied et main du même côté
  proche de -1), ne pas le juger à l'œil : un signe inversé a fait marcher la petite fille « à l'amble ».
- **Pied posé = position fixe.** Calculer d'abord où et quand chaque pied se pose, puis faire suivre le bassin. Mélanger deux
  mouvements pendant que le corps tourne fait glisser le pied.
- **Mains qui se touchent** : mesurer la pénétration (`mains.py`) et chercher la pose par calcul, jamais à l'œil.
- **Un geste commence avant le contact** : partir à distance, faire un petit pas, ouvrir les bras, puis serrer.
- **Trous entre deux vêtements** : ajouter une couche de la même couleur dessous, ou rentrer le tissu sous la ceinture.
- **Jupe** : la recalculer à chaque image d'après les jambes (`jupe_vive`).
- **Une seule échelle** : tout en mètres. Mesurer la taille totale du personnage, tête comprise, avant de le poser dans un décor.
- **Cadrage** : repérer les visages à cinq moments du plan avant le calcul ; un cadrage refait à chaque image tremble.
- **Enfant à côté de ses parents** : la tête de l'enfant doit être à peine plus large que celle des adultes, sinon il a l'air d'un géant, même à la bonne taille (retour du 2 janvier). Toujours vérifier l'enfant ET les parents dans la même image.

## Un enfant doit ressembler à un enfant (pas à une grand-mère)

- Ce qui vieillit un personnage : buste plus large que la tête, ventre en cloche, gros cou, gros bras, grandes mains, sourcils épais et bas.
- Enfant de 3 ans stylisé : buste plus étroit que la tête, épaules étroites et tombantes, cou fin et court, bras et jambes fins, petites mains, environ 3 têtes de haut.
- Visage jeune : grands yeux placés bas, petit nez, sourcils fins, joues pleines, menton doux, grand front.
- Marche : varier un peu la durée et la longueur de chaque pas (5 à 10 %), sinon elle paraît mécanique. Recaler ensuite les bruits de pas.

## Les mains ne flottent jamais

- Une main au repos touche toujours quelque chose : cuisse, genou, autre main, accoudoir.
- Mesurer le contact au lieu de le juger à l'œil : lancer des rayons de la main vers la surface, chercher la position où la paume et chaque doigt sont à 1 ou 2 mm, puis plier chaque doigt jusqu'à ce qu'il touche (`essai-daniel-grace/contact.py`).
- Enregistrer la main dans le repère de la cuisse : elle suit la jambe quand la personne se lève. Refaire la mesure pour chaque posture (assis, à genoux).
- Se lever : les mains poussent sur les cuisses, puis glissent vers l'extérieur et pendent le long du corps, sans traverser la jambe.
- Deux mains qui se tiennent : doigts presque droits et détendus, le pouce se referme en dernier.
