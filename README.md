# Blender Animation Studio — V21

Boîte à outils pédagogique Blender en français, conçue pour un flux local hors ligne après installation initiale. Aucun service cloud, abonnement ou paquet Python tiers requis.

## Installation Windows en un clic

1. Télécharge le dépôt complet en ZIP et extrais-le.
2. Ouvre le dossier extrait.
3. Double-clique sur `INSTALLER_CLIC.bat`.
4. Si Blender est absent, l'installateur tente de le récupérer depuis le catalogue officiel Windows via `winget`. Si winget est indisponible, il ouvre la page officielle Blender.
5. À la fin, ouvre Blender et active les modules V13 à V21 dans Preferences > Add-ons.

Le journal d'installation est enregistré dans `%USERPROFILE%\AnimationStudio\logs\installation.log`.

## Assistant central Animation Studio

Le module `animation_studio_assistant.py` ajoute un panneau **Assistant Animation Studio** dans `Vue 3D > Barre latérale > Studio Anim`. Il rassemble les commandes principales des modules V13 à V21 : création de scène et mannequin, fusion du corps, rig et contrôleurs, blocking, phonèmes, animation faciale, audio WAV, import BVH, retargeting et rendu. Il s'agit d'un tableau de commandes et de diagnostic, pas d'un agent IA autonome. Les modules V13 à V21 restent installés séparément ; l'assistant central les pilote sans les remplacer.

Après installation, active également **Animation Studio - Assistant central** dans `Édition > Préférences > Extensions/Add-ons` (selon la version de Blender). Si Blender était déjà ouvert pendant l'installation, redémarre-le pour charger le nouveau panneau.

## Dépendances et services

- **Blender** : installé automatiquement si absent, via le paquet `BlenderFoundation.Blender` de winget. Une connexion Internet est nécessaire uniquement pour ce premier téléchargement.
- **Python** : celui fourni avec Blender est utilisé. Pas besoin d'installer Python séparément.
- **Modules Python tiers** : aucun requis.
- **Synthèse vocale** : utilise les voix SAPI déjà présentes dans Windows ; aucune API payante ou service cloud.
- **Audio WAV et BVH** : fichiers locaux fournis par l'utilisateur ; pas de service externe.
- **Git** : facultatif, non nécessaire pour installer ou utiliser le projet.
- Après installation et téléchargement des fichiers nécessaires, le flux de travail est local. L'installateur n'installe pas de codecs, banques de sons ou modèles IA supplémentaires.

## Modules

- V13 : scène, mannequin segmenté, armature pédagogique, IK jambes et blocking.
- V14 : contrôleurs IK de mains et pôles de coudes.
- V15 : curseurs IK/FK, rotation simple du pied, os de doigts et repères faciaux.
- V16 : fusion voxel, poids initiaux, shape keys faciales et ancrage simple.
- V17 : séquenceur manuel A/O/E/SIL.
- V18 : snapping IK/FK, import BVH et préréglages de rendu.
- V19 : pivots talon/plante/pointe et ouverture de bouche depuis l'amplitude WAV.
- V20 : retargeting initial par correspondance de noms et Copy Rotation depuis une armature BVH vers AS13.
- V21 : curseurs faciaux et insertion groupée d'images-clés sur les shape keys V16.

## Ordre de travail

V13 → V14 → V15 → V16 → V17 → V18 → V19 → V20 → V21. Construire le rig V13 avant les extensions qui le complètent. Pour V20, importer d'abord le BVH avec V18, puis rendre son armature active avant de lancer le retargeting.

## Revue qualité — 7 corrections apportées

Une revue externe du code a conduit aux corrections suivantes :

1. La reconstruction du mannequin nettoie maintenant les anciens corps fusionnés et les contrôleurs V13–V15/V19 pour éviter les doublons et objets orphelins.
2. La tête créée par V13 utilise davantage de géométrie afin que les déformations faciales disposent de suffisamment de sommets ; le mannequin doit être recréé pour bénéficier de cette nouvelle résolution.
3. La fusion V16 construit désormais un maillage temporaire et conserve le dernier corps valide si une nouvelle fusion échoue.
4. Les pièces sources masquées après une fusion précédente sont dupliquées dans un nouvel objet visible ; les sources ne sont masquées qu'après validation du nouveau corps.
5. Les sept morphs faciaux utilisent des transitions progressives et V16 conserve les shape keys personnalisées qui ne lui appartiennent pas.
6. V17 supporte mieux le rechargement des extensions sans réenregistrer deux fois ses propriétés de scène ; V19 valide entièrement le WAV avant de poser les images-clés.
7. L'Assistant central vérifie le maillage réellement pondéré, indique les modules actifs et un contrôle statique automatisé vérifie la syntaxe et les liens entre boutons et opérateurs. Les opérateurs V13 et V16 reviennent aussi en mode Objet avant les opérations de maillage/rig, et la caméra existante est réassignée si la scène n'en a pas.

Les tests automatisés sont statiques : ils ne remplacent pas un essai dans Blender. Pour les lancer depuis la racine du dépôt avec Python :

```bash
python -m unittest discover -s tests -v
```

GitHub Actions lance également ces contrôles à chaque push et pull request.

## Limites connues

V20 est un retargeting initial : pas de correction automatique des poses de repos, des proportions ou du root motion. V19 anime l'ouverture de bouche selon l'amplitude, pas les phonèmes. V17 reste nécessaire pour corriger manuellement les visèmes. Les poids V16 restent automatiques et doivent être vérifiés ; la tête reste séparée. Les morphs faciaux sont une première base sur une tête sphérique, pas encore un visage détaillé avec yeux, lèvres et dents. Les doigts ne disposent pas d'un maillage de main skinné. Pas de capture de mouvement caméra ni de génération IA locale.

## Configuration modeste

Sur 8 Go de RAM et Intel UHD : Eevee, mode Solid, textures modestes et rendu Brouillon à 35 %. Pour V16, le voxel par défaut est de 0,07 m ; commencer entre 0,05 et 0,08 m et augmenter si la mémoire manque.

## Validation

Les extensions V13–V21 n'ont pas été exécutées dans une session Blender réelle pour cette livraison. Vérifier API, contraintes, drivers, déformations et résultats dans la version Blender cible avant tout usage de production.

## Documentation

- docs/INSTALLATION_HORS_LIGNE.md
- docs/V16_MAILLAGE_VISAGE_CONTACTS.md
- docs/V17_LIPSYNC_MANUEL.md
- docs/V18_OUTILS_PRODUCTION.md
- docs/V19_PIED_AUDIO.md
- docs/V20_RETARGETING_BVH.md
- docs/V21_COMMANDES_FACIALES.md
- docs/PLAN_COMPLETUDE.md

Licence MIT.
