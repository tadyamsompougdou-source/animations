# Feuille de route — état après V19

| Domaine | État |
|---|---|
| Interface française avec boutons | Prototype |
| Scène, mannequin et rig IK | V13 prototype |
| Contrôleurs IK bras | V14 |
| Curseurs IK/FK | V15 |
| Snapping IK/FK | V18, non validé dans Blender |
| Foot roll talon/plante/pointe | V19, pivots pilotés par drivers, à valider |
| Fusion voxel et poids initiaux | V16, retouches manuelles |
| Shape keys faciales | V16, basiques |
| Lip-sync manuel A/O/E/SIL | V17 |
| Ouverture de bouche depuis amplitude WAV | V19, pas de reconnaissance phonétique |
| Lip-sync automatique phonème par phonème | Non intégré |
| Import BVH | V18, import seulement |
| Retargeting BVH vers AS13 | Manuel / à faire |
| Capture de mouvement caméra | Non intégrée |
| Main skinnée complète | À faire |
| TTS Windows hors ligne | Script facultatif SAPI |
| Préréglages de rendu | V18, basiques |
| Génération IA locale | Non intégrée |
| Tests Blender réels | À faire |

## État réel
Le dépôt contient des prototypes V13–V19, un installateur Windows et des guides. Le pied V19 ajoute des pivots de déroulé ; l'audio V19 produit seulement une enveloppe d'ouverture de bouche, sans reconnaissance des phonèmes. Le maillage et les poids restent à corriger. Le retargeting, la main complète, la capture caméra et les tests réels restent à faire.

Ce projet ne doit pas être annoncé comme production-ready avant validation dans Blender. Sauvegarder le .blend avant toute opération. Sur 8 Go RAM / Intel UHD, commencer avec Eevee et le préréglage Brouillon.
