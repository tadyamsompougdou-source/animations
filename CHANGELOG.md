# Journal des versions

## Correctifs qualité — décembre 2026
- V13 : reconstruction plus propre, tête haute résolution, caméra de scène réutilisée et opérateurs de mannequin/rig sécurisés en mode Objet.
- V16 : fusion plus sûre, maillage temporaire, conservation du corps précédent si la fusion échoue, taille voxel par défaut 0,07 et morphs faciaux à transitions progressives.
- V17/V19 : enregistrement des propriétés plus tolérant au rechargement et validation WAV avant insertion des clés.
- Assistant central : état réel du skinning et détection des modules.
- Tests statiques et workflow GitHub Actions : réussite sur le commit de revue statique du 28 décembre 2026 ; les commits de code ultérieurs déclenchent une nouvelle exécution.
- Ces vérifications ne remplacent pas un test d'exécution dans Blender.

## V21.0 — commandes faciales manuelles
- Curseurs des shape keys V16 existantes.
- Insertion groupée des images-clés à la frame courante et remise à zéro.
- Correction du script d'installation Windows : liste des modules V13 à V21 valide.
- README, Skill, installateur et guide actualisés.

## V20.0 — retargeting BVH initial (prototype non validé)
- Correspondance par noms normalisés et alias usuels.
- Contraintes Copy Rotation locales de l'armature BVH vers AS13.
- Bouton de suppression des contraintes V20.

## V19.0 — pivots talon/plante/pointe et enveloppe d'ouverture de bouche WAV.
## V18.0 — snapping IK/FK, import BVH et préréglages de rendu.
## V17.0 — séquenceur manuel A/O/E/SIL.
## V16.0 — fusion voxel, poids initiaux, shape keys et ancrage de pied.
## V15.0 — commandes IK/FK, rotation simple du pied, doigts et repères faciaux.
## V14.0 — contrôleurs IK des bras.
## V13.0 — rig pédagogique, IK jambes et blocking.

## Validation
Aucune extension n'a été exécutée dans Blender dans le cadre de ces commits. Retargeting, contraintes, drivers, maillage et compatibilité doivent être vérifiés dans la version Blender cible.
