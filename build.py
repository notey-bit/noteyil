#!/usr/bin/env python3
"""Builds the Notey static site. Edit the constants below, then run: python3 build.py"""
import pathlib

APP_STORE_URL = "https://apps.apple.com/app/idXXXXXXXXXX"   # ← להחליף בקישור האמיתי
EMAIL = "noteyappil@gmail.com"
INSTAGRAM = "https://www.instagram.com/notey.il/"
UPDATED_HE = "27 בדצמבר 2026"
UPDATED_EN = "December 27, 2026"

OUT = pathlib.Path(__file__).parent

def page(fname, title, search, body, lang="he", active=""):
    rtl = 'dir="rtl"' if lang == "he" else 'dir="ltr"'
    navs = [("index.html", "בית"), ("support.html", "תמיכה"),
            ("privacy.html", "מדיניות פרטיות"), ("terms.html", "תנאי שימוש")]
    if lang == "en":
        navs = [("index.html", "Home"), ("support.html", "Support"),
                ("privacy-en.html", "Privacy"), ("terms-en.html", "Terms")]
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in navs)
    foot_links = ('<a href="support.html">תמיכה</a><a href="privacy.html">פרטיות</a>'
                  '<a href="terms.html">תנאי שימוש</a><a href="privacy-en.html">Privacy (EN)</a>'
                  '<a href="terms-en.html">Terms (EN)</a>')
    html = f"""<!DOCTYPE html>
<html lang="{lang}" {rtl}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{search}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800&display=swap">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="index.html" aria-label="Notey"><img class="dk" src="img/notey-logo.png" alt="Notey"><img class="lt" src="img/notey-logo-light.png" alt=""></a>
<nav class="main" aria-label="ניווט">{nav}</nav>
</div></header>
{body}
<footer><div class="wrap">
<div><img class="flogo" src="img/notey-logo-light.png" alt="Notey">המחברת הדיגיטלית בעברית<br>
<span>{EMAIL}</span> · <a href="{INSTAGRAM}">@notey.il</a></div>
<nav aria-label="קישורים">{foot_links}</nav>
</div></footer>
</body>
</html>
"""
    (OUT / fname).write_text(html, encoding="utf-8")

# ---------------------------------------------------------------- Home
from content_home import HOME
from content_support import SUPPORT
from content_legal import PRIVACY_HE, TERMS_HE, PRIVACY_EN, TERMS_EN

ctx = dict(APP=APP_STORE_URL, EMAIL=EMAIL, IG=INSTAGRAM, UPD_HE=UPDATED_HE, UPD_EN=UPDATED_EN)
page("index.html", "Notey – המחברת הדיגיטלית בעברית",
     "Landing page for Notey, a Hebrew iPad note-taking app for students with handwriting, notebooks, planners, presentations and Hebrew handwriting-to-text. Warm yellow and cream design with an iPad illustration and links to support and policies.",
     HOME.format(**ctx), active="index.html")
page("support.html", "תמיכה – Notey",
     "Notey support page in Hebrew: frequently asked questions about pages, backups, subscriptions, handwriting conversion and recordings, plus how to contact the Notey team by email.",
     SUPPORT.format(**ctx), active="support.html")
page("privacy.html", "מדיניות פרטיות – Notey",
     "Notey privacy policy in Hebrew: what stays on the iPad, what is sent for handwriting conversion, purchases, permissions and how to contact the team.",
     PRIVACY_HE.format(**ctx), active="privacy.html")
page("terms.html", "תנאי שימוש – Notey",
     "Notey terms of use in Hebrew: license, user content, auto-renewing subscriptions through Apple, marketplace purchases, AI features and liability.",
     TERMS_HE.format(**ctx), active="terms.html")
page("privacy-en.html", "Privacy Policy – Notey",
     "Notey privacy policy in English: on-device storage, handwriting conversion processing, purchases, permissions and contact details.",
     PRIVACY_EN.format(**ctx), lang="en", active="privacy-en.html")
page("terms-en.html", "Terms of Use – Notey",
     "Notey terms of use in English: license, user content, Apple auto-renewing subscriptions, marketplace purchases, AI features and liability.",
     TERMS_EN.format(**ctx), lang="en", active="terms-en.html")
print("built")
