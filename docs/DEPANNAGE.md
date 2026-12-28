# Dépannage

## L'onglet Studio Anim n'apparaît pas
- Vérifie que **Animation Studio V12** est activé dans les préférences.
- Change de zone vers la Vue 3D, puis appuie sur N.
- Consulte la console système de Blender si une erreur Python apparaît.
- Vérifie que tu as installé le fichier V12, pas le fichier V11.

## Le rig ne se crée pas
- Crée d'abord le mannequin V12.
- Vérifie que les objets AS_Bassin, AS_Torse, AS_Tete, AS_Bras_G, AS_Bras_D, AS_Jambe_G et AS_Jambe_D existent.
- Essaie dans une nouvelle scène vide.
- Ne supprime pas manuellement les objets pendant la création du rig.

## La marche semble raide ou les pieds glissent
Le cycle est un blocking d'exemple. Il ne calcule pas automatiquement les contacts au sol. Ajuste les rotations et les positions dans Pose Mode, ajoute des contrôleurs de pied IK dans un rig de production, puis vérifie les appuis image par image.

## Blender est lent
- Passe en Solid.
- Réduis la résolution de prévisualisation.
- Ferme les applications en arrière-plan.
- Réduis les textures, subdivisions et effets.
- Travaille plan par plan et sauvegarde fréquemment.

## Une erreur persiste
Note la version exacte de Blender, copie le message complet de la console et reproduis le problème dans un fichier de test vide. Ne partage pas de fichiers personnels ou de chemins contenant des informations privées.
