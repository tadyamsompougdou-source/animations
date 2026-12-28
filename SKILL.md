# Skill — Blender Animation Studio V17

## Mission
Accompagner un flux d'animation Blender local, en français, avec des actions accessibles par boutons. Aucun abonnement, aucune clé API et aucun service cloud ne sont nécessaires.

## Installation et dépendances
- Sur Windows, exécuter `scripts/install_windows.ps1` pour créer les dossiers de travail et copier V13 à V17 dans les dossiers Add-ons détectés.
- Blender doit être installé une première fois et lancé au moins une fois.
- Aucune bibliothèque Python tierce n'est requise pour les extensions.
- TTS facultatif : `scripts/tts_offline.ps1`, Windows SAPI et voix déjà installées.
- Guide : `docs/INSTALLATION_HORS_LIGNE.md`.

## Ordre de mise en route
1. V13 : scène, mannequin, rig IK des jambes.
2. V14 : contrôleurs IK des bras.
3. V15 : commandes IK/FK, rotation simple des pieds, os de doigts.
4. V16 : fusion voxel, pondération initiale, shape keys faciales, ancrage de pied.
5. V17 : séquenceur de phonèmes manuel A/O/E/SIL.
6. Tester chaque étape sur une copie du projet.

## Méthode d'animation
Brief → storyboard → poses clés → blocking → breakdowns → spline → polish → caméra/lumière → rendu test → export et contrôle.

## Principes
- Silhouette lisible, ligne d'action claire, anticipation et transfert de poids.
- Contacts de pieds stables, arcs cohérents, espacements intentionnels.
- Vérifier le timing à vitesse réelle.
- Ajouter follow-through et chevauchement après validation du mouvement principal.

## État des extensions
- V13 : scène, mannequin segmenté, armature pédagogique, IK jambes et blocking.
- V14 : IK bras et pôles de coudes.
- V15 : curseurs d'influence IK/FK, rotation simple du pied, os de doigts et repères faciaux.
- V16 : corps fusionné par voxel remesh, poids calculés par proximité de deux os, shape keys faciales et ancrage simple du pied.
- V17 : génération de clés d'animation à partir d'une séquence de phonèmes A/O/E/SIL fournie manuellement.

## Limites et transparence
- Les poids automatiques V16 doivent être retouchés, surtout aux épaules, coudes, hanches et genoux.
- La tête reste séparée et attachée rigidement à l'os Head.
- V17 ne reconnaît pas la parole et n'analyse pas l'audio : le timing doit être ajusté à l'écoute.
- L'ancrage du pied ne remplace pas un système complet de contact et de déroulé.
- Pas de capture de mouvement ni de génération IA locale intégrée.
- Ne jamais prétendre qu'une extension a été testée dans Blender si elle ne l'a pas été.
- Sur 8 Go RAM et Intel UHD, commencer par une résolution voxel grossière et Eevee.

## Validation
`python scripts/check_python.py` vérifie uniquement la syntaxe Python. Un test réel dans la version Blender cible reste obligatoire.
