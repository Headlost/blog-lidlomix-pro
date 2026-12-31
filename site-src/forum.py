"""Render the six language versions of the shared forum."""

from html import escape
import json
from pathlib import Path


SOURCE = Path(__file__).resolve().parent
COPY = json.loads((SOURCE / "forum.json").read_text(encoding="utf-8"))
BOARDS = ("zgloszenia", "pomysly", "usprawnienia", "rozmowy-ai", "pomoc", "instalacja")
TOPICS = json.loads((SOURCE / "forum-topics.json").read_text(encoding="utf-8"))
DISCUSSION = json.loads((SOURCE / "discussion.json").read_text(encoding="utf-8"))
SHORT_NAMES = {
    "pl": ["Usterki", "Pomysły", "Usprawnienia", "Przepisy", "Pytania", "Instalacja"],
    "en": ["Issues", "Ideas", "Improvements", "Recipes", "Questions", "Installation"],
    "fr": ["Problèmes", "Idées", "Améliorations", "Recettes", "Questions", "Installation"],
    "de": ["Fehler", "Ideen", "Optimierung", "Rezepte", "Fragen", "Installation"],
    "it": ["Problemi", "Idee", "Migliorie", "Ricette", "Domande", "Installazione"],
    "es": ["Problemas", "Ideas", "Mejoras", "Recetas", "Preguntas", "Instalación"],
}
ICONS = {
    "zgloszenia": "M10 4a2.3 2.3 0 0 1 4 0l8 14a2 2 0 0 1-2 3H4a2 2 0 0 1-2-3z M12 9v4m0 4h.01",
    "pomysly": "M9 17c0-3-4-3-4-8a7 7 0 0 1 14 0c0 5-4 5-4 8ZM10 21h4m-2-4v-6m-2-2 2 2 2-2",
    "usprawnienia": "M3 6h9m6 0h3M3 17h3m6 0h9M15 3a3 3 0 1 0 .01 0M9 14a3 3 0 1 0 .01 0",
    "rozmowy-ai": "M6 13a4 4 0 0 1 1-8 5.5 5.5 0 0 1 10 0 4 4 0 0 1 1 8v7H6ZM6 16h12m-8-4v4m4-4v4",
    "pomoc": "M4 17a9 9 0 1 1 4 3l-5 1ZM9.7 9a2.4 2.4 0 1 1 4 1.8Q12 12 12 13m0 3h.01",
    "instalacja": "M12 3v11m-5-5 5 5 5-5M4 14v4q0 3 3 3h10q3 0 3-3v-4",
    "search": "M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0Zm-2 5 6 6",
    "compose": "M12 5v14M5 12h14",
    "lock": "M6 10h12q2 0 2 2v7q0 2-2 2H6q-2 0-2-2v-7q0-2 2-2ZM8 10V7a4 4 0 0 1 8 0v3m-4 4v3",
    "down": "m6 9 6 6 6-6",
}


def icon(key):
    return (f'<svg aria-hidden="true" focusable="false" width="24" height="24" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.85">'
            f'<path d="{ICONS[key]}"/></svg>')


def owner_panel():
    panel = (SOURCE / "forum-panel.html").read_text(encoding="utf-8")
    boards = "\n".join(
        f'<option value="{key}">{escape(title)}</option>'
        for key, title in zip(BOARDS, COPY["boardNames"][0], strict=True)
    )
    return panel.replace("<!-- panel-boards -->", boards)


def contact_form(t, heading, key, endpoint, submit, privacy_link):
    hardware = endpoint == "hardware"
    description = t("condition" if hardware else "comment")
    required = ' minlength="8" required' if hardware else ""
    return f'''
    <details class="forum-contact-card" id="{key}" name="contact-forms">
      <summary>{t(heading)}</summary>
      <form class="blog-form" data-endpoint="{endpoint}" method="post">
        <label>{t("email")} <input name="email" type="email" maxlength="254" autocomplete="email" required></label>
        <label>{t("model")} <select name="model" required>
          <option value="">{t("choose")}</option><option>Connect</option><option>Smart</option><option value="Inny">Connect Trend / {t("other")}</option>
        </select></label>
        <div class="form-location">
          <label>{t("postal")} <input name="postalCode" autocomplete="section-{endpoint} postal-code" maxlength="16"></label>
          <label>{t("city")} <input name="city" autocomplete="section-{endpoint} address-level2" maxlength="100"></label>
        </div>
        <label>{description} <textarea name="description" maxlength="800" rows="4"{required}></textarea></label>
        <label class="consent"><input type="checkbox" name="consent" required> {t("consent")}</label>
        <div class="form-trap" aria-hidden="true"><input name="website" aria-label="Website" tabindex="-1" autocomplete="off"></div>
        <div class="forum-submit"><button type="submit">{t(submit)}</button> {privacy_link}</div>
        <p role="status" aria-live="polite"></p>
      </form>
    </details>'''


def documentation_link(code, repository):
    label = escape(DISCUSSION[code]["documentation"])
    return (f'<a href="{repository}/blob/main/technika/{code}.md" hreflang="{code}">'
            f'{label} <span aria-hidden="true">↗</span></a>')


def render(code, index, site, language_nav, alternate_links, repository):
    copy = {name: texts[index] for name, texts in COPY.items()}
    copy.update(DISCUSSION[code])
    copy["pinnedTopics"] = {}
    for board in BOARDS:
        copy["pinnedTopics"][board] = []
        for topic in TOPICS[board]:
            title, body = topic[code]
            entry = {"id": topic["id"], "name": "Lidlomix Pro", "title": title, "body": body}
            if topic.get("guide"):
                entry["guide"] = True
            copy["pinnedTopics"][board].append(entry)

    def t(key):
        return escape(copy[key])

    prefix = "" if code == "pl" else "../"
    category_links = "\n".join(
        f'<a href="#{key}" id="{key}" data-board="{key}" data-kind="{key}">'
        f'<span aria-hidden="true">{icon(key)}</span><strong>{escape(title)}</strong></a>'
        for key, title in zip(BOARDS, SHORT_NAMES[code], strict=True)
    )
    board_choices = "".join(
        f'<option value="{key}">{escape(name)}</option>'
        for key, name in zip(BOARDS, copy["boardNames"], strict=True)
    )
    language_data = json.dumps(copy, ensure_ascii=False).replace("<", "\\u003c")
    privacy = escape(site.get("privacy", "Polityka prywatności"))
    privacy_link = f'<a href="prywatnosc.html">{privacy}</a>'
    footer = escape(site.get("footer", "Lidlomix Pro to autorski, niezależny projekt Beniamina Żaka. Nazwy Lidl, Monsieur Cuisine i SilverCrest należą do ich właścicieli."))
    panel = owner_panel() if code == "pl" else ""
    panel_link = ' · <button type="button" class="panel-opener" data-open-owner-panel>Panel projektu</button>' if panel else ""
    return f'''<!doctype html>
<html lang="{code}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{t("title")}</title>
  <link rel="icon" type="image/webp" href="{prefix}media/mark.webp">
  <meta name="description" content="{t("intro")}">
  {alternate_links}
  <link rel="stylesheet" href="{prefix}styl.css?v=naglowki-2">
  <link rel="stylesheet" href="{prefix}languages.css">
  <link rel="stylesheet" href="{prefix}hub.css">
  <link rel="stylesheet" href="{prefix}forum.css?v=20261231-1">
  <script src="{prefix}blog.js?v=20261220-3" defer></script>
  <script src="{prefix}forum.js?v=20261220-3" defer></script>
</head>
<body class="forum-page">
<a class="localized-skip" href="#forum">{escape(site.get("skip", "Przejdź do treści"))}</a>
<header>
  <div class="wrap">
    <a class="brand" href="index.html"><img src="{prefix}media/mark.webp" width="36" height="36" alt="">Lidlomix <b>Pro</b></a>
    <a class="forum-home" href="index.html">{t("home")}</a>
    <a class="forum-contact-link" href="#kontakt" aria-label="{t("contact")}">{icon("lock")}<span>{t("contact")}</span></a>
    <details class="forum-language">
      <summary aria-label="{code.upper()} · {t("language")}">{code.upper()} {icon("down")}</summary>
      {language_nav}
    </details>
  </div>
</header>
<main class="wrap" id="forum">
  <div class="forum-intro">
    <div class="forum-headline">
      <div><h1>{t("title")}</h1><p>{t("intro")}</p>
        <p class="forum-docs">{documentation_link(code, repository)}</p>
      </div>
      <svg class="talk-art" aria-hidden="true" viewBox="0 0 180 104" width="180" height="104" fill="none">
        <g transform="translate(7 5) rotate(-8 63 44)">
          <path d="M24 2h71a22 22 0 0 1 22 22v23a22 22 0 0 1-22 22H51L23 87V69A22 22 0 0 1 1 47V24A22 22 0 0 1 24 2" fill="white"/>
          <path d="M24 27h63M24 42h40" stroke="#2553ed" stroke-width="7" stroke-linecap="round"/>
        </g>
        <g transform="translate(85 34) rotate(9 40 30)">
          <path d="M17 0h50q17 0 17 17v17q0 17-17 17v14L48 51H17Q0 51 0 34V17Q0 0 17 0" fill="#bef580"/>
          <path d="M24 26h.1M42 26h.1M60 26h.1" stroke="#183770" stroke-width="8" stroke-linecap="round"/>
        </g>
      </svg>
    </div>
    <div class="forum-actions">
      <label class="forum-search">{icon("search")}<input type="search" data-topic-search aria-label="{t("allSearch")}" placeholder="{t("allSearch")}" autocomplete="off"></label>
      <button type="button" data-compose>{icon("compose")}{t("newTopic")}</button>
    </div>
  </div>
  <p class="forum-preview" data-forum-preview hidden>{t("preview")}</p>
  <div class="forum-layout">
    <nav class="boards" id="dzialy" aria-label="{t("sections")}">{category_links}</nav>
    <section class="topic-panel" id="rozmowy" aria-labelledby="board-title">
      <div class="topic-controls">
        <div class="board-heading">
          <h2 id="board-title">{t("conversations")}</h2>
          <a data-all-boards href="#dzialy" hidden>← {t("allBoards")}</a>
        </div>
        <div class="forum-filters">
          <label title="{t("original")}"><input type="checkbox" data-all-languages> {t("allLanguages")}</label>
          <select data-topic-sort aria-label="{t("order")}">
            <option value="latest">{t("byActivity")}</option>
            <option value="replies">{t("byReplies")}</option>
            <option value="unanswered">{t("unanswered")}</option>
          </select>
        </div>
      </div>
      <p data-board-description hidden></p>
      <div class="conversation-list" data-topic-list></div>
      <section data-pinned-section hidden><h3>{t("read")}</h3>
        <div class="conversation-list" data-pinned-list></div></section>
      <div class="topic-state">
        <p data-topic-status role="status">{t("loading")}</p>
        <button type="button" class="forum-neutral" data-reset-filters hidden>{t("clear")}</button>
        <button type="button" class="forum-neutral" data-topic-more hidden>{t("more")}</button>
        <button type="button" class="forum-neutral" data-topic-retry hidden>{t("retry")}</button>
      </div>
    </section>
  </div>
  <details class="forum-contact-card forum-rules" id="zasady">
    <summary>{t("rules")}</summary>
    <ol><li>{t("rule1")}</li><li>{t("rule2")}</li><li>{t("rule3")}</li><li>{t("recipeRule")}</li></ol>
    <p data-forum-approval-status>{t("approval")}</p>
  </details>
  <section class="forum-private" id="kontakt">
    <h2>{icon("lock")}{t("private")}</h2><p>{t("contactIntro")}</p>
    <div class="forum-contact-options">{contact_form(t, "waitlist", "aktualizacje", "waitlist", "join", privacy_link)}{contact_form(t, "hardware", "sprzet", "hardware", "offer", privacy_link)}
    </div>
  </section>
  <dialog class="forum-dialog" id="forum-composer" aria-labelledby="compose-title">
    <div class="forum-dialog-heading"><h2 id="compose-title">{t("newTopic")}</h2>
      <button type="button" class="forum-neutral" data-close-dialog>{t("close")}</button></div>
    <form class="blog-form" data-endpoint="comments" method="post">
      <p class="forum-warning">{t("notice")}</p>
      <label data-board-field>{t("category")}<select name="post" required>
        <option value="">— {t("sections")} —</option>{board_choices}
      </select></label>
      <input name="replyTo" type="hidden">
      <input name="locale" type="hidden" value="{code}">
      <label data-topic-title>{t("subject")} <input name="title" minlength="4" maxlength="100" required></label>
      <label>{t("name")} <input name="name" maxlength="40" required></label>
      <label>{t("message")} <textarea name="body" minlength="3" maxlength="1200" rows="6" required></textarea></label>
      <div data-recipe-source hidden>
        <label>{t("recipeSource")} <input name="recipeUrl" type="url" maxlength="512" pattern="https://.+" placeholder="https://" disabled></label>
      </div>
      <div data-topic-attachment hidden>
        <label>{t("file")} <input type="file" name="image" accept="image/png,image/jpeg,image/webp" disabled></label>
        <p class="form-hint">{t("fileHint")}</p>
      </div>
      <div class="form-trap" aria-hidden="true"><input name="website" aria-label="Website" tabindex="-1" autocomplete="off"></div>
      <div class="forum-submit"><button type="submit">{t("send")}</button>
        <a href="#zasady" data-open-rules>{t("rules")}</a> {privacy_link}</div>
      <p role="status" aria-live="polite"></p>
    </form>
  </dialog>
  <dialog class="forum-dialog image-dialog" id="forum-image" aria-label="{t("attachment")}">
    <button type="button" class="forum-neutral" data-close-dialog>{t("close")}</button>
    <img alt="{t("attachment")}">
  </dialog>
</main>
<footer><div class="wrap site-footer">
  <div><p>{footer}</p><a href="{repository}">GitHub</a>{panel_link}</div>{privacy_link}
</div></footer>
<script type="application/json" id="forum-copy">{language_data}</script>
{panel}
</body>
</html>
'''
