#!/usr/bin/env python3
"""Génère un e-mail HTML aux couleurs de Gemula à partir d'un fichier JSON.

Usage :
    python3 marketing/emails/generer.py marketing/emails/messages/mon-message.json

Sortie : marketing/emails/sortie/mon-message.html (à ouvrir dans un navigateur,
puis Ctrl+A, Ctrl+C, et coller dans la fenêtre de rédaction de Gmail).
"""
import html
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
SITE = json.loads((ICI.parent.parent / "src/data/site.json").read_text(encoding="utf-8"))

# Palette issue de tailwind.config.mjs
NOIR, ORANGE, ORANGE_TEXTE = "#08090A", "#FF5000", "#C93D00"
TEXTE, GRIS, LIGNE, FOND = "#1F2328", "#5B616B", "#E6E8EB", "#F4F5F6"
POLICE = "Inter,'Segoe UI',Helvetica,Arial,sans-serif"
LOGO = SITE["url"] + "/images/brand/gemula-logo.png"
NBSP = "\u00a0"


def typo(t):
    """Espaces insécables à la française (avant : ; ? ! et dans les guillemets)."""
    t = re.sub(r" ([:;?!»])", NBSP + r"\1", t)
    return t.replace("« ", "«" + NBSP)


def inline(t):
    """Texte -> HTML : **gras**, [texte](url), échappement."""
    t = html.escape(typo(t), quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(
        r"\[([^\]]+)\]\((https?://[^)]+)\)",
        rf'<a href="\2" style="color:{ORANGE_TEXTE};text-decoration:underline;">\1</a>',
        t,
    )
    return t


def paragraphe(t):
    return (f'<p style="margin:0 0 16px;font:400 15px/1.65 {POLICE};color:{TEXTE};">'
            f"{inline(t)}</p>")


def liste(items, ordonnee):
    balise = "ol" if ordonnee else "ul"
    lis = "".join(
        f'<li style="margin:0 0 8px;padding-left:4px;">{inline(i)}</li>' for i in items
    )
    return (f'<{balise} style="margin:0 0 18px;padding-left:24px;font:400 15px/1.6 {POLICE};'
            f'color:{TEXTE};">{lis}</{balise}>')


def titre_section(t):
    return (f'<p style="margin:26px 0 10px;padding-top:18px;border-top:1px solid {LIGNE};'
            f'font:700 13px/1.4 {POLICE};letter-spacing:.06em;text-transform:uppercase;'
            f'color:{NOIR};">{inline(t)}</p>')


def encadre(t):
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" '
            f'style="margin:6px 0 18px;"><tr><td style="background:{FOND};'
            f'border-left:4px solid {ORANGE};padding:14px 18px;font:400 15px/1.6 {POLICE};'
            f'color:{TEXTE};">{inline(t)}</td></tr></table>')


def bouton(b):
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" style="margin:6px 0 20px;">'
            f'<tr><td style="background:{ORANGE};border-radius:8px;">'
            f'<a href="{html.escape(b["url"])}" style="display:inline-block;padding:12px 24px;'
            f'font:600 15px/1 {POLICE};color:#FFFFFF;text-decoration:none;">'
            f'{inline(b["texte"])}</a></td></tr></table>')


def bloc(b):
    if "p" in b:
        return paragraphe(b["p"])
    if "titre" in b:
        return titre_section(b["titre"])
    if "ul" in b:
        return liste(b["ul"], False)
    if "ol" in b:
        return liste(b["ol"], True)
    if "encadre" in b:
        return encadre(b["encadre"])
    if "bouton" in b:
        return bouton(b["bouton"])
    raise ValueError(f"Bloc inconnu : {b}")


def signature(s):
    s = s or {}
    nom = s.get("nom", SITE["founder"]["name"])
    fonction = s.get("fonction", "Lead Founder &amp; Data/AI Engineer")
    lien = lambda href, txt: f'<a href="{href}" style="color:{ORANGE_TEXTE};text-decoration:none;">{txt}</a>'
    return f"""
<p style="margin:24px 0 4px;font:400 15px/1.6 {POLICE};color:{TEXTE};">Cordialement,</p>
<table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:14px;">
 <tr>
  <td style="width:4px;background:{ORANGE};"></td>
  <td style="padding:2px 0 2px 16px;font:400 13px/1.7 {POLICE};color:{GRIS};">
   <span style="font:700 16px/1.4 {POLICE};color:{NOIR};">{html.escape(nom)}</span><br>
   {fonction}<br>
   <strong style="color:{NOIR};">Gemula</strong> · {html.escape(SITE["tagline"])}<br>
   {lien(SITE["phoneHref"], html.escape(SITE["phone"]))} ·
   {lien("mailto:" + SITE["email"], SITE["email"])}<br>
   {lien(SITE["url"], "gemula.org")} ·
   {lien(SITE["social"]["linkedin"], "LinkedIn")} ·
   Douala, Cameroun
  </td>
 </tr>
</table>"""


def generer(c):
    corps = "\n".join(bloc(b) for b in c["blocs"])
    titre = ""
    if c.get("titre"):
        titre = (f'<h1 style="margin:0 0 22px;font:700 24px/1.25 {POLICE};letter-spacing:-.02em;'
                 f'color:{NOIR};">{inline(c["titre"])}</h1>')
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light only">
<title>{html.escape(c["objet"])}</title>
</head>
<body style="margin:0;padding:0;background:{FOND};">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">{html.escape(c.get("apercu", ""))}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{FOND};">
 <tr><td align="center" style="padding:24px 12px;">
  <table role="presentation" width="600" cellpadding="0" cellspacing="0"
         style="width:100%;max-width:600px;background:#FFFFFF;border-radius:12px;overflow:hidden;">
   <tr><td align="center" style="background:{NOIR};padding:30px 24px 24px;border-bottom:4px solid {ORANGE};">
     <a href="{SITE["url"]}"><img src="{LOGO}" alt="Gemula" width="130" style="display:block;width:130px;height:auto;border:0;"></a>
     <p style="margin:14px 0 0;font:500 13px/1.4 {POLICE};letter-spacing:.04em;color:#B8BDC6;">{html.escape(SITE["tagline"])}</p>
   </td></tr>
   <tr><td style="padding:34px 36px 8px;">
{titre}
{corps}
{signature(c.get("signataire"))}
   </td></tr>
   <tr><td style="padding:22px 36px 28px;">
    <p style="margin:0;padding-top:16px;border-top:1px solid {LIGNE};font:400 12px/1.6 {POLICE};color:{GRIS};text-align:center;">
     Gemula · Collectif d'innovation technologique · Douala, Cameroun<br>
     <a href="{SITE["url"]}" style="color:{GRIS};">gemula.org</a> ·
     <a href="mailto:{SITE["email"]}" style="color:{GRIS};">{SITE["email"]}</a>
    </p>
   </td></tr>
  </table>
 </td></tr>
</table>
</body>
</html>
"""


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    contenu = json.loads(src.read_text(encoding="utf-8"))
    sortie = ICI / "sortie" / (src.stem + ".html")
    sortie.write_text(generer(contenu), encoding="utf-8")
    print(f"Objet : {contenu['objet']}\nFichier : {sortie}")
