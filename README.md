# Blender Animation Studio — V12 (local)

Studio Blender léger, interface française et flux hors ligne. Extension expérimentale, guides de production et contrôles pour Windows.

## Installation rapide
1. Installe Blender depuis un installateur officiel téléchargé à l'avance; conserve-le pour le mode hors ligne.
2. Dans Blender : **Édition → Préférences → Extensions / Add-ons → Installer depuis le disque**.
3. Sélectionne `blender_addon/animation_studio_v12.py`, active l'extension.
4. Dans la Vue 3D, touche **N** → onglet **Studio Anim**.

## Outils V12
- Préparer une scène légère (sol, caméra, lumière, Eevee).
- Créer un mannequin articulé de démonstration.
- Créer une armature simple et lier les pièces par os.
- Générer un cycle de marche de blocking.
- Poser des marqueurs de pipeline sur la timeline.
- Régler une prévisualisation légère.

## Contenu
- `blender_addon/` : extensions V11 et V12.
- `scripts/` : diagnostic Windows et contrôle statique Python.
- `docs/` : installation hors ligne, animation fluide, rig, rendu.
- `examples/` : fiche de plan vierge.
- `SKILL.md` : méthode de travail.

## Limites importantes
Le rig V12 est **pédagogique et minimal** : pas d'auto-rig professionnel, contrôleurs IK/FK complets, skinning d'un maillage organique, mocap, facial rig, lip-sync ou TTS. Les pièces sont des primitives attachées aux os. Aucun script n'installe Blender ni ne télécharge de modèles. Le code n'a pas été exécuté dans Blender ici : teste-le sur une copie de fichier avant usage sérieux.

## Configuration 8 Go / Intel UHD
Privilégie Eevee, affichage Solid, prévisualisation 25–50 %, textures modestes, subdivisions faibles et scènes simples. Les performances dépendent de la génération exacte du GPU et du processeur. 8 Go est une configuration contrainte, pas une garantie de fluidité.

## Sécurité
Travaille sur des copies, sauvegarde en `.blend`, organise les médias dans le dossier du projet et vérifie les chemins avant rendu. Aucun script du dépôt ne supprime de fichiers utilisateur.

Licence : MIT (voir `LICENSE`).
