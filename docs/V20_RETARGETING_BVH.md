# V20 — retargeting BVH initial

V20 relie les rotations locales d'une armature importée (source BVH) aux os correspondants du rig AS13 par des contraintes Copy Rotation. Les noms sont normalisés et quelques alias courants sont reconnus, notamment les préfixes de type mixamorig.

## Procédure

1. Importer le fichier BVH avec le bouton V18.
2. Sélectionner l'armature BVH importée et la rendre active.
3. Garder AS13_Rig dans la scène.
4. Cliquer sur « Retargeter l'armature sélectionnée vers AS13 » dans le panneau V20.
5. Lire le rapport : les os non reconnus sont listés. Ajuster la pose de repos, les axes et les contraintes selon le squelette.
6. Pour annuler, cliquer sur « Retirer le retargeting V20 ».

Le retargeting désactive les curseurs d'influence IK/FK V15 des bras et jambes lorsqu'ils existent, afin d'éviter que les contraintes IK concurrencent les rotations copiées.

## Limites

C'est un retargeting initial par correspondance de noms et rotations locales. Il ne calcule pas les offsets de pose de repos, ne corrige pas automatiquement les proportions, n'effectue pas de mise à l'échelle des déplacements racine et ne garantit pas un résultat correct pour tous les squelettes BVH. Les conventions de noms varient selon les logiciels. Les correspondances absentes et les différences d'axes doivent être corrigées manuellement. Tester sur une copie du projet.
