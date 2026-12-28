# Skill — Blender Animation Studio V20

## Mission
Assister un flux d'animation Blender local, en français, via des panneaux et boutons. Aucun service cloud, abonnement ou paquet tiers requis.

## Installation
Sous Windows, exécuter scripts/install_windows.ps1 après installation initiale de Blender. Le script copie les modules V13 à V20 dans les dossiers Add-ons classiques détectés.

## Flux
1. V13 : scène, mannequin, rig IK jambes.
2. V14 : contrôleurs IK des bras.
3. V15 : commandes IK/FK, pied et doigts.
4. V16 : maillage fusionné, poids initiaux et shape keys.
5. V17 : blocking labial manuel.
6. V18 : snapping IK/FK, import BVH, préréglages de rendu.
7. V19 : pivots de pied et ouverture de bouche par enveloppe WAV.
8. V20 : retargeting initial d'une armature BVH sélectionnée vers AS13.

## Retargeting V20
Importer le BVH avec V18. Sélectionner l'armature importée et la rendre active, puis lancer le bouton V20. La correspondance s'effectue par noms normalisés et alias courants. Retirer les contraintes V20 avec le bouton dédié si nécessaire.

## Limites
- V20 ne calcule pas les offsets de pose de repos, les proportions ni le root motion ; correction manuelle nécessaire.
- V19 extrait une amplitude RMS de WAV PCM 16 bits ; pas de reconnaissance de phonèmes.
- V17 reste le flux manuel de visèmes.
- Les poids V16 sont à corriger ; tête séparée.
- Pas de main skinnée complète, capture caméra ou génération IA locale.
- Sur 8 Go RAM / Intel UHD, Eevee, Solid et textures modestes.
- Ne jamais annoncer de test Blender réel sans l'avoir exécuté.

## Validation
Le code V13–V20 n'a pas été exécuté dans Blender dans cette livraison. Contrôler contraintes, drivers, axes, déformations et version cible avant usage.
