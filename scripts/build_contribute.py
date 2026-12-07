#!/usr/bin/env python3
"""Build standalone contributor programme pages; no runtime dependencies."""
from argparse import ArgumentParser
from html import escape
import json
from pathlib import Path
from contributor_recognition import WORDS as RANK_WORDS

ORIGIN = "https://linghui.github.io/awesome-A4/contribute/"
ISSUES = "https://github.com/Linghui/awesome-A4/issues/new?template=a4-content-suggestion.md"
BASE = Path(__file__).resolve().parent
COPY = json.loads((BASE / "contribute_copy.json").read_text(encoding="utf-8"))
LANGS = {
    "en": ("en", "English"), "zh": ("zh", "简体中文"), "fr": ("fr", "Français"),
    "es": ("es", "Español"), "sw": ("sw", "Kiswahili"), "pt": ("pt-BR", "Português (Brasil)"),
    "ar": ("ar", "العربية"),
}


def render(lang, copy):
    tag, _ = LANGS[lang]
    c = {k: escape(v) for k, v in copy.items() if isinstance(v, str)}
    canonical = ORIGIN + lang + "/"
    ranking_title = escape(RANK_WORDS[lang][1])
    alternate = "\n".join(
        f'<link rel="alternate" hreflang="{loc}" href="{ORIGIN}{k}/">'
        for k, (loc, _) in LANGS.items()
    )
    language_links = "".join(
        f'<li><a lang="{loc}" hreflang="{loc}" href="../{k}/"'
        + (' aria-current="page"' if k == lang else "")
        + f'><bdi>{name}</bdi></a></li>'
        for k, (loc, name) in LANGS.items()
    )
    steps = "".join(f"<li>{escape(step)}</li>" for step in copy["steps"])
    return f"""<!doctype html>
<html lang="{tag}" dir="{'rtl' if lang=='ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{c["eyebrow"]} · AwesomeA4</title>
<meta name="description" content="{c["lead"]}">
<link rel="canonical" href="{canonical}">
{alternate}
<link rel="alternate" hreflang="x-default" href="{ORIGIN}en/">
<meta property="og:type" content="website">
<meta property="og:title" content="{c["eyebrow"]} · AwesomeA4">
<meta property="og:description" content="{c["lead"]}">
<meta property="og:url" content="{canonical}">
<link rel="stylesheet" href="../contribute.css">
</head>
<body>
<header class="wrap sitebar">
  <a class="wordmark" href="../../?lang={lang}"><bdi>AwesomeA4</bdi></a>
  <nav aria-label="{c["language"]}"><details><summary>{c["language"]}</summary><ul>{language_links}</ul></details></nav>
</header>
<main class="wrap">
  <section class="hero" aria-labelledby="headline">
    <p class="eyebrow">{c["eyebrow"]}</p>
    <h1 id="headline">{c["title"]}</h1>
    <p class="lead">{c["lead"]}</p>
    <div class="actions"><a class="primary" href="#privacy">{c["jump"]}</a></div>
  </section>
  <section class="panel" aria-labelledby="ideas">
    <h2 id="ideas">{c["ideas_title"]}</h2><p>{c["ideas"]}</p>
    <h2>{c["steps_title"]}</h2><ol>{steps}</ol>
  </section>
  <section class="panel" aria-labelledby="credit">
    <h2 id="credit">{c["credit_title"]}</h2><p>{c["credit"]}</p>
    <aside class="status"><h2>{c["reward_title"]}</h2><p>{c["reward"]}</p><p><a href="../../recognition/{lang}/">{ranking_title}</a></p></aside>
  </section>
  <section class="panel" aria-labelledby="privacy">
    <h2 id="privacy">{c["privacy_title"]}</h2><p>{c["privacy"]}</p>
    <div class="actions"><a class="primary" href="{ISSUES}">{c["cta"]}</a>
    <a class="secondary" href="../../browse/{lang}/">{c["browse"]}</a></div>
  </section>
</main>
</body></html>
"""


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
