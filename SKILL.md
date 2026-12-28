# Skill — Animation Studio Blender V21

## Mission
Fournir un atelier local d'animation Blender, pilotable en français depuis un panneau central et des panneaux par module. L'Assistant central rassemble les commandes V13 à V21 ; il ne s'agit pas d'un agent IA autonome. Aucun compte cloud, abonnement ou paquet Python tiers n'est requis pour les fonctions décrites.

## Compatibilité et installation Windows
- Version Blender minimale déclarée par les modules : 3.6.
- Télécharger et extraire le dépôt complet, puis lancer `INSTALLER_CLIC.bat`.
- Le lanceur démarre `scripts/install_windows.ps1` avec une politique d'exécution limitée au processus.
- L'installateur vérifie les dix fichiers requis, détecte Blender et copie les modules dans le dossier `scripts/addons` de chaque version Blender détectée.
- Si Blender est absent, il tente winget ; si winget est indisponible, il ouvre le site officiel et demande une installation manuelle.
- Après installation, ouvrir Blender et activer V13, V14, V15, V16, V17, V18, V19, V20, V21 et « Assistant Animation Studio » dans les préférences des extensions/add-ons.
- En cas de problème, consulter `%USERPROFILE%\AnimationStudio\logs\installation.log`.

## Dépendances
- Blender : obligatoire.
- Python : version intégrée à Blender ; aucun Python séparé requis pour l'usage de l'add-on.
- Dépendances tierces : aucune pour les modules V13–V21.
- Git : facultatif.
- Internet : nécessaire pour obtenir le dépôt ou installer Blender ; les fonctions locales ne nécessitent pas de service cloud.
- WAV : V19 accepte du PCM non compressé 16 bits.
- BVH : V18 importe un fichier BVH ; V20 applique un retargeting initial à partir d'une armature source.

## Rôle des modules
1. V13 — préparation de scène, mannequin segmenté, rig pédagogique et IK des jambes, blocking de marche, marqueurs et prévisualisation.
2. V14 — contrôleurs IK des bras.
3. V15 — commandes IK/FK, contrôles de doigts et outils de pied.
4. V16 — fusion voxel du corps, pondération automatique initiale, shape keys faciales et ancrage de pied.
5. V17 — séquenceur manuel de visèmes A/O/E/SIL.
6. V18 — transfert IK/FK avec snapping, import BVH et préréglages de rendu.
7. V19 — pivots talon/plante/pointe et ouverture de bouche pilotée par l'amplitude RMS d'un WAV.
8. V20 — retargeting BVH initial par correspondance de noms et contraintes Copy Rotation.
9. V21 — curseurs faciaux et insertion d'images-clés pour les shape keys.
10. Assistant central — panneau unique, boutons d'accès aux opérateurs et diagnostic des objets, du corps pondéré, des shape keys et des modules détectés.

## Ordre conseillé de première utilisation
1. Activer tous les modules V13 à V21 et l'Assistant central.
2. Dans la vue 3D, ouvrir le panneau latéral `N`, onglet `Studio Anim`.
3. Préparer la scène, créer le mannequin, puis créer le rig.
4. Ajouter les contrôleurs V14/V15 et le déroulé des pieds V19 si nécessaire.
5. Lancer la fusion V16 ; vérifier le statut « Corps skinné » dans l'Assistant central et tester doucement les articulations.
6. Créer les expressions faciales V16, puis régler les curseurs V21.
7. Utiliser les outils d'animation, d'audio, BVH et de rendu selon le besoin.
8. Enregistrer une copie du fichier .blend avant les opérations de reconstruction du mannequin ou de retargeting.

## Corrections qualité récentes
- Reconstruction V13 : nettoyage de plusieurs objets générés par les versions précédentes et tête avec une résolution supérieure.
- Préparation de scène : réutilisation de la caméra existante et réassignation si la scène n'en a pas.
- Opérateurs de création du mannequin et du rig : retour au mode Objet avant les opérations qui l'exigent.
- Fusion V16 : duplication des pièces sources, construction temporaire, conservation du dernier corps valide en cas d'échec, taille de voxel par défaut portée à 0,07 pour limiter la mémoire.
- Visage V16 : transitions de déformation progressives et remplacement limité aux shape keys gérées par V16.
- Audio V19 : lecture et validation du WAV avant d'insérer les images-clés.
- Assistant central : vérification du modificateur Armature, du parentage et des sommets pondérés ; état de détection des modules.
- Tests statiques Python et workflow GitHub Actions ajoutés.

## Limites connues — ne pas surestimer
- L'Assistant central est un panneau de commandes, pas un agent IA autonome.
- Le mannequin V13 reste un prototype segmenté ; le corps V16 fusionné est une base pédagogique, pas un modèle de personnage prêt pour production.
- Les poids V16 sont automatiques et peuvent nécessiter des retouches manuelles. La tête reste séparée du corps fusionné.
- Les morphs faciaux sont une première base sur une tête sphérique ; ils ne créent pas encore un visage détaillé avec yeux, lèvres, dents et langue.
- Pour utiliser la tête haute résolution et les nouveaux morphs, recréer le mannequin avec la V13 mise à jour. Sauvegarder une copie du .blend avant cette opération.
- V17 utilise une séquence de visèmes manuelle ; pas de reconnaissance automatique de la parole.
- V19 pilote la bouche par amplitude RMS ; ce n'est pas une reconnaissance phonétique.
- V20 ne corrige pas automatiquement la pose de repos, les proportions, les axes, le root motion ni les offsets ; contrôle et retouches nécessaires.
- Le rig, les contrôleurs et le retargeting ne sont pas validés pour une production professionnelle.
- Pas de capture caméra ni de génération IA locale.
- Sur une machine modeste (8 Go RAM / Intel UHD), privilégier Eevee, affichage Solid, textures modestes et voxel 0,07 ou plus grand si nécessaire.

## Validation et honnêteté
- Les tests GitHub Actions contrôlent la syntaxe Python et certaines correspondances d'identifiants d'opérateurs. Ils ne lancent pas Blender.
- Aucun test runtime Blender n'est revendiqué tant qu'une vraie session Blender n'a pas été exécutée sur la version cible.
- Après installation, tester dans une copie de scène : déformation des articulations, contrôleurs IK/FK, shape keys, import BVH, audio, rendu et sauvegarde.
