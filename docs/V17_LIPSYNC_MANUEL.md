# V17 — séquenceur de phonèmes hors ligne

V17 crée des clés d'animation pour les shape keys de bouche V16. L'outil fonctionne sans réseau et sans service externe.

## Pré-requis

1. Créer le mannequin et le rig V13.
2. Installer V15 et V16.
3. Dans V16, cliquer sur **Créer les expressions faciales** pour générer les shape keys A/O/E.

## Utilisation

Dans le panneau **Studio Anim > Animation Studio V17** :
- Séquence : jetons séparés par des espaces, par exemple `A O E A SIL O`.
- Image de départ : première image à animer.
- Images / phonème : durée fixe de chaque jeton.
- Cliquer sur **Créer les clés de phonèmes**.

Jetons acceptés : `A`, `O`, `E`, `SIL` (silence). Le séquenceur keyframe les trois shape keys V16 et la forme Bouche_Ouverte. Ajuste ensuite les images et les valeurs à la main pour coller à la piste audio.

## Ce que V17 ne fait pas

- Il ne transcrit pas l'audio et ne reconnaît pas la parole.
- Il ne calcule pas automatiquement les phonèmes depuis un fichier WAV.
- Il ne synchronise pas les mouvements sur les syllabes réelles.
- Il ne fournit que trois formes de bouche simplifiées et un silence.

Il s'agit d'un assistant de blocking labial manuel, pas d'un système automatique de lip-sync. La qualité dépend des retouches d'animation et des shape keys disponibles.
