---
name: sons-earshot
description: Fabriquer gratuitement les bruitages d'une vidéo (pas, pluie, vent, tissu, porte, objets) avec Earshot, calculés sur place. À utiliser dès qu'un film, un Reel ou un Short a besoin d'un vrai son d'ambiance ou de bruitages.
---

# Bruitages gratuits avec Earshot

Outil libre (licence MIT) de Leon Lin : https://github.com/Leonxlnx/earshot. Il fabrique les sons par calcul,
sans clé, sans abonnement et sans téléchargement au moment de créer un son.
Code relu le 2 janvier 2027, version `613c867` : rien de suspect trouvé dans le cœur de l'outil.

## Installer (environ 1 minute, dans un dossier à part)

```bash
git clone https://github.com/Leonxlnx/earshot /tmp/earshot && git -C /tmp/earshot fetch --depth 1 origin 613c867 ; git -C /tmp/earshot checkout -q 613c867
python3 -m venv /tmp/earshot_env && /tmp/earshot_env/bin/pip install -q /tmp/earshot
```

Ne pas prendre `earshot` sur PyPI : c'est un autre projet. Une version plus récente doit être relue avant d'être installée.

## Créer un son

```bash
earshot make "rain on a window at night" -o pluie.wav --dur 18          # ambiance qui tourne en boucle
earshot make "five variations of a footstep" --sound step/wood -o pas.wav   # choisir un son précis
earshot sounds                                                          # toute la liste
```

- Écrire la demande **en anglais** et lire la réponse : elle dit quand le son demandé n'existe pas.
- Sons déjà utiles : `rain/window`, `wind/window`, `cloth/rustle`, `step/wood`, `step/floorboard`, `sofa/sit`, `fire/camp`.
- **Pas sur un tapis ou en chaussons** : il n'y en a pas. Prendre `step/wood` et couper les aigus au-dessus de 1100 Hz.
- Toujours plusieurs variantes pour les pas, sinon on entend une machine.

## Mélanger

Le bruitage reste discret sous la voix et le piano. Caler chaque pas sur l'image où le pied touche le sol.
Exemples : `video/films-3d/essai-dessin-anime/son4.py` et `video/films-3d/essai-daniel-grace/anime/son3.py`.
