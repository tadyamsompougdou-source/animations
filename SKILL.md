# Skill — Blender Animation Studio V18

## Mission
Accompagner un flux d'animation Blender local, en français, avec des panneaux et boutons. Aucun abonnement, clé API ou service cloud n'est nécessaire.

## Installation
- Installer Blender une première fois.
- Sous Windows, exécuter scripts/install_windows.ps1.
- Le script copie V13 à V18 dans les dossiers Add-ons classiques détectés.
- Aucune dépendance Python tierce n'est nécessaire.
- TTS facultatif : scripts/tts_offline.ps1, selon les voix SAPI installées.

## Flux de travail
1. V13 : scène, mannequin et rig IK des jambes.
2. V14 : contrôleurs IK des bras.
3. V15 : commandes IK/FK, rotation simple du pied et os de doigts.
4. V16 : fusion voxel, poids initiaux, shape keys et ancrage.
5. V17 : blocking labial manuel A/O/E/SIL.
6. V18 : snapping IK/FK, import BVH et préréglages de rendu.
7. Sauvegarder une copie avant les opérations de rig et de déformation.

## Méthode
Brief → storyboard → poses clés → blocking → breakdowns → spline → polish → caméra/lumière → rendu test → export.

## Limites et transparence
- Les poids V16 sont à corriger manuellement ; la tête reste séparée.
- V17 ne reconnaît pas la parole et n'aligne pas les phonèmes sur l'audio.
- Le snapping V18 est spécifique au rig standard V13–V15. Vérifier les poses et courbes.
- L'import BVH suppose un fichier existant ; pas de capture en direct ni de retargeting automatique.
- Pas de foot roll complet, de main skinnée complète, de mocap caméra ou de génération IA locale.
- Sur 8 Go RAM / Intel UHD, privilégier Eevee, Solid, textures modestes et Brouillon.
- Ne jamais prétendre qu'un module a été testé dans Blender sans l'avoir réellement exécuté.

## Validation
Les scripts n'ont pas été exécutés dans Blender lors de cette livraison. Un contrôle syntaxique Python ne remplace pas un test de l'API Blender et une inspection du résultat dans la version cible.
