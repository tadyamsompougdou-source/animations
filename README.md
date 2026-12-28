# Blender Animation Studio — V13

Projet local en français pour apprendre et préparer des animations dans Blender. Fonctionne sans clé API ni service cloud une fois Blender et le dépôt disponibles localement.

## Installer
Dans Blender, ouvre **Édition → Préférences → Extensions/Add-ons → Installer depuis le disque**, sélectionne `blender_addon/animation_studio_v13.py`, active l'extension. Dans la Vue 3D, touche **N** puis **Studio Anim**.

## Fonctions disponibles
- Préparer une scène légère avec sol, caméra, lumière et moteur Eevee.
- Créer un mannequin segmenté de primitives.
- Créer une armature de démonstration.
- Ajouter des contrôleurs IK de pieds et des pôles de genou.
- Générer un blocking de marche simple.
- Ajouter des marqueurs de pipeline et des réglages de prévisualisation.
- Guides en français pour l'animation, le rig, le rendu, le dépannage et l'utilisation hors ligne.

## Quelle version installer ?
- V13 : prototype IK jambes et contrôleurs.
- V12 : version précédente avec outils de blocking.
- V11 : première base.

## Limites
V13 n'est pas un studio de production complet. Les volumes sont des primitives rigides, sans skinning organique. Le rig ne fournit pas encore IK/FK commutable, contrôleurs complets du pied, rig des doigts, facial rig, lip-sync, TTS, mocap ou génération IA. Le cycle de marche est un blocking à corriger. Le code n'a pas été exécuté dans Blender lors de la publication : teste-le dans une copie de scène et signale les erreurs avec la version exacte de Blender.

## Configuration modeste
Pour Windows 11, 8 Go RAM et Intel UHD : utilise Eevee, Solid, textures modestes, peu de subdivisions et une prévisualisation à 25–35 %. Les performances restent limitées et dépendent de la génération matérielle.

## Dossiers
- `blender_addon/` : extensions V11, V12 et V13.
- `docs/` : guides et feuille de route.
- `scripts/` : contrôles statiques et diagnostic Windows.
- `examples/` : fiche de plan d'animation.

Licence MIT.


## Extension V14 — contrôleurs des bras

Le fichier facultatif `blender_addon/animation_studio_v14_controls.py` ajoute des contrôleurs IK de mains et des pôles de coudes au rig V13. Installe et active V13 en premier, crée le rig, puis installe/active V14 et utilise le panneau **Studio Anim**. Guide : [docs/V14_CONTROLES_BRAS.md](docs/V14_CONTROLES_BRAS.md).

V14 reste expérimental : les propriétés de rotation des pieds ne constituent pas un système de foot roll, et il n'y a pas encore de bascule IK/FK ni de skinning organique. Le code n'a pas été validé dans une session Blender réelle.
