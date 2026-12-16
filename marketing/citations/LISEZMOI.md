# Visuels de citations Gemula

Dix visuels carrés (1080 × 1080) sur le modèle « On ne barre pas le contrôle orienté » : fond noir, logo, réseaux, citation centrée avec la chute en orange souligné, gemula.org.

- `visuels/citation-01.jpg` à `citation-10.jpg` : pour les réseaux sociaux.
- `visuels/citation-XX-hd.jpg` : 2160 × 2160, haute définition.

## Ajouter une citation

1. Ajoutez une ligne dans `citations.json` : `avant` (le début, en blanc) et `chute` (la fin, en orange souligné).
2. Recopiez la même liste dans `modele.html` (constante `CITATIONS`), qui l'embarque pour s'ouvrir sans serveur.
3. Ouvrez `modele.html#11` dans un navigateur pour voir la 11e citation, et faites une capture à 1080 × 1080.

Les espaces insécables avant « ? ! : ; » et dans les guillemets sont ajoutés automatiquement.
