# Kakémono Gemula v2 (85 × 200 cm)

- `kakemono-gemula-v2-85x200.pdf` : pour l'imprimeur (image aplatie, 100 dpi).
- `apercu-v2.jpg` : aperçu.
- `kakemono-gemula-v2-85x200.psd` : fichier Photoshop (calques, masques de fusion). Non versionné
  (environ 40 Mo) ; à régénérer avec les commandes ci-dessous.

Les flous sont appliqués dans les pixels des calques (pas en filtres dynamiques) mais les textes
sont des calques de texte modifiables (installer les polices Poppins et Inter).

Outils : Node (`playwright`, `qrcode`, `ag-psd`) et Python (`pillow`, `numpy`). Depuis `source/` :

    node calques.cjs /tmp/kk
    python3 effets.py /tmp/kk ..
    node psd.cjs /tmp/kk/psd ../kakemono-gemula-v2-85x200.psd
