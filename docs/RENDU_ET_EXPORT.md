# Rendu et export

## Prévisualisation
- Moteur : Eevee.
- Affichage : Solid pendant le blocking.
- Résolution : 25 à 50 % pour les tests.
- Échantillonnage : valeur basse pour les tests, augmente progressivement si nécessaire.
- Désactive les effets non indispensables pendant l'animation.

## Export vidéo
1. Définis la plage d'images et la cadence.
2. Choisis une résolution adaptée au livrable.
3. Pour un export final, privilégie une sortie image séquence (PNG) afin de pouvoir reprendre après interruption.
4. Assemble ensuite la séquence en vidéo depuis Blender ou un outil local déjà installé.
5. Vérifie la vidéo, le son, le début et la fin avant livraison.

## Organisation
```
Projet/
  scene/
  assets/
  textures/
  audio/
  renders/test/
  renders/final/
  exports/
```

Ne rends jamais directement dans un dossier contenant des fichiers importants sans vérifier le chemin.
