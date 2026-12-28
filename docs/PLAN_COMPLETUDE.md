# Feuille de route — état après V17

| Domaine | État |
|---|---|
| Interface française avec boutons | Prototype |
| Préparation scène / caméra / lumière | Basique |
| Mannequin segmenté | Prototype V13 |
| IK jambes et bras | Prototypes V13/V14 |
| Influence IK/FK | Prototype V15, sans snapping |
| Rotation de pied | Prototype V15 |
| Fusion du corps par voxel remesh | Prototype V16 |
| Pondération du corps | Calcul initial V16, retouches manuelles requises |
| Shape keys faciales | Prototype V16 |
| Phonèmes A/O/E | Shape keys manuelles V16 |
| Blocking labial | Séquenceur V17 A/O/E/SIL, timing manuel |
| Ancrage de position du pied | Prototype V16 |
| Os de doigts | V15, non skinnés à un maillage de main dédié |
| TTS Windows hors ligne | Script SAPI facultatif, dépend des voix installées |
| Lip-sync automatique à partir de l'audio | À faire |
| Tête intégrée au maillage et déformations faciales cohérentes | À faire |
| Skinning de qualité production | À perfectionner |
| Snapping IK/FK sans saut | À faire |
| Foot roll talon/plante/pointe et phases de marche | À faire |
| Capture de mouvement | À faire |
| Génération IA locale | Non intégrée |
| Tests automatisés dans Blender | À faire |

## Avant le premier essai

Le dépôt contient les prototypes V13–V17. Les nouvelles fonctions V16/V17 doivent être testées dans Blender : fusion voxel, pondération, déformations, shape keys, ancrage et insertion de clés phonétiques. Travaille sur une copie du fichier .blend. Le contrôle syntaxique Python ne valide pas le comportement de l'API Blender.

Ne pas qualifier ce projet de studio de production complet avant les tests et les fonctions marquées « À faire ».
