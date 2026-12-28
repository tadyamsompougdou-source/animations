# Installation — Windows 11 et mode hors ligne

## Dépendances

Le projet ne nécessite **aucun paquet Python tiers**, aucune clé API et aucun service cloud. Les extensions utilisent Python et l'API intégrés à Blender.

La seule dépendance logicielle externe est **Blender**. Il doit être installé une première fois depuis son installateur officiel. Le dépôt ne télécharge pas Blender automatiquement : son installation est volumineuse, dépend de la version choisie et nécessite une validation explicite de l'utilisateur.

## Installation semi-automatique des extensions

1. Télécharge ou clone le dépôt complet sur le PC.
2. Vérifie que Blender a été installé et lancé au moins une fois.
3. Ouvre PowerShell dans le dossier du dépôt.
4. Exécute :

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\install_windows.ps1
```

Le script :
- crée les dossiers `projects`, `renders`, `assets` et `exports` dans `%USERPROFILE%\AnimationStudio` ;
- détecte les versions Blender installées dans le profil Windows courant ;
- copie les extensions V13 et V14 dans le dossier Add-ons de chaque version détectée ;
- n'installe aucun paquet externe et ne modifie pas l'installation de Blender.

Pour cibler une version précise, par exemple 4.3 :

```powershell
.\scripts\install_windows.ps1 -BlenderVersion "4.3"
```

Si Blender n'est pas détecté, installe-le et lance-le une fois, puis relance le script. Si le script est bloqué par la politique PowerShell, la commande `Set-ExecutionPolicy -Scope Process Bypass` ne s'applique qu'à la session PowerShell en cours.

## Activation dans Blender

Après la copie des fichiers :
1. Ouvre Blender.
2. Va dans Préférences > Add-ons/Extensions.
3. Active **Animation Studio V13** et **Animation Studio V14**.
4. Dans la Vue 3D, touche **N**, puis ouvre l'onglet **Studio Anim**.
5. Crée la scène, le mannequin et le rig avec V13, puis utilise les contrôleurs V14.

V14 complète V13 et ne fonctionne pas comme un rig autonome.

## Contrôle statique

Depuis le dossier du dépôt :

```powershell
python scripts/check_python.py
```

Ce contrôle vérifie la syntaxe Python uniquement. Il ne valide pas le comportement des scripts dans Blender.

## Mode hors ligne

Une fois Blender installé et le dépôt présent localement, la copie et l'utilisation des extensions ne nécessitent pas Internet. Garde une copie locale du dépôt et de l'installateur Blender pour une réinstallation hors ligne.

## Désinstallation

Désactive les extensions dans Blender, puis supprime les fichiers `animation_studio_v13.py` et `animation_studio_v14_controls.py` du dossier `scripts\addons` de la version concernée.
