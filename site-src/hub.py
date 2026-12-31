"""Project blog. Preserve historical URLs and public forum entry points."""
from html import escape
import json
from pathlib import Path

import forum

TEXT = json.loads(Path(__file__).with_name("home.json").read_text(encoding="utf-8"))
STORIES = ("poczatki.html", "dwie-aplikacje.html", "waga-i-przepisy.html")


def render(lang, picker, alternates, base, repository):
    copy = TEXT[lang]
    t = {key: escape(value) for key, value in copy.items() if isinstance(value, str)}
    sub = '' if lang == 'pl' else lang + '/'
    prefix = '../' if sub else ''
    portal = 'https://lidlomixpro.zakai.eu/' + sub
    contact = 'spolecznosc.html'
    thumb = f'media/jezyki/{lang}/cards.webp'
    panel = forum.owner_panel().replace('src="panel.js', f'src="{prefix}panel.js')
    stories = ''.join(
        f'<li><a href="{href}">{escape(label)} <span aria-hidden="true">→</span></a></li>'
        for href, label in zip(STORIES, copy["articles"], strict=True)
    )
    title = f'Lidlomix Pro · {t["intro"]} {t["accent"]}'
    return f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{t['summary']}">
<link rel="canonical" href="{base}{sub}">{alternates}
<link rel="icon" type="image/webp" href="{prefix}media/mark.webp">
<meta property="og:title" content="{title}"><meta property="og:description" content="{t['summary']}">
<meta property="og:image" content="{base}{thumb}"><meta property="og:url" content="{base}{sub}">
<link rel="stylesheet" href="{prefix}styl.css"><link rel="stylesheet" href="{prefix}hub.css?v=story-1">
<script src="{prefix}hub.js" defer></script></head>
<body class="hub"><a class="skip-hub" href="#main">{t['skip']}</a>
<header><div class="rail"><a class="identity" href="{portal}"><img class="mark" src="{prefix}media/mark.webp" width="36" height="36" alt="">Lidlomix <b>Pro</b></a>
<nav><a href="#wpisy">{t['history']}</a><a href="#technika">{t['inside']}</a><a href="{contact}">{t['forum']}</a><a href="#wsparcie">{t['support']}</a></nav>
<a class="ink" href="{portal}">{t['home']} ↗</a></div>
<div class="rail locales">{picker}</div></header>
<main id="main">
<section class="rail lead"><div><div class="overline">{t['blog']} &nbsp; / &nbsp; Beniamin Żak</div>
<h1>{t['intro']} <em>{t['accent']}</em></h1><p>{t['summary']}</p>
<div class="buttons"><a class="blue" href="{portal}">Lidlomix Pro ↗</a><a href="#wpisy">{t['start']} ↓</a></div></div>
<a class="machine" href="{portal}#mozliwosci"><div class="screen"><img src="{prefix}{thumb}" width="1024" height="600" alt="{t['photo']}" fetchpriority="high"></div>
<span>{t['caption']} ↗</span></a></section>
<div class="mist" id="wpisy"><section class="rail chapter">
<div><div class="overline">{t['history']}</div><h2>{t['origin']}</h2><p>{t['first']}</p><p>{t['next']}</p></div>
<div class="reading"><ol>{stories}</ol><a href="aktualizacje.html">{t['archive']} →</a></div>
</section></div>
<section class="rail chapter cooking" id="technika">
<div><div class="overline">{t['inside']}</div><h2>{t['kitchen']}</h2><p>{t['example']}</p>
<p>{t['tech']}</p><div class="buttons">{forum.documentation_link(lang, repository)}</div></div>
<div><figure class="weigh"><a href="waga-i-przepisy.html#wazenie"><img src="{prefix}media/connect-aktualne/wazenie.webp" width="1024" height="600" loading="lazy" alt="{escape(copy['articles'][2])}"></a>
<figcaption>{t['weighing']}</figcaption></figure>
<p>{t['transfer']}</p><a href="{portal}#instrukcja-chatgpt">{t['phone']} ↗</a></div>
</section>
<div class="mist" id="contact"><div class="rail pair">
<section id="zapisy"><h2>{t['community']}</h2><p>{t['stage']} {t['invite']}</p>
<div class="buttons"><a href="{portal}#instalacja">{t['compat']} ↗</a><a href="{contact}#sprzet">{t['offer']} →</a><a href="{contact}#aktualizacje">{t['subscribe']} →</a></div></section>
<section id="forum"><h2>{t['ask']}</h2><p>{t['questions']}</p><a href="{contact}">{t['talk']} →</a></section>
</div></div>
<section id="wsparcie" class="rail support-row"><div><h2>{t['sponsor']}</h2><p>{t['help']}</p></div>
<div class="buttons"><a href="https://buycoffee.to/beniamin-tv6">BuyCoffee.to ↗</a><a href="https://ko-fi.com/beniaminzak">Ko-fi ↗</a></div></section>
</main><footer><div class="rail"><strong>Lidlomix Pro · Beniamin Żak</strong><a href="{portal}">{t['home']} ↗</a><a href="{portal}#alfa">{t['testers']}</a><a href="instalacja.html">{t['guide']}</a><a href="{repository}">GitHub</a><a href="prywatnosc.html">{t['privacy']}</a></div></footer>
{panel}</body></html>"""
