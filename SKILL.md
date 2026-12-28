# Skill — Blender Animation Studio V14

## Mission
Accompagner un flux d'animation Blender local, en français, avec des actions accessibles par boutons. Aucune clé API, aucun service cloud et aucun abonnement ne doivent être requis.

## Installation et dépendances
- À l'installation du dépôt sur Windows, lancer `scripts/install_windows.ps1` pour créer les dossiers de travail et copier les extensions V13/V14 dans les dossiers Add-ons des versions Blender détectées.
- La seule dépendance logicielle est Blender, à installer une fois au préalable.
- Aucune dépendance Python tierce n'est requise : les extensions utilisent l'API Python intégrée de Blender.
- Ne jamais lancer une installation logicielle ou un téléchargement externe sans l'indiquer clairement à l'utilisateur.
- Guide : `docs/INSTALLATION_HORS_LIGNE.md`.

## Transparence obligatoire
- Distinguer les outils de démonstration, les prototypes et les fonctions de production.
- Ne jamais prétendre qu'une extension a été testée dans Blender si elle ne l'a pas été.
- Ne pas prétendre installer des logiciels sur l'ordinateur de l'utilisateur depuis une modification GitHub.
- Prévenir des limites de 8 Go RAM et Intel UHD.
- Ne pas présenter un blocking comme une animation finale ni un rig primitif comme un auto-rig professionnel.

## Méthode d'animation
Brief → storyboard → poses clés → blocking → breakdowns → spline → polish → caméra/lumière → rendu test → export et contrôle.

## Principes
- Silhouette lisible et ligne d'action claire.
- Anticipation avant les actions rapides.
- Transfert de poids visible dans le bassin et les appuis.
- Contacts de pieds stables; corriger tout glissement.
- Arcs cohérents pour mains, tête et bassin.
- Espacements intentionnels et timing vérifié à vitesse réelle.
- Follow-through et chevauchement ajoutés après validation du mouvement principal.

## Extension V13
Préparation de scène, mannequin segmenté, armature pédagogique, contrôleurs IK de pieds et pôles de genou, blocking de marche, marqueurs et réglages de prévisualisation.

## Extension V14
Contrôleurs IK de mains et pôles de coudes. V14 complète le rig V13 et nécessite que celui-ci soit créé au préalable.

## Limites
Primitives rigides sans skinning organique, pas de commutation IK/FK complète, pas de verrouillage automatique des pieds au sol, pas de doigts articulés, visage déformable, lip-sync, TTS, mocap ou génération IA. Le code nécessite un test réel dans la version Blender cible.

## Performance
Sur une configuration modeste, privilégier Eevee, Solid, textures petites, faible résolution de prévisualisation et scènes simples. Sauvegarder souvent et travailler plan par plan.
