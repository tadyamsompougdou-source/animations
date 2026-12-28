# Installation hors ligne — Windows 11

## Préparation
Télécharge une fois l'installateur Blender depuis le site officiel lorsque tu as une connexion, puis conserve-le sur ton PC ou une clé USB. Blender n'est pas inclus dans ce dépôt.

## Extension
1. Ouvre Blender.
2. Va dans **Édition > Préférences**.
3. Selon la version, ouvre **Extensions > Installer depuis le disque** ou **Add-ons > Install**.
4. Sélectionne `blender_addon/animation_studio_v11.py` et active **Animation Studio V11**.
5. Dans la Vue 3D, appuie sur **N**, puis ouvre **Studio Anim**.

## Premier essai
Clique dans l'ordre sur **Préparer la scène**, **Créer le personnage proxy**, puis **Animer une marche (blocage)**. Lance la lecture avec Espace et enregistre une copie du projet.

## Script facultatif
Dans PowerShell, depuis le dossier du dépôt :
```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\install_windows.ps1
```
Il crée des dossiers et vérifie les outils présents. Il n'installe aucun programme.
