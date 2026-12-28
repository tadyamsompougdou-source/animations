# Installation — Windows 11 et mode hors ligne

## Dépendances

Les extensions utilisent Python et l'API intégrés à Blender; aucun paquet Python tiers n'est nécessaire. Blender doit être installé une première fois depuis son installateur officiel. Le dépôt ne télécharge pas Blender.

Le TTS facultatif utilise Windows SAPI et les voix déjà installées. Aucune voix n'est téléchargée par le projet.

## Installation semi-automatique

1. Télécharge ou clone le dépôt complet.
2. Installe Blender et lance-le une première fois.
3. Ouvre PowerShell dans le dossier du dépôt.
4. Exécute :

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\install_windows.ps1
```

Le script crée les dossiers `projects`, `renders`, `assets` et `exports` dans `%USERPROFILE%\AnimationStudio`, détecte les versions Blender du profil courant et copie V13, V14, V15, V16 et V17 dans leurs dossiers Add-ons.

## Activation et ordre

Active les cinq extensions dans les préférences Blender, puis dans la vue 3D touche **N** et ouvre **Studio Anim**.

1. V13 : créer la scène, le mannequin et le rig.
2. V14 : ajouter les contrôleurs des bras.
3. V15 : installer les commandes avancées.
4. V16 : fusionner/pondérer le corps, créer les expressions et ancrer les pieds si nécessaire.
5. V17 : saisir une séquence A/O/E/SIL pour générer les clés de blocking labial.

## Voix hors ligne facultative

```powershell
.\scripts\tts_offline.ps1 -Text "Bonjour, ceci est un test de voix."
```

Le résultat par défaut est `%USERPROFILE%\AnimationStudio\assets\voix.wav`. Les voix françaises disponibles dépendent des packs SAPI déjà installés sur Windows.

## Contrôle statique

```powershell
python scripts/check_python.py
```

Ce contrôle vérifie la syntaxe Python uniquement. Il ne valide pas les opérateurs Blender, les modificateurs ou les résultats visuels.

## Mode hors ligne et désinstallation

Après installation de Blender et téléchargement du dépôt, les extensions fonctionnent sans Internet. Pour désinstaller, désactive les extensions et supprime les fichiers V13, V14, V15, V16 et V17 du dossier Add-ons concerné.
