# Blender Animation Studio — V17

Projet local en français pour préparer et apprendre l'animation dans Blender, sans clé API ni service cloud. Le dépôt fournit des prototypes d'outils à installer et à valider localement.

## Installation (Windows 11)

La dépendance principale est Blender, à installer une première fois. Aucune bibliothèque Python tierce n'est requise pour les extensions. Télécharge le dépôt, lance Blender une fois, puis ouvre PowerShell dans le dossier du dépôt :

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\install_windows.ps1
```

Le script crée les dossiers de travail et copie les extensions V13 à V17 dans les dossiers Add-ons des versions Blender détectées. Active ensuite les cinq extensions dans les préférences Blender. Guide : [docs/INSTALLATION_HORS_LIGNE.md](docs/INSTALLATION_HORS_LIGNE.md).

## Fonctions des versions

- V13 : préparation de scène, mannequin segmenté, armature de démonstration, IK jambes, blocking de marche et prévisualisation.
- V14 : contrôleurs IK de mains et pôles de coudes.
- V15 : curseurs d'influence IK/FK, rotation simple des pieds, os de doigts et repères faciaux.
- V16 : fusion voxel du corps, pondération initiale par proximité des os, expressions faciales manuelles et ancrage simple des pieds.
- V17 : séquenceur de phonèmes A/O/E/SIL hors ligne, qui pose des clés sur les shape keys V16.
- TTS hors ligne facultatif sous Windows : `scripts/tts_offline.ps1`, basé sur les voix SAPI déjà installées.

## Ordre de création du rig

1. V13 : préparer la scène, créer le mannequin, puis créer le rig IK.
2. V14 : ajouter les contrôleurs des bras.
3. V15 : installer les commandes avancées.
4. V16 : générer le corps fusionné, créer les expressions et utiliser l'ancrage des pieds.
5. V17 : saisir une séquence phonétique et générer le blocking labial, puis retoucher à l'écoute.

## Limites importantes

V16 fournit un premier maillage fusionné et pondéré automatiquement, mais les poids doivent être inspectés et corrigés manuellement. La tête reste séparée et attachée rigidement pour conserver ses shape keys. V17 est un séquenceur manuel : il ne transcrit pas l'audio, ne reconnaît pas la parole et n'aligne pas automatiquement les phonèmes sur une piste sonore. Il propose seulement A/O/E/SIL. L'ancrage du pied maintient la position du contrôleur, sans système complet de marche ni pivots talon-plante-pointe. La commutation IK/FK V15 ne fait pas de snapping automatique.

Les extensions n'ont pas été exécutées dans une session Blender réelle pour cette livraison. Teste sur une copie du projet et vérifie le remesh, les poids, les contraintes et les shape keys. Le contrôle syntaxique Python ne valide pas l'API Blender.

## Configuration modeste

Sur Windows 11 avec 8 Go de RAM et Intel UHD, commencer avec des réglages simples. Pour V16, utiliser une taille voxel de 0,05 à 0,08 m au premier essai, puis affiner si les performances le permettent. Privilégier Eevee, le mode Solid et des textures modestes.

## Guides

- [Installation hors ligne](docs/INSTALLATION_HORS_LIGNE.md)
- [V16 — maillage, visage et contacts](docs/V16_MAILLAGE_VISAGE_CONTACTS.md)
- [V17 — lip-sync manuel](docs/V17_LIPSYNC_MANUEL.md)
- [Plan de complétude](docs/PLAN_COMPLETUDE.md)

## Dossiers

- `blender_addon/` : extensions V11 à V17.
- `docs/` : guides et feuille de route.
- `scripts/` : installation Windows, diagnostic et TTS hors ligne.
- `examples/` : fiche de plan d'animation.

Licence MIT.
