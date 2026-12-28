# Installation — Windows

## Installation en un clic

1. Télécharger le dépôt complet en ZIP et extraire tous les fichiers.
2. Double-cliquer sur `INSTALLER_CLIC.bat`.
3. L'installateur vérifie que les modules du projet sont présents.
4. S'il ne trouve pas Blender, il tente l'installation officielle avec winget (`BlenderFoundation.Blender`). Une connexion Internet est nécessaire pour télécharger Blender.
5. Si winget n'existe pas ou échoue, l'installateur ouvre https://www.blender.org/download/ ; installer Blender puis relancer `INSTALLER_CLIC.bat`.
6. Ouvrir Blender et activer les modules V13 à V21 dans Preferences > Add-ons.

Le script copie les modules dans le dossier de configuration Blender de l'utilisateur et crée `%USERPROFILE%\AnimationStudio` avec les dossiers projects, renders, assets, exports et logs. Le journal se trouve dans `logs\installation.log`.

## Services et dépendances vérifiés

- Blender : requis ; installation via winget si absent.
- Python : embarqué dans Blender ; aucune installation autonome.
- Paquets Python tiers : aucun.
- TTS facultatif : voix SAPI déjà installées dans Windows.
- Git : non requis.
- Les fichiers WAV et BVH sont lus localement.
- Aucun compte, cloud, API payante ou service distant n'est requis pour l'animation.

## Utilisation hors ligne

Après le téléchargement initial du ZIP et de Blender, l'animation, le séquençage manuel des visèmes, le traitement WAV et le retargeting BVH s'effectuent localement. La première installation de Blender nécessite Internet. Les extensions V13–V21 n'ont pas encore été validées dans une session Blender réelle pour cette livraison.

## Ordre
V13 scène/mannequin/rig → V14 contrôleurs bras → V15 commandes → V16 maillage/visage → V17 phonèmes → V18 snapping/import BVH/rendu → V19 pied/audio → V20 retargeting BVH → V21 commandes faciales.
