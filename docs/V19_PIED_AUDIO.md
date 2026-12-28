# V19 — déroulé du pied et animation audio

## Déroulé du pied

Le bouton d'installation crée une chaîne de pivots talon → plante → pointe et conserve la position monde du contrôleur IK V13. Les propriétés Heel_Roll, Ball_Roll, Toe_Roll et Foot_Bank du contrôleur pilotent les pivots par drivers. Les valeurs sont en radians. Les réglages restent animables avec des clés sur les propriétés personnalisées du contrôleur.

Installer après la création du rig V13. Si le contrôleur possède déjà un parent créé par un autre système, l'opérateur refuse de modifier cette hiérarchie. Sauvegarder avant l'installation. La géométrie des pivots est calibrée sur le mannequin de dimensions standard V13 ; adapter les positions des empties si le personnage a une autre taille ou proportion.

La propriété Foot_Roll historique de V15 reste une orientation de cheville distincte. Utiliser avec modération pour éviter de cumuler une rotation de cheville et des rotations de pivots.

## Animation de bouche depuis un WAV

Le générateur lit localement un fichier WAV PCM non compressé 16 bits et calcule l'amplitude RMS de chaque tranche correspondant à une image. Il anime la shape key V16 Bouche_Ouverte avec un seuil et une sensibilité réglables. Aucun service externe, paquet tiers ou connexion Internet n'est utilisé.

**Limite importante :** l'amplitude audio n'identifie pas les phonèmes. L'outil anime une ouverture de bouche approximative, sans distinguer A, O, E, consonnes ou silences phonétiques avec fiabilité. Pour une synchronisation labiale intelligible, corriger manuellement les visèmes avec le séquenceur V17 ou dans le graphe d'animation.

## Validation

V19 vise Blender 3.6+ avec API Python classique. Le code n'a pas été exécuté dans une session Blender réelle pendant la publication. Vérifier drivers, pivots et shape keys sur une copie de la scène avant de l'utiliser en production.
