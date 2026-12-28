# V21 — commandes faciales manuelles

Le module V21 ajoute un panneau enfant de V16 dans « Studio Anim ».

## Utilisation
1. Construire le mannequin V13.
2. Activer V16 et cliquer « Créer les expressions faciales ».
3. Activer V21.
4. Dans la vue 3D, ouvrir la barre latérale (N), onglet « Studio Anim », panneau V16 puis V21.
5. Régler les curseurs Sourire, Bouche ouverte, clignements et visèmes.
6. Placer la tête de lecture à la frame voulue et cliquer « Insérer les clés du visage ».
7. Modifier les curseurs à d'autres frames et répéter.

« Réinitialiser le visage » remet les valeurs à zéro sans supprimer les images-clés déjà enregistrées.

## Portée et limites
V21 pilote uniquement les shape keys V16 existantes sur l'objet AS13_Tete. Il ne crée pas de nouvelles déformations, ne détecte pas les émotions et ne reconnaît pas automatiquement les phonèmes. La qualité dépend entièrement de la géométrie et des shape keys V16. Les curseurs sont affichés seulement si les shape keys sont présentes.

Ce module n'a pas été exécuté dans Blender ici. Vérifier le panneau enfant et les images-clés dans la version Blender installée avant utilisation.
