# Feuille de route — état après V16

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
| Phonèmes A/O/E | Formes manuelles V16, pas de lip-sync |
| Ancrage de position du pied | Prototype V16 |
| Os de doigts | V15, non skinnés à un maillage de main dédié |
| TTS Windows hors ligne | Script SAPI facultatif, dépend des voix installées |
| Skinning de qualité production | À perfectionner |
| Tête intégrée au maillage et déformations faciales cohérentes | À faire |
| Snapping IK/FK sans saut | À faire |
| Foot roll talon/plante/pointe et phases de marche | À faire |
| Lip-sync audio automatisé | À faire |
| Capture de mouvement | À faire |
| Génération IA locale | Non intégrée |
| Tests automatisés dans Blender | À faire |

## Avant le premier essai

Le dépôt contient maintenant les prototypes V13–V16. Les nouvelles fonctions V16 doivent encore être testées dans Blender : fusion voxel, pondération, déformations, shape keys et ancrage des pieds. Il faut travailler sur une copie du fichier .blend. Le contrôle syntaxique Python ne valide pas le comportement de l'API Blender.

Ne pas qualifier ce projet de studio de production complet avant les tests et les fonctions marquées « À faire ».
