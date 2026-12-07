#!/usr/bin/env python3
"""Generate the contributor and download-ranking pages with gallery components."""
from argparse import ArgumentParser
from html import escape as h
import json
from pathlib import Path

from contributor_recognition import WORDS as RANK_WORDS

ORIGIN = "https://linghui.github.io/awesome-A4/"
IDEA_FORM = "https://github.com/Linghui/awesome-A4/issues/new?template=a4-content-suggestion-{lang}.md"
BASE = Path(__file__).resolve().parent
COPY = json.loads((BASE / "contribute_copy.json").read_text(encoding="utf-8"))
LANGS = {
    "en": ("en", "English"), "zh": ("zh", "简体中文"), "fr": ("fr", "Français"),
    "es": ("es", "Español"), "sw": ("sw", "Kiswahili"), "pt": ("pt-BR", "Português (Brasil)"),
    "ar": ("ar", "العربية"),
}
HOME = dict(zip(LANGS, ("Home", "首页", "Accueil", "Inicio", "Mwanzo", "Início", "الرئيسية")))
EDITION = "program-gallery-2"
RANK_LEAD = dict(zip(LANGS, (
    "Rankings use verified PDF downloads, not clicks.",
    "只看经核验的 PDF 下载，不把点击当下载。",
    "Seuls les téléchargements PDF vérifiés comptent.",
    "Solo cuentan las descargas de PDF verificadas.",
    "Vipakuliwa vya PDF vilivyothibitishwa pekee ndivyo vinavyohesabiwa.",
    "Contam apenas os downloads de PDF verificados.",
    "تُحتسب تنزيلات PDF الموثّقة فقط، لا النقرات.",
)))

def gallery_shell(lang, route, title, description, main, noindex=False):
    web_tag, _ = LANGS[lang]
    c = COPY[lang]
    origin = ORIGIN + route + "/"
    canonical = origin + lang + "/"
    alternate = "\n".join(
        f'<link rel="alternate" hreflang="{tag}" href="{origin}{k}/">'
        for k, (tag, _) in LANGS.items()
    )
    languages = "".join(
        f'<li><a lang="{tag}" hreflang="{tag}" href="../{k}/"'
        + (' aria-current="page"' if k == lang else "")
        + f'><bdi>{h(name)}</bdi></a></li>'
        for k, (tag, name) in LANGS.items()
    )
    home = f"../../?lang={lang}"
    heading = f"{h(title)} · AwesomeA4"
    # Keep the established catalogue's language keys (specifically pt) for filters and test
    # compatibility. Metadata still lists the locale's standard hreflang pt-BR.
    policy = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!doctype html>
<html lang="{lang if noindex else web_tag}" dir="{'rtl' if lang=='ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#fbfaf7">
<title>{heading}</title>
<meta name="description" content="{h(description)}">
{policy}
<link rel="canonical" href="{canonical}">
{alternate}
<link rel="alternate" hreflang="x-default" href="{origin}en/">
<meta property="og:type" content="website">
<meta property="og:title" content="{heading}">
<meta property="og:description" content="{h(description)}">
<meta property="og:url" content="{canonical}">
<link rel="stylesheet" href="../../gallery.css?v=page-social-1">
<link rel="stylesheet" href="../../contribute/contribute.css?v={EDITION}">
</head>
<body>
<header class="topbar"><div class="shell toprow program-toprow">
  <a class="brand" href="{home}" aria-label="awesome-A4"><span class="brandmark" aria-hidden="true">A4</span><span>awesome<span class="brand-dash">-</span>A4</span></a>
  <div class="top-actions">
    <a class="quiet program-home" href="{home}">{h(HOME[lang])}</a>
    <details class="picker program-lang"><summary><span aria-hidden="true" class="globe">◎</span>{h(c['language'])}</summary><ul>{languages}</ul></details>
  </div>
</div></header>
<main class="shell program">{main}</main>
<footer class="shell footer program-footer"><a class="brand" href="{home}"><span class="brandmark" aria-hidden="true">A4</span><span>awesome<span class="brand-dash">-</span>A4</span></a><a class="quiet" href="../../browse/{lang}/">{h(c['browse'])}</a><a class="quiet" href="https://x.com/a44world"><bdi>@a44world</bdi></a></footer>
</body>
</html>
"""

def hero(eyebrow, title, lead, primary_url, primary, secondary_url, secondary, ranking=False):
    art = ('<path d="M44 142V89h27v53m15 0V67h27v75m15 0V47h27v95M38 146h124"/>'
           if ranking else '<path d="M44 56h100M44 78h73M44 104l10 10 22-24m15 17h54M44 147l10 10 22-24m15 17h54"/>')
    return f"""<section class="hero program-hero" aria-labelledby="headline">
  <div class="hero-copy">
    <p class="eyebrow">{h(eyebrow)}</p><h1 id="headline">{h(title)}</h1><p class="intro">{h(lead)}</p>
    <div class="hero-actions"><a class="primary" href="{h(primary_url)}">{h(primary)}</a><a class="secondary" href="{h(secondary_url)}">{h(secondary)}</a></div>
  </div>
  <div class="hero-art program-art" aria-hidden="true">
    <div class="sheet back"></div><div class="sheet front"><svg viewBox="0 0 188 252" focusable="false"><g fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{art}</g></svg><b>A4</b></div>
    <span class="decor plus">+</span><span class="decor dot"></span>
  </div>
</section>"""

def render(lang, copy):
    c = {k: h(v) for k, v in copy.items() if isinstance(v, str)}
    ranking_title = RANK_WORDS[lang][1]
    steps = "".join(f"<li>{h(step)}</li>" for step in copy["steps"])
    main = hero(copy["eyebrow"], copy["title"], copy["lead"], "#privacy",
                copy["jump"], f"../../recognition/{lang}/", ranking_title)
    main += f"""
<div class="program-grid">
  <section class="card program-card" aria-labelledby="ideas">
    <h2 id="ideas">{c["ideas_title"]}</h2><p>{c["ideas"]}</p>
    <h2>{c["steps_title"]}</h2><ol class="program-steps">{steps}</ol>
  </section>
  <section class="card program-card" aria-labelledby="credit">
    <h2 id="credit">{c["credit_title"]}</h2><p>{c["credit"]}</p>
    <aside class="status program-status"><h2>{c["reward_title"]}</h2><p>{c["reward"]}</p></aside>
  </section>
</div>
<section class="card program-card program-end" aria-labelledby="privacy">
  <h2 id="privacy">{c["privacy_title"]}</h2><p>{c["privacy"]}</p>
  <div class="hero-actions"><a class="primary" href="{IDEA_FORM.format(lang=lang)}">{c["cta"]}</a><a class="secondary" href="../../browse/{lang}/">{c["browse"]}</a></div>
</section>"""
    return gallery_shell(lang, "contribute", copy["eyebrow"], copy["lead"], main)

def write_ranking(docs, lang):
    c = COPY[lang]
    _, title, status, explanation, policy, submit = RANK_WORDS[lang]
    form_section = hero(c["eyebrow"], title, RANK_LEAD[lang], f"../../contribute/{lang}/",
                        policy, f"../../browse/{lang}/", c["browse"], ranking=True)
    main = form_section + f"""
<section class="recognition-empty" aria-labelledby="rank-status"><div class="card program-card">
  <p class="eyebrow program-kicker">{h(c["reward_title"])}</p>
  <h2 id="rank-status">{h(status)}</h2><p>{h(explanation)}</p>
  <p>{h(c["privacy"])}</p>
  <div class="hero-actions"><a class="primary" href="../../contribute/{lang}/">{h(policy)}</a>
    <a class="secondary" href="{IDEA_FORM.format(lang=lang)}">{h(submit)}</a></div>
</div></section>"""
    out = docs / "recognition" / lang / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(gallery_shell(lang, "recognition", title, explanation, main, noindex=True), encoding="utf-8")

def build(output):
    assert set(COPY) == set(LANGS)
    for lang, copy in COPY.items():
        destination = output / lang / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(render(lang, copy), encoding="utf-8")
    (output / "contribute.css").write_bytes((BASE / "contribute.css").read_bytes())

if __name__ == "__main__":
    p = ArgumentParser()
    p.add_argument("--output", type=Path, default=BASE / "preview")
    build(p.parse_args().output)
