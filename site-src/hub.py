"""Community front door. Historical articles remain available at their existing URLs."""
from html import escape
from pathlib import Path
import forum

TEXT = {
'pl': """Społeczność|Zgłoś robota|do testów.|Masz Monsieur Cuisine Connect, Trend lub Smart? Opisz swój model i jego stan. Zgłoszenie trafi bezpośrednio do autora projektu.|Zgłoś urządzenie|Zapisz się na aktualizacje|Forum|Wsparcie|Historia|Masz pytanie?|Pytaj o instalację, zgłaszaj błędy i dziel się przepisami. Możesz pisać bez konta GitHub. Nie publikuj kodów testera ani danych kontaktowych.|Otwórz forum|Otrzymuj wiadomości o kolejnych wydaniach dla swojego modelu. Zapis nie daje automatycznie dostępu do testów.|Jak to się zaczęło?|Na jednym Connectcie pojawił się wybór między fabryczną aplikacją a Lidlomix Pro. Z czasem dołączyły przepisy offline, waga w trakcie gotowania i przesyłanie przepisów z telefonu.|Początki projektu|Archiwum wydań|Wesprzyj rozwój|Możesz pomóc, opisując usterkę na forum, udostępniając urządzenie do prób lub stawiając autorowi kawę.|Prywatność|Strefa testerów|Instrukcja USB|Poznaj Pro|Zgłoszenie jest prywatne|Menu programów|Przejdź do treści""",
'en': """Community|Offer your robot|for testing.|Have a Monsieur Cuisine Connect, Trend or Smart? Tell the developer which model you have and what condition it’s in.|Offer a device|Get update alerts|Forum|Support|History|Have a question?|Ask about installation, report bugs or share recipes without a GitHub account. Keep tester codes and contact details private.|Open the forum|Get news about releases for your model. Signing up does not automatically grant access to testing.|How did it start?|It began with a choice between the original app and Lidlomix Pro on one Connect. Offline recipes, weighing during cooking and transfers from a phone followed.|Project origins|Release archive|Support development|Help by reporting a problem on the forum, lending a device or buying the developer a coffee.|Privacy|Tester area|USB guide|Explore Pro|Private submission|Programme menu|Skip to content""",
'de': """Community|Dein Gerät|im Test.|Du hast einen Monsieur Cuisine Connect, Trend oder Smart? Teile dem Entwickler direkt mit, welches Modell du hast und in welchem Zustand es ist.|Gerät anbieten|Updates abonnieren|Forum|Unterstützung|Geschichte|Noch Fragen?|Frage nach der Installation, melde Fehler oder teile Rezepte. Ein GitHub-Konto ist nicht nötig. Poste keine Testcodes oder Kontaktdaten.|Zum Forum|Erhalte Neuigkeiten zu Versionen für dein Modell. Die Anmeldung gewährt keinen automatischen Testzugang.|Wie fing alles an?|Am Anfang stand die Wahl zwischen der Original-App und Lidlomix Pro auf einem Connect. Später kamen Offline-Rezepte, Wiegen beim Kochen und Rezepte vom Handy hinzu.|Die Anfänge|Versionsarchiv|Entwicklung unterstützen|Melde einen Fehler im Forum, leihe ein Gerät für Tests aus oder spendiere dem Entwickler einen Kaffee.|Datenschutz|Testbereich|USB-Anleitung|Pro entdecken|Private Anfrage|Programmmenü|Zum Inhalt""",
'fr': """Communauté|Proposez votre robot|pour les tests.|Vous avez un Monsieur Cuisine Connect, Trend ou Smart ? Indiquez directement au développeur le modèle et son état.|Proposer un robot|Suivre les mises à jour|Forum|Soutien|Histoire|Une question ?|Parlez de l’installation, signalez un problème ou partagez des recettes sans compte GitHub. Gardez vos codes de test et vos coordonnées privés.|Accéder au forum|Recevez les nouveautés pour votre modèle. L’inscription ne donne pas automatiquement accès aux tests.|Comment tout a commencé|Tout a commencé par le choix entre l’application d’origine et Lidlomix Pro sur un même Connect. Puis sont arrivées les recettes hors ligne, la pesée en cours de cuisson et les recettes envoyées du téléphone.|Les débuts|Archives des versions|Soutenir le projet|Signalez un problème sur le forum, prêtez un robot pour les tests ou offrez un café au développeur.|Confidentialité|Espace testeurs|Guide USB|Découvrir Pro|Envoi privé|Menu des programmes|Aller au contenu""",
'it': """Comunità|Proponi il tuo robot|per i test.|Hai un Monsieur Cuisine Connect, Trend o Smart? Indica il modello e le sue condizioni direttamente allo sviluppatore.|Proponi un robot|Ricevi aggiornamenti|Forum|Sostegno|Storia|Hai una domanda?|Chiedi aiuto per l’installazione, segnala errori o condividi ricette senza un account GitHub. Non pubblicare codici di test o recapiti.|Apri il forum|Ricevi notizie sulle versioni per il tuo modello. L’iscrizione non dà automaticamente accesso ai test.|Come è iniziato tutto?|All’inizio si poteva scegliere tra l’app originale e Lidlomix Pro sullo stesso Connect. Poi sono arrivate le ricette offline, la pesatura durante la cottura e le ricette inviate dal telefono.|Le origini|Archivio versioni|Sostieni lo sviluppo|Segnala un problema sul forum, presta un robot per i test oppure offri un caffè allo sviluppatore.|Privacy|Area tester|Guida USB|Scopri Pro|Invio privato|Menu programmi|Vai al contenuto""",
'es': """Comunidad|Ofrece tu robot|para pruebas.|¿Tienes un Monsieur Cuisine Connect, Trend o Smart? Indica al desarrollador el modelo y el estado del aparato en un mensaje privado.|Ofrecer un robot|Recibir novedades|Foro|Apoyo|Historia|¿Tienes dudas?|Pregunta por la instalación, informa de errores o comparte recetas sin cuenta de GitHub. No publiques códigos de prueba ni datos de contacto.|Abrir el foro|Recibe noticias sobre versiones para tu modelo. Registrarte no garantiza el acceso a las pruebas.|¿Cómo empezó todo?|Todo empezó al poder elegir entre la aplicación original y Lidlomix Pro en un mismo Connect. Después llegaron las recetas sin conexión, el pesaje durante la cocción y el envío de recetas desde el móvil.|Los inicios|Historial de versiones|Apoya el desarrollo|Informa de un problema en el foro, presta un robot para pruebas o invita al desarrollador a un café.|Privacidad|Zona de pruebas|Guía USB|Descubre Pro|Envío privado|Menú de programas|Ir al contenido"""
}

def render(lang, picker, alternates, base, repository):
    t = list(map(escape, TEXT[lang].split('|')))
    assert len(t) == 26
    sub = '' if lang == 'pl' else lang + '/'
    prefix = '../' if sub else ''
    portal = 'https://lidlomixpro.zakai.eu/' + sub
    contact = 'spolecznosc.html'
    thumb = f'media/jezyki/{lang}/programs.webp'
    panel = forum.owner_panel().replace('src="panel.js',f'src="{prefix}panel.js')
    return f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lidlomix Pro — {t[0]} · {t[4]}</title><meta name="description" content="{t[3]}">
<link rel="canonical" href="{base}{sub}">{alternates}
<link rel="icon" type="image/webp" href="{prefix}media/mark.webp">
<meta property="og:title" content="Lidlomix Pro · {t[0]}"><meta property="og:description" content="{t[3]}">
<meta property="og:image" content="{base}{thumb}"><meta property="og:url" content="{base}{sub}">
<link rel="stylesheet" href="{prefix}styl.css"><link rel="stylesheet" href="{prefix}hub.css">
<script src="{prefix}hub.js" defer></script></head>
<body class="hub"><a class="skip-hub" href="#main">{t[25]}</a>
<header><div class="rail"><a class="identity" href="{portal}"><img class="mark" src="{prefix}media/mark.webp" width="36" height="36" alt="">Lidlomix <b>Pro</b></a>
<nav><a href="{contact}">{t[6]}</a><a href="#wsparcie">{t[7]}</a><a href="#wpisy">{t[8]}</a></nav>
<a class="ink" href="{portal}#alfa">{t[20]} ↗</a></div>
<div class="rail locales">{picker}</div></header>
<main id="main">
<section class="rail lead" id="contact"><div><div class="overline">{t[0]} &nbsp; / &nbsp; Lidlomix Pro</div>
<h1>{t[1]} <em>{t[2]}</em></h1><p>{t[3]}</p>
<div class="buttons"><a class="blue" href="{contact}#sprzet">{t[4]} →</a><a href="{contact}#aktualizacje">{t[5]} →</a></div>
<small><svg viewBox="0 0 20 20" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="4" y="8" width="12" height="10" rx="2"/><path d="M6 8V6a4 4 0 0 1 8 0v2"/></svg> {t[23]}</small></div>
<a class="machine" href="{portal}#mozliwosci"><div class="screen"><img src="{prefix}{thumb}" width="1024" height="600" alt="{t[24]}"></div>
<span>{t[22]} ↗</span></a></section>
<div class="mist"><div class="rail pair">
<section id="forum"><span class="symbol" aria-hidden="true">?</span><h2>{t[9]}</h2><p>{t[10]}</p><a href="{contact}">{t[11]} →</a></section>
<section id="zapisy"><span class="symbol" aria-hidden="true">✉</span><h2>{t[5]}</h2><p>{t[12]}</p><a href="{contact}#aktualizacje">{t[5]} →</a></section>
</div></div>
<div class="rail pair"><section id="wpisy"><div class="overline">{t[8]}</div><h2>{t[13]}</h2><p>{t[14]}</p>
<div class="buttons"><a href="{portal}#wpisy">{t[15]} →</a><a href="aktualizacje.html">{t[16]} →</a>{forum.documentation_link(lang, repository)}</div></section>
<section id="wsparcie"><div class="overline">{t[7]}</div><h2>{t[17]}</h2><p>{t[18]}</p><div class="buttons"><a href="https://buycoffee.to/beniamin-tv6">BuyCoffee.to ↗</a><a href="https://ko-fi.com/beniaminzak">Ko-fi ↗</a></div></section></div>
</main><footer><div class="rail"><strong>Lidlomix Pro · Beniamin Żak</strong><a href="{portal}">{t[22]}</a><a href="instalacja.html">{t[21]}</a><a href="{portal}#instrukcja-chatgpt">ChatGPT ↗</a><a href="prywatnosc.html">{t[19]}</a></div></footer>
{panel}</body></html>"""
