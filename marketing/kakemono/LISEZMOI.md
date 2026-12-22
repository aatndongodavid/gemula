# Kakémono Gemula (roll-up 85 × 200 cm)

Présentation du collectif : slogan, photo de l'équipe, expertises, QR code vers gemula.org.

- `kakemono-gemula-85x200.pdf` : à envoyer à l'imprimeur (taille réelle, sans fond perdu).
- `apercu.jpg` : aperçu pour validation.
- `kakemono.html` : source modifiable (images et polices dans `assets/`).

Les 15 cm du bas ne portent aucune information (souvent cachés par le boîtier).

Après modification, régénérer le PDF avec Playwright :
`page.pdf({ width: '850mm', height: '2000mm', printBackground: true })`.

À vérifier avant impression : la photo (1280 px) et le logo (800 px) sont en basse résolution
pour ce format ; les remplacer par les originaux si possible.
