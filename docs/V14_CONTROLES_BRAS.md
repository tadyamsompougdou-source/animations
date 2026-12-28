# V14 — Contrôleurs des bras

Cette extension ajoute une étape au prototype V13. Elle ne remplace pas le fichier V13.

## Fichiers nécessaires

- `blender_addon/animation_studio_v13.py`
- `blender_addon/animation_studio_v14_controls.py`

## Installation

1. Dans Blender, ouvre **Édition > Préférences > Extensions** (ou **Add-ons** selon la version).
2. Installe et active le script V13.
3. Installe et active ensuite le script V14.
4. Dans la vue 3D, ouvre la barre latérale avec **N**, puis l'onglet **Studio Anim**.
5. Avec V13, crée la scène, le mannequin et le rig IK.
6. Dans le panneau V14, clique **Ajouter les contrôleurs V14**.

## Ce que V14 ajoute

- Un contrôleur de main et un pôle de coude pour chaque bras.
- Une contrainte IK à chaîne de deux os sur chaque avant-bras.
- Un bouton pour sélectionner les contrôleurs du corps et des membres.

## Limites importantes

V14 est une extension expérimentale pour le rig pédagogique V13. Elle ne crée pas un rig de personnage prêt pour la production.

- Les propriétés `Rotation_pied` sont des annotations/commandes indicatives : elles ne pilotent pas encore un système complet de déroulé du pied.
- Il n'y a pas encore de bascule IK/FK, de verrouillage automatique du pied au sol, de skinning organique, de doigts articulés, de visage déformable, ni de synchronisation labiale.
- Le mannequin V13 reste composé de primitives rigides.
- Le positionnement des pôles peut demander un ajustement selon la pose et la morphologie.

## Vérification

Le code est publié dans le dépôt, mais n'a pas été exécuté dans Blender dans le cadre de cette livraison. Teste d'abord sur une copie de ton fichier .blend. En cas d'erreur, relève le message exact dans la console système de Blender.

## Ordre conseillé

V13 : scène → mannequin → rig IK → blocking de marche.
V14 : contrôleurs des bras → ajustement des pôles → animation manuelle.
