# Blender Animation Studio — V15

Projet local en français pour apprendre et préparer des animations dans Blender, sans clé API ni service cloud. Le dépôt fournit des prototypes d'outils à installer et à tester localement.

## Installation (Windows 11)

La seule dépendance logicielle principale est Blender, à installer une première fois. Aucune bibliothèque Python tierce n'est requise pour les extensions. Télécharge le dépôt, lance Blender une fois, puis ouvre PowerShell dans le dossier du dépôt :

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\install_windows.ps1
```

Le script crée les dossiers de travail et copie les extensions V13, V14 et V15 dans les dossiers Add-ons des versions Blender détectées. Active ensuite les trois extensions dans les préférences de Blender. Guide : [docs/INSTALLATION_HORS_LIGNE.md](docs/INSTALLATION_HORS_LIGNE.md).

## Fonctions disponibles

- V13 : préparation de scène légère, mannequin segmenté, armature de démonstration, IK jambes, blocking de marche, marqueurs et prévisualisation.
- V14 : contrôleurs IK de mains et pôles de coudes.
- V15 : curseurs d'influence IK/FK, rotation simple des pieds, os de doigts et repères faciaux non déformants.
- TTS hors ligne facultatif sous Windows via les voix SAPI installées : `scripts/tts_offline.ps1`.
- Guides français pour l'animation, le rig, le rendu, l'installation hors ligne et le dépannage.

## Ordre de création du rig

1. Dans V13 : préparer la scène, créer le mannequin, puis créer le rig IK.
2. Dans V14 : ajouter les contrôleurs des bras.
3. Dans V15 : installer les commandes avancées.
4. Régler les curseurs IK/FK dans le panneau Studio Anim.

## Limites importantes

Ce dépôt n'est pas encore un studio de production complet. Le mannequin reste constitué de primitives rigides, sans skinning organique. Le changement IK/FK n'effectue pas de snapping automatique des poses. Le contrôle de pied est une rotation simple, pas un déroulé talon-plante-pointe complet. Les os des doigts sont créés mais ne déforment pas les volumes du mannequin. Les repères faciaux ne déforment aucun maillage. Le TTS utilise uniquement les voix déjà installées sur Windows. Il n'y a pas encore de lip-sync, de capture de mouvement ni de génération IA locale intégrée.

Les scripts n'ont pas été exécutés dans une session Blender réelle pour cette livraison. Les extensions doivent être testées sur une copie de projet avant toute utilisation importante. Le contrôle Python statique ne valide pas l'API Blender.

## Configuration modeste

Sur Windows 11 avec 8 Go de RAM et Intel UHD, utiliser Eevee, le mode Solid, des textures modestes et une prévisualisation à 25–35 %. Les performances dépendent de la génération exacte du processeur et du GPU.

## Dossiers

- `blender_addon/` : extensions V11 à V15.
- `docs/` : guides et feuille de route.
- `scripts/` : installation Windows, diagnostic et TTS hors ligne.
- `examples/` : fiche de plan d'animation.

Licence MIT.
