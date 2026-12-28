# Blender Animation Studio — V11.2

Kit local et hors ligne pour démarrer un flux d'animation dans Blender. Interface en français, extension avec boutons, scripts de diagnostic Windows et documentation pour une configuration modeste.

## Contenu
- `SKILL.md` : méthode d'animation et consignes de travail.
- `blender_addon/animation_studio_v11.py` : panneau Blender avec trois actions.
- `scripts/check_tools.ps1` : diagnostic des outils présents.
- `scripts/install_windows.ps1` : crée les dossiers de travail et lance le diagnostic.
- `docs/INSTALLATION_HORS_LIGNE.md` : installation et premier essai.
- `docs/CONFIGURATION_8GO_INTEL_UHD.md` : réglages prudents.
- `LICENSE` : licence MIT.

## Installation
1. Télécharge et installe Blender une fois, puis conserve l'installateur pour une réinstallation hors ligne.
2. Dans Blender, ouvre **Édition > Préférences > Extensions/Add-ons > Installer depuis le disque**.
3. Choisis `blender_addon/animation_studio_v11.py` et active **Animation Studio V11**.
4. Dans la Vue 3D, appuie sur **N** puis ouvre l'onglet **Studio Anim**.

## Boutons disponibles
1. **Préparer la scène** : sol, caméra et éclairage de départ.
2. **Créer le personnage proxy** : mannequin de formes primitives.
3. **Animer une marche (blocage)** : clés simples sur le bassin et les jambes.

## Limites à connaître
C'est un socle léger, pas encore un studio complet de production. Le personnage est un proxy de démonstration, pas un rig humain complet. Il n'y a pas encore d'auto-rig, capture de mouvement, lip-sync automatique, synthèse vocale ou modèle IA local. Les scripts ne téléchargent et n'installent aucun logiciel. Le code n'a pas été exécuté dans Blender dans le cadre de cette mise en ligne : teste-le sur une copie de projet avant usage sérieux.

## Matériel
Pour 8 Go de RAM et Intel UHD, privilégie Eevee, le mode Solid, les textures modestes et une prévisualisation à 25–50 %. Les performances dépendent de la génération exacte du matériel.

## Licence
MIT.
