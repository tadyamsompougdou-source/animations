# V13 — contrôleurs IK de démonstration

La version 13 ajoute des contrôleurs Empty pour les pieds et des pôles de genou, avec contraintes IK sur les jambes. Les contrôleurs se déplacent dans la Vue 3D comme des objets ordinaires.

## Installation
Installe `blender_addon/animation_studio_v13.py` depuis les préférences Blender, puis active Animation Studio V13. Dans la Vue 3D, ouvre la barre latérale N puis Studio Anim.

## Ordre d'utilisation
1. Préparer la scène.
2. Créer le mannequin.
3. Créer le rig IK.
4. Sélectionner `AS13_Foot_CTRL.L` ou `AS13_Foot_CTRL.R` pour déplacer un pied.
5. Déplacer `AS13_Knee_POLE.L/R` pour ajuster l'orientation des genoux.
6. Ajouter un blocking de marche et corriger les contacts à la main.

## Limites
C'est une base pédagogique expérimentale. Les volumes sont des sphères rigides parentées aux os : aucun skinning continu ni déformation de maillage. Le cycle généré est un blocking, pas une marche finalisée. Les contrôleurs ne remplacent pas un rig complet avec IK/FK, switch, contraintes de pied, contrôle des orteils, espace local/global et outils de correction de glissement. Teste dans une copie de fichier : le script n'a pas été exécuté dans Blender pendant sa publication.
