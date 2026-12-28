# V15 — commandes avancées du rig

V15 complète le rig pédagogique V13/V14. Elle ajoute une première commutation IK/FK, des commandes de rotation des pieds, des os de doigts et des repères faciaux.

## Ordre requis

1. Activer V13, V14 et V15.
2. Dans V13 : créer le mannequin puis le rig IK.
3. Dans V14 : ajouter les contrôleurs des bras.
4. Dans V15 : cliquer sur **Installer les commandes V15**.

## Fonctions ajoutées

- Curseur IK/FK des bras : 0 = FK, 1 = IK. Il pilote l'influence des contraintes IK V14.
- Curseur IK/FK des jambes : 0 = FK, 1 = IK. Il pilote l'influence des contraintes IK V13.
- Propriété `Foot_Roll` sur chaque contrôleur de pied, reliée à une rotation X et à l'orientation de l'os du pied.
- Os de doigts ajoutés à l'armature : index, majeur, annulaire, auriculaire et pouce.
- Repères faciaux Jaw, Eyes, Brows et Mouth pour organiser un futur rig facial.

## Limites à connaître avant le test

- La commutation IK/FK ne crée pas de système de snapping automatique entre les poses IK et FK. Lors du changement de mode, une correction manuelle peut être nécessaire.
- Le foot roll est une rotation simple sur un axe, pas un mécanisme complet de talon, plante et pointe avec pivots séparés.
- Les os de doigts sont créés, mais le mannequin V13 reste composé de volumes rigides qui ne sont pas skinnés à ces os.
- Les contrôleurs faciaux sont des repères non déformants : aucun mouvement des yeux, de la mâchoire ou de la bouche n'est transféré au maillage.
- Aucun système complet de lip-sync, voix hors ligne, capture de mouvement ou génération IA n'est inclus.
- Le code n'a pas encore été exécuté dans Blender. Teste sur une copie du projet et vérifie les messages de la console.

## Performance

V15 n'ajoute aucune bibliothèque Python tierce. Les os et contrôleurs ajoutés sont légers, mais le viewport et le rendu restent limités par la mémoire et le GPU disponibles.
