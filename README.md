# Blender Animation Studio — V18

Projet local en français pour préparer et apprendre l'animation dans Blender, sans clé API ni service cloud. Le dépôt fournit des extensions Python pédagogiques, pas un logiciel de production certifié.

## Installation Windows

Installer Blender une première fois, décompresser le dépôt puis ouvrir PowerShell dans son dossier :

    Set-ExecutionPolicy -Scope Process Bypass
    .\scripts\install_windows.ps1

Le script copie les extensions V13 à V18 dans les dossiers Add-ons classiques des versions Blender détectées. Activer les six extensions dans Blender. Guide : docs/INSTALLATION_HORS_LIGNE.md.

Aucune bibliothèque Python tierce n'est requise. Le script ne télécharge pas Blender. TTS facultatif : scripts/tts_offline.ps1, qui utilise les voix SAPI déjà installées dans Windows.

## Fonctions

- V13 : scène, mannequin segmenté, armature pédagogique, IK jambes et blocking.
- V14 : contrôleurs IK de mains et pôles de coudes.
- V15 : curseurs IK/FK, rotation simple du pied, os de doigts et repères faciaux.
- V16 : fusion voxel, poids initiaux, shape keys faciales et ancrage simple du pied.
- V17 : séquenceur manuel A/O/E/SIL pour le lip-sync.
- V18 : snapping IK/FK sur le rig standard, import de fichiers BVH existants et préréglages de rendu.

## Ordre de travail

1. V13 : préparer la scène, créer le mannequin et le rig IK.
2. V14 : ajouter les contrôleurs des bras.
3. V15 : installer les commandes avancées.
4. V16 : générer le corps fusionné et les expressions.
5. V17 : saisir les phonèmes manuellement.
6. V18 : utiliser le snapping, importer au besoin un BVH et choisir le préréglage de rendu.

## Limites connues

Les poids V16 nécessitent une retouche manuelle et la tête reste séparée. V17 ne reconnaît pas la parole et n'aligne pas automatiquement les phonèmes sur l'audio. Le snapping V18 dépend du rig V13–V15 et doit être vérifié après chaque bascule. L'import BVH ne fait pas de retargeting automatique et ne capture pas par caméra. Les doigts ne disposent pas d'un maillage de main skinné. Le pied n'a pas de déroulé complet talon/plante/pointe. Il n'y a pas de génération IA locale intégrée.

## Configuration modeste

Pour 8 Go de RAM et Intel UHD : mode Solid, Eevee, textures modestes et préréglage Brouillon à 35 %. Pour V16, commencer avec une taille voxel de 0,05 à 0,08 m.

## Validation honnête

Les extensions V13–V18 n'ont pas été exécutées dans une session Blender réelle pour cette livraison. Elles doivent être testées dans la version installée. Le contrôle de syntaxe Python ne valide pas le comportement de l'API Blender.

## Guides

- docs/INSTALLATION_HORS_LIGNE.md
- docs/V16_MAILLAGE_VISAGE_CONTACTS.md
- docs/V17_LIPSYNC_MANUEL.md
- docs/V18_OUTILS_PRODUCTION.md
- docs/PLAN_COMPLETUDE.md

Licence MIT.
