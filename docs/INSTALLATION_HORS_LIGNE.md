# Installation — Windows 11 et mode hors ligne

## Dépendances

Les extensions Blender n'ont besoin d'aucun paquet Python tiers : elles utilisent Python et l'API intégrés à Blender. Blender doit être installé une première fois depuis son installateur officiel. Le dépôt ne télécharge pas Blender automatiquement.

Le TTS facultatif utilise Windows SAPI via .NET System.Speech et les voix déjà présentes sur Windows. Aucune voix n'est téléchargée par le projet.

## Installation semi-automatique

1. Télécharge ou clone le dépôt complet sur le PC.
2. Installe Blender et lance-le une première fois.
3. Ouvre PowerShell dans le dossier du dépôt.
4. Exécute :

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\install_windows.ps1
```

Le script crée `projects`, `renders`, `assets` et `exports` dans `%USERPROFILE%\AnimationStudio`, détecte les versions Blender du profil courant et copie V13, V14 et V15 dans leurs dossiers Add-ons. Il n'installe aucun paquet tiers.

Pour cibler une version précise :

```powershell
.\scripts\install_windows.ps1 -BlenderVersion "4.3"
```

## Activation et ordre de création

1. Active **Animation Studio V13**, **V14** et **V15** dans les préférences Blender.
2. Dans la Vue 3D, touche **N** puis ouvre **Studio Anim**.
3. V13 : prépare la scène, crée le mannequin et crée le rig IK.
4. V14 : ajoute les contrôleurs des bras.
5. V15 : installe les commandes avancées.

V14 et V15 complètent V13 et ne sont pas des rigs autonomes.

## Voix hors ligne facultative

Le script utilise les voix SAPI installées sur Windows. Exemple :

```powershell
.\scripts\tts_offline.ps1 -Text "Bonjour, ceci est un test de voix."
```

Pour choisir une voix installée, fournir une partie de son nom :

```powershell
.\scripts\tts_offline.ps1 -Text "Bonjour." -VoiceName "French"
```

Le résultat par défaut est `%USERPROFILE%\AnimationStudio\assets\voix.wav`. La disponibilité et la qualité des voix françaises dépendent de Windows et des packs vocaux installés. Le script ne les installe pas.

## Contrôle statique

```powershell
python scripts/check_python.py
```

Ce contrôle vérifie la syntaxe Python uniquement; il ne valide pas le comportement de l'API Blender.

## Mode hors ligne et désinstallation

Une fois Blender et le dépôt disponibles localement, les extensions fonctionnent sans Internet. Le TTS fonctionne hors ligne si une voix SAPI compatible est déjà installée.

Pour désinstaller, désactive les trois extensions puis supprime leurs fichiers `animation_studio_v13.py`, `animation_studio_v14_controls.py` et `animation_studio_v15_advanced_controls.py` du dossier Add-ons concerné.
