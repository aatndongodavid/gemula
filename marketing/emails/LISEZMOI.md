# E-mails Gemula

Modèle d'e-mail aux couleurs de Gemula : bandeau noir avec logo et slogan, filet orange, corps blanc lisible, sections à titre en capitales, encadré, boutons, signature et pied de page. Les couleurs et coordonnées viennent de `tailwind.config.mjs` et `src/data/site.json` : si elles changent, tous les futurs e-mails suivent.

## Écrire un nouvel e-mail

1. Copiez `messages/reintegration-bagneki.json` sous un nouveau nom.
2. Modifiez `objet`, `apercu` (texte d'aperçu dans la boîte de réception), `titre` et la liste `blocs`.
3. Générez : `python3 marketing/emails/generer.py marketing/emails/messages/mon-message.json`
4. Ouvrez `sortie/mon-message.html` dans un navigateur, faites Ctrl+A puis Ctrl+C.
5. Dans Gmail, rédigez un nouveau message, collez dans le corps, puis saisissez l'objet et le destinataire.

## Types de blocs

| Bloc | Exemple |
|---|---|
| Paragraphe | `{"p": "Texte avec **gras** et [lien](https://gemula.org)"}` |
| Titre de section | `{"titre": "📌 Ce qui a avancé"}` |
| Liste à puces | `{"ul": ["un", "deux"]}` |
| Liste numérotée | `{"ol": ["étape 1", "étape 2"]}` |
| Encadré orange | `{"encadre": "Message important"}` |
| Bouton | `{"bouton": {"texte": "Choisir un créneau", "url": "https://..."}}` |

Les espaces insécables avant `: ; ? !` sont ajoutés automatiquement. La signature par défaut est celle du fondateur ; pour un autre signataire, renseignez `signataire` (`nom`, `fonction`).

## À savoir

- Le logo est chargé depuis `https://gemula.org/images/brand/gemula-logo.png` : le site doit être en ligne pour qu'il s'affiche chez le destinataire.
- La mise en page utilise des tableaux et du style en ligne, seule technique fiable dans Gmail et Outlook. Les polices web ne sont pas chargées : les clients de messagerie utilisent Segoe UI ou Arial.
