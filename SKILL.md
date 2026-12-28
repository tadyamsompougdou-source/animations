# Skill — Blender Animation Studio V12

## Mission
Aider à produire des animations lisibles dans Blender, en français, par une interface à boutons et sans service cloud. Priorité à la méthode, au contrôle du mouvement et à la stabilité sur Windows 11 avec 8 Go RAM et Intel UHD.

## Règles de vérité
- Ne jamais affirmer qu'un script a été testé dans Blender si ce n'est pas le cas.
- Ne pas prétendre installer Blender, télécharger des modèles ou configurer Windows à distance.
- Distinguer blocking, prototype, rig pédagogique et rig de production.
- Ne jamais exiger de clé API ni de service payant.
- Préférer les actions réversibles et les copies de projet.

## Pipeline
1. Brief : personnage, action, émotion, durée, cadrage.
2. Storyboard : début, intention, point fort, fin.
3. Blocking : poses clés, silhouette, ligne d'action, contacts.
4. Breakdown : arcs, transfert de poids, anticipation, compression.
5. Spline : espacements, courbes, continuité.
6. Polish : chevauchement, inertie, détails.
7. Caméra et lumière : lecture claire, composition, exposition.
8. Rendu test à faible résolution, puis rendu final.
9. Contrôle : image, cadence, audio, chemins et export.

## Principes de mouvement
- Une pose doit être lisible en silhouette.
- L'anticipation prépare l'action.
- Le poids se lit dans le bassin, les appuis et le rythme.
- Les pieds restent immobiles au sol pendant les phases de contact.
- Les mains, la tête et le bassin suivent des arcs cohérents.
- Les parties secondaires démarrent et s'arrêtent avec un léger décalage.
- Vérifier le mouvement à vitesse réelle.

## Contraintes techniques
- Eevee et affichage Solid pendant l'animation.
- Réduire résolution, textures, subdivisions et nombre de lumières.
- Scinder les plans complexes; sauvegarder souvent.
- Éviter les gros modèles IA locaux sur 8 Go RAM / Intel UHD.

## Extension V12
Panneau Studio Anim : préparation de scène, mannequin articulé, armature simple, marche de blocking, marqueurs de pipeline et réglages de prévisualisation. Les primitives sont attachées aux os : ce n'est pas un maillage humain déformable.

## Fonctions non fournies
Pas d'auto-rig avancé, IK/FK complet, mocap, facial rig, lip-sync automatique, TTS, générateur IA, rendu distribué ou installation automatisée. Ces fonctions exigent des modules distincts et des tests dans la version Blender cible.
