# Skill — Blender Animation Studio V21

## Mission
Assister un flux d'animation Blender local, en français, via des panneaux et boutons. Aucun service cloud, abonnement ou paquet tiers requis.

## Installation Windows
Télécharger et extraire le dépôt, puis double-cliquer sur `INSTALLER_CLIC.bat`. Le lanceur exécute l'installateur PowerShell avec une politique limitée au processus. Si Blender est absent, le script tente une installation via winget depuis le catalogue Windows. Si winget est indisponible, il ouvre le site officiel Blender et indique la marche à suivre.

## Dépendances
- Blender : requis ; installation automatique si winget est disponible.
- Python : fourni avec Blender, aucune installation séparée.
- Dépendances Python tierces : aucune.
- TTS : voix SAPI locales de Windows, facultatif.
- Git : facultatif.
- Internet : requis seulement pour télécharger Blender ou le ZIP initial ; utilisation ensuite locale.

## Flux
1. V13 : scène, mannequin, rig IK jambes.
2. V14 : contrôleurs IK des bras.
3. V15 : commandes IK/FK, pied et doigts.
4. V16 : maillage fusionné, poids initiaux et shape keys.
5. V17 : blocking labial manuel.
6. V18 : snapping IK/FK, import BVH, préréglages de rendu.
7. V19 : pivots de pied et ouverture de bouche par enveloppe WAV.
8. V20 : retargeting initial d'une armature BVH sélectionnée vers AS13.
9. V21 : curseurs de shape keys faciales et insertion d'images-clés groupées.

## Limites
- V20 ne calcule pas les offsets de pose de repos, les proportions ni le root motion ; correction manuelle nécessaire.
- V19 extrait une amplitude RMS de WAV PCM 16 bits ; pas de reconnaissance de phonèmes.
- V17 reste le flux manuel de visèmes.
- Les poids V16 sont à corriger ; tête séparée.
- Pas de main skinnée complète, capture caméra ou génération IA locale.
- Sur 8 Go RAM / Intel UHD, Eevee, Solid et textures modestes.
- Ne jamais annoncer de test Blender réel sans l'avoir exécuté.

## Validation
Le code n'a pas été exécuté dans Blender ici. Contrôler contraintes, drivers, axes, déformations et version cible avant usage.
