# Installation hors ligne — Windows

1. Installer Blender une première fois.
2. Télécharger ou cloner ce dépôt et le décompresser.
3. Ouvrir PowerShell dans le dossier du dépôt.
4. Exécuter :

    Set-ExecutionPolicy -Scope Process Bypass
    .\scripts\install_windows.ps1

Le script prépare %USERPROFILE%\AnimationStudio et copie les modules V13 à V21 dans les dossiers Add-ons classiques des versions Blender détectées. Il n'installe pas Blender lui-même, ne télécharge aucun paquet et ne requiert aucune dépendance Python tierce.

Dans Blender, activer les neuf extensions V13 à V21. Si elles n'apparaissent pas, ouvrir Edit > Preferences > Add-ons, cliquer « Refresh » si disponible, puis vérifier le chemin scripts/addons de la version concernée. Les versions récentes utilisant un système d'extensions différent peuvent nécessiter une installation manuelle.

## Ordre
V13 scène/mannequin/rig → V14 contrôleurs bras → V15 commandes → V16 maillage/visage → V17 phonèmes → V18 snapping/import BVH/rendu → V19 pied/audio → V20 retargeting BVH → V21 commandes faciales.

## Hors ligne
Après installation initiale de Blender et du dépôt, les scripts n'ont pas besoin d'Internet. Les BVH, modèles, sons et textures doivent être fournis localement. V19 lit les WAV PCM 16 bits localement. Le TTS facultatif utilise les voix SAPI déjà installées dans Windows.
