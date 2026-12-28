# Guide — obtenir une animation plus fluide

## 1. Commencer par les poses
Place les poses clés aux moments où l'intention change : anticipation, contact, compression, extension, récupération. Lis la silhouette en vue de côté et de face.

## 2. Contrôler le timing et le spacing
Le timing est la durée entre deux événements. Le spacing est la distance parcourue entre deux images. Pour ralentir, rapproche progressivement les positions près de la pose d'arrivée; pour accélérer, espace davantage les positions au milieu.

## 3. Marche : points de contrôle
- Contact : le talon arrive, le pied opposé quitte le sol.
- Appui : le poids passe au-dessus du pied porteur.
- Passage : la jambe libre passe sous le bassin.
- Montée : le corps absorbe et restitue le poids.
- Garder le pied porteur stable; si le pied glisse, corriger les clés de position ou utiliser un contrôleur IK adapté.
- Le bassin monte/descend et se déplace latéralement; les épaules compensent légèrement.

## 4. Courbes
Dans l'éditeur Graph, examine chaque canal séparément. Utilise Bézier pour les mouvements souples, mais garde des tangentes contrôlées aux contacts. Une interpolation douce partout peut rendre l'action molle.

## 5. Polish
Ajoute le mouvement secondaire après validation du corps principal : tête, épaules, mains, vêtements. Le follow-through doit renforcer l'action, pas brouiller la silhouette.

## 6. Vérification
Lis à vitesse réelle, en boucle, puis image par image. Vérifie les contacts, les arcs, les intersections, les changements de direction et la dernière image. Fais un rendu test court avant le rendu final.
