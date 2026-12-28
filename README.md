# Blender Animation Studio — V21

Boîte à outils pédagogique Blender en français, conçue pour un flux local hors ligne après installation initiale. Aucun service cloud, abonnement ou paquet Python tiers requis. Ce dépôt n'est pas un logiciel de production certifié.

## Installation Windows

Installer Blender, décompresser le dépôt puis ouvrir PowerShell dans son dossier :

    Set-ExecutionPolicy -Scope Process Bypass
    .\scripts\install_windows.ps1

Le script copie V13 à V20 dans les dossiers Add-ons classiques des versions Blender détectées. Active les neuf extensions dans Blender. Voir docs/INSTALLATION_HORS_LIGNE.md.

## Modules

- V13 : scène, mannequin segmenté, armature pédagogique, IK jambes et blocking.
- V14 : contrôleurs IK de mains et pôles de coudes.
- V15 : curseurs IK/FK, rotation simple du pied, os de doigts et repères faciaux.
- V16 : fusion voxel, poids initiaux, shape keys faciales et ancrage simple.
- V17 : séquenceur manuel A/O/E/SIL.
- V18 : snapping IK/FK, import BVH et préréglages de rendu.
- V19 : pivots talon/plante/pointe et ouverture de bouche depuis l'amplitude WAV.
- V20 : retargeting initial par correspondance de noms et Copy Rotation depuis une armature BVH vers AS13.\n- V21 : curseurs faciaux et insertion groupée d'images-clés sur les shape keys V16.

## Ordre de travail

V13 → V14 → V15 → V16 → V17 → V18 → V19 → V20 → V21. Construire le rig V13 avant les extensions qui le complètent. Pour V20, importer d'abord le BVH avec V18, puis rendre son armature active avant de lancer le retargeting.

## Limites connues

V20 est un retargeting initial : pas de correction automatique des poses de repos, des proportions ou du root motion. V19 anime l'ouverture de bouche selon l'amplitude, pas les phonèmes. V17 reste nécessaire pour corriger manuellement les visèmes. Les poids V16 sont à retoucher et la tête reste séparée. Les doigts ne disposent pas d'un maillage de main skinné. Pas de capture de mouvement caméra ni de génération IA locale.

## Configuration modeste

Sur 8 Go de RAM et Intel UHD : Eevee, mode Solid, textures modestes et rendu Brouillon à 35 %. Pour V16, commencer avec un voxel de 0,05 à 0,08 m.

## Validation

Les extensions V13–V20 n'ont pas été exécutées dans une session Blender réelle pour cette livraison. Vérifier API, contraintes, drivers, déformations et résultats dans la version Blender cible avant tout usage de production.

## Documentation

- docs/INSTALLATION_HORS_LIGNE.md
- docs/V16_MAILLAGE_VISAGE_CONTACTS.md
- docs/V17_LIPSYNC_MANUEL.md
- docs/V18_OUTILS_PRODUCTION.md
- docs/V19_PIED_AUDIO.md
- docs/V20_RETARGETING_BVH.md\n- docs/V21_COMMANDES_FACIALES.md
- docs/PLAN_COMPLETUDE.md

Licence MIT.
