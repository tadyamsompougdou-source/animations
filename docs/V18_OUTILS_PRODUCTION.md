# V18 — outils de production

V18 ajoute trois outils au panneau Studio Anim.

## Snapping IK/FK

Les boutons transfèrent la pose évaluée du membre choisi entre IK et FK pour les bras et les jambes du rig standard V13–V15. L'insertion de clés est activée par défaut. La fonction s'appuie sur les noms des contrôleurs d'origine et sur les contraintes IK V13/V14 et propriétés V15.

Le snapping est un outil d'assistance, pas une garantie de continuité dans tous les rigs. Contrôler la pose à l'image courante et les courbes d'animation après chaque bascule. Des contraintes supplémentaires, des modifications de hiérarchie ou une orientation différente peuvent exiger des corrections manuelles.

## Import BVH

Le bouton ouvre le sélecteur de fichiers et appelle l'importeur BVH de Blender. Il importe une animation déjà capturée ou exportée. Il ne capture pas le mouvement par caméra et ne retargete pas automatiquement l'animation sur AS13. Après import, contrôler l'échelle, les axes, la pose de repos et la correspondance des os.

## Préréglages de rendu

- Brouillon : 35 %, 24 i/s, PNG, Eevee disponible.
- Final : 100 %, 24 i/s, PNG, Eevee disponible.

Définir séparément le chemin de sortie, les dimensions, la gestion des couleurs et les paramètres de qualité. Sur une machine 8 Go RAM / Intel UHD, commencer par Brouillon.

## Validation

V18 vise l'API des extensions classiques de Blender 3.6 et versions compatibles. Les changements de système d'extensions et d'importeurs des versions futures peuvent nécessiter une adaptation. Le code n'a pas été exécuté dans Blender au moment de sa publication. Sauvegarder une copie du fichier .blend et valider les opérations dans la version cible.
