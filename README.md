# Blender Animation Studio — V19

Projet local en français pour apprendre et préparer l'animation dans Blender, sans clé API ni service cloud. Il s'agit d'une boîte à outils pédagogique évolutive, pas d'un logiciel de production certifié.

## Installation Windows

Installer Blender une première fois, décompresser le dépôt puis ouvrir PowerShell dans son dossier :

    Set-ExecutionPolicy -Scope Process Bypass
    .\scripts\install_windows.ps1

L'installateur copie V13 à V19 dans les dossiers Add-ons classiques des versions Blender détectées. Active les sept extensions dans Blender. Guide : docs/INSTALLATION_HORS_LIGNE.md.

Aucune bibliothèque Python tierce n'est requise. Le script ne télécharge pas Blender. TTS facultatif : scripts/tts_offline.ps1, qui utilise les voix SAPI déjà installées dans Windows.

## Fonctions

- V13 : scène, mannequin segmenté, armature pédagogique, IK jambes et blocking.
- V14 : contrôleurs IK de mains et pôles de coudes.
- V15 : curseurs IK/FK, rotation simple du pied, os de doigts et repères faciaux.
- V16 : fusion voxel, poids initiaux, shape keys faciales et ancrage simple du pied.
- V17 : séquenceur manuel A/O/E/SIL pour le lip-sync.
- V18 : snapping IK/FK, import BVH existant et préréglages de rendu.
- V19 : pivots talon/plante/pointe avec propriétés animables ; animation d'ouverture de bouche depuis l'amplitude d'un WAV PCM 16 bits.

## Ordre de travail

1. V13 : préparer la scène, créer le mannequin et le rig IK.
2. V14 : ajouter les contrôleurs des bras.
3. V15 : installer les commandes avancées.
4. V16 : générer le corps fusionné et les expressions.
5. V17 : saisir les phonèmes manuellement.
6. V18 : utiliser le snapping, importer au besoin un BVH et choisir le préréglage de rendu.
7. V19 : installer le foot roll après création du rig ; générer éventuellement une enveloppe de bouche depuis un WAV puis corriger les visèmes à la main.

## Limites connues

Les poids V16 nécessitent une retouche manuelle et la tête reste séparée. V17 ne reconnaît pas la parole et n'aligne pas automatiquement les phonèmes. V19 ne fait qu'une ouverture de bouche basée sur l'amplitude : il ne reconnaît pas les phonèmes. Le snapping V18 dépend du rig V13–V15 et doit être vérifié. L'import BVH ne fait pas de retargeting automatique. Les doigts ne disposent pas d'un maillage de main skinné. Il n'y a pas de capture caméra ni de génération IA locale intégrée.

## Configuration modeste

Pour 8 Go de RAM et Intel UHD : mode Solid, Eevee, textures modestes et préréglage Brouillon à 35 %. Pour V16, commencer avec une taille voxel de 0,05 à 0,08 m.

## Validation honnête

Les extensions V13–V19 n'ont pas été exécutées dans une session Blender réelle pour cette livraison. Elles doivent être testées dans la version installée. Le contrôle de syntaxe Python ne valide pas le comportement de l'API Blender.

## Guides

- docs/INSTALLATION_HORS_LIGNE.md
- docs/V16_MAILLAGE_VISAGE_CONTACTS.md
- docs/V17_LIPSYNC_MANUEL.md
- docs/V18_OUTILS_PRODUCTION.md
- docs/V19_PIED_AUDIO.md
- docs/PLAN_COMPLETUDE.md

Licence MIT.
