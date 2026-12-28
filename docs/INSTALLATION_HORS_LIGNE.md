# Installation hors ligne — Windows

1. Installer Blender une première fois.
2. Télécharger ou cloner ce dépôt et le décompresser.
3. Ouvrir PowerShell dans le dossier du dépôt.
4. Exécuter :

    Set-ExecutionPolicy -Scope Process Bypass
    .\scripts\install_windows.ps1

Le script prépare %USERPROFILE%\AnimationStudio et copie les modules V13 à V19 dans les dossiers Add-ons classiques des versions Blender détectées. Il n'installe pas Blender lui-même, ne télécharge aucun paquet et ne requiert aucune dépendance Python tierce.

Dans Blender, activer les sept extensions V13 à V19. Certaines versions récentes de Blender utilisent un système d'extensions différent ; dans ce cas, le chemin classique scripts/addons peut nécessiter une installation manuelle.

## Ordre
V13 scène/mannequin/rig → V14 contrôleurs bras → V15 commandes → V16 maillage/visage → V17 phonèmes → V18 snapping/import BVH/rendu → V19 déroulé du pied et enveloppe audio.

## Hors ligne
Après l'installation initiale de Blender et du dépôt, les scripts du projet n'ont pas besoin d'Internet. Les BVH, modèles, sons et textures sont à fournir localement. V19 lit localement les WAV PCM 16 bits. Le TTS facultatif utilise les voix SAPI déjà installées dans Windows.
