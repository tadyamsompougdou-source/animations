# V16 — maillage, visage et contacts

V16 ajoute trois briques expérimentales au rig V13–V15.

## Pré-requis

1. Activer les extensions V13, V14, V15 et V16.
2. V13 : créer le mannequin et le rig.
3. V14 : ajouter les contrôleurs des bras.
4. V15 : installer les commandes avancées.
5. V16 : utiliser les opérateurs de ce panneau.

## Fusion et pondération du mannequin

**Fusionner et pondérer le mannequin** duplique les volumes du corps (la tête est gardée séparée), les joint par voxel remesh, lisse légèrement la surface, puis calcule des poids en fonction des deux os les plus proches. Les primitives d'origine sont masquées après création du corps fusionné.

Le résultat est un premier maillage déformable par l'armature. La pondération géométrique n'est pas équivalente à une pondération artistique : inspecte les coudes, épaules, hanches et genoux. Ajuste les groupes de sommets dans Blender. La résolution voxel influence fortement la mémoire et le temps de calcul.

## Expressions et phonèmes manuels

**Créer les expressions faciales** ajoute sur la tête V13 des shape keys : bouche ouverte, sourire, clignements et trois formes de bouche A/O/E. Les curseurs apparaissent dans le panneau V16.

Ces phonèmes sont manuels : il n'y a ni analyse audio, ni alignement automatique sur la parole. Il faut animer les curseurs à la main ou les keyframer.

## Ancrage du pied

Sélectionne un objet `AS13_Foot_CTRL.L` ou `AS13_Foot_CTRL.R`, puis clique **Ancrer / libérer le pied sélectionné**. Une ancre à la position mondiale actuelle maintient le contrôleur en place. Déplace l'objet ancre pour régler le contact. Clique de nouveau pour libérer le pied.

C'est un verrouillage de position simple, sans gestion automatique des phases de marche, du talon, de la plante ou des transferts de poids.

## Limites et sécurité

- Le maillage fusionné est généré à partir des volumes sphériques du mannequin et reste une base de démonstration.
- Les poids automatiques doivent être vérifiés et corrigés manuellement.
- La tête reste un objet séparé pour préserver ses shape keys; elle est encore attachée rigidement à l'os Head.
- Les phonèmes A/O/E sont des formes de départ, pas un système complet de visèmes.
- Aucun lip-sync automatique, solveur audio, capture de mouvement ou génération IA n'est inclus.
- Le code n'a pas été exécuté dans Blender pour cette publication. Travaille sur une copie du fichier et vérifie le résultat du remesh, les poids et les contraintes.
- Sur 8 Go RAM et Intel UHD, commence avec une taille voxel de 0,05 à 0,08 m pour réduire la charge. Le réglage par défaut est plus détaillé et peut être lent.
