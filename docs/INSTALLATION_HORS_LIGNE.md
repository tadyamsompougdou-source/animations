# Installation hors ligne — Windows 11

## Préparer une fois
Télécharge Blender depuis le site officiel lorsque tu as une connexion, puis conserve l'installateur localement. Une fois Blender installé, le dépôt et l'extension fonctionnent sans compte, clé API ni cloud.

## Installer l'extension V12
1. Ouvre Blender.
2. Va dans Édition → Préférences → Extensions / Add-ons.
3. Clique sur Installer depuis le disque et choisis `blender_addon/animation_studio_v12.py`.
4. Active **Animation Studio V12**.
5. Dans la Vue 3D, touche **N**, puis ouvre **Studio Anim**.

## Premier essai
1. Clique sur **Préparer une scène légère**.
2. Clique sur **Créer le mannequin**.
3. Clique sur **Créer le rig simple**.
4. Clique sur **Créer un blocking de marche**.
5. Sauvegarde sous un nouveau nom.

## Vérification du code hors Blender
Avec Python installé, exécute depuis le dossier du dépôt :
`python scripts/check_python.py`
Ce contrôle vérifie uniquement la syntaxe Python; il ne vérifie pas l'API Blender ni le comportement de l'extension.

## Désinstallation
Désactive l'extension dans les préférences Blender. Le dépôt ne contient aucun installateur Blender ni paquet tiers.
