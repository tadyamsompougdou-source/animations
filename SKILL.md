# Skill — Blender Animation Studio V15

## Mission
Accompagner un flux d'animation Blender local, en français, avec des actions accessibles par boutons. Aucun abonnement, aucune clé API et aucun service cloud ne doivent être nécessaires.

## Installation et dépendances
- Sur Windows, exécuter `scripts/install_windows.ps1` pour créer les dossiers de travail et copier V13, V14 et V15 dans les dossiers Add-ons des versions Blender détectées.
- Blender doit être installé une première fois et lancé au moins une fois.
- Aucune bibliothèque Python tierce n'est requise pour les extensions.
- Le TTS facultatif utilise Windows SAPI et les voix déjà installées : `scripts/tts_offline.ps1`. Il ne télécharge pas de voix.
- Ne jamais prétendre installer des logiciels sur l'ordinateur depuis une modification GitHub.
- Guide : `docs/INSTALLATION_HORS_LIGNE.md`.

## Ordre de mise en route
1. V13 : scène, mannequin, rig IK des jambes.
2. V14 : contrôleurs IK des bras.
3. V15 : commandes IK/FK, rotation simple des pieds, os de doigts et repères faciaux.
4. Tester sur une copie du projet avant toute production.

## Méthode d'animation
Brief → storyboard → poses clés → blocking → breakdowns → spline → polish → caméra/lumière → rendu test → export et contrôle.

## Principes
- Silhouette lisible et ligne d'action claire.
- Anticipation avant les actions rapides.
- Transfert de poids visible dans le bassin et les appuis.
- Contacts de pieds stables; corriger tout glissement.
- Arcs cohérents pour mains, tête et bassin.
- Espacements intentionnels et timing vérifié à vitesse réelle.
- Follow-through et chevauchement après validation du mouvement principal.

## État des extensions
- V13 : scène, mannequin segmenté, armature de démonstration, IK jambes, blocking de marche et prévisualisation.
- V14 : IK bras et pôles de coudes.
- V15 : curseurs d'influence IK/FK, rotation simple du pied, os de doigts et repères faciaux.

## Limites et transparence
- Les prototypes ne sont pas des outils de production certifiés.
- La commutation IK/FK ne réalise pas de snapping automatique.
- Le foot roll est une rotation simple, pas un mécanisme complet de contact.
- Les doigts ne sont pas encore liés à un maillage organique.
- Les repères faciaux ne déforment pas le visage.
- Pas de lip-sync, mocap ou génération IA locale intégrée.
- Ne jamais prétendre qu'une extension a été testée dans Blender si elle ne l'a pas été.
- Sur 8 Go RAM et Intel UHD, privilégier Eevee, Solid, textures petites et prévisualisations réduites.

## Validation
`python scripts/check_python.py` vérifie uniquement la syntaxe Python. Un test réel dans la version Blender cible reste obligatoire.
