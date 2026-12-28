# Feuille de route — état après V21

| Domaine | État |
|---|---|
| Interface française avec boutons | Prototype |
| Scène, mannequin et rig IK | V13 prototype |
| Contrôleurs IK bras | V14 |
| Curseurs et snapping IK/FK | V15/V18, à valider |
| Foot roll talon/plante/pointe | V19, pivots et drivers, à valider |
| Fusion voxel et poids initiaux | V16, retouches manuelles |
| Shape keys faciales | V16, basiques ; curseurs et clés groupées V21 |
| Lip-sync manuel A/O/E/SIL | V17 |
| Ouverture de bouche depuis WAV | V19, amplitude seulement |
| Reconnaissance phonétique automatique | Non intégrée |
| Import BVH | V18 |
| Retargeting BVH par noms | V20, rotations locales sans correction de repos |
| Root motion et adaptation des proportions | À faire |
| Capture de mouvement caméra | Non intégrée |
| Main skinnée complète | À faire |
| TTS Windows hors ligne | Script facultatif SAPI |
| Préréglages de rendu | V18, basiques |
| Génération IA locale | Non intégrée |
| Tests Blender réels | À faire |

## État réel
Le dépôt fournit des prototypes V13–V20, un installateur et des guides. Le retargeting V20 est un transfert initial par noms et Copy Rotation, pas un retargeter universel. L'audio V19 anime l'ouverture selon l'amplitude, pas les phonèmes. Le maillage, les poids, les mains, le visage et la compatibilité doivent être validés et complétés.

Ne pas annoncer le projet comme production-ready avant tests réels dans Blender. Sauvegarder le fichier .blend avant les opérations. Sur 8 Go RAM / Intel UHD, commencer avec Eevee et Brouillon.
