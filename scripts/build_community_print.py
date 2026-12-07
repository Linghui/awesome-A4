#!/usr/bin/env python3
"""Regenerate the no-JS, seven-language AwesomeA4 community printing pages."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = "https://linghui.github.io/awesome-A4/community-print/"
COPY = json.loads((ROOT / "scripts/community_print_copy.json").read_text(encoding="utf-8"))
ISSUES = "https://github.com/Linghui/awesome-A4/issues/new?template=print-pilot.md"
X_PROFILE = "https://x.com/a44world"


def render(lang, c):
    c = {k: escape(v) if isinstance(v, str) else v for k, v in c.items()}
    canonical = ORIGIN + lang + "/"
    switches = "\n".join(
        f'    <li><a href="../{k}/" lang="{k}" hreflang="{k}" dir="auto">{escape(v["native"])}</a></li>'
        if k != lang else f'    <li><span aria-current="page">{c["native"]}</span></li>'
        for k, v in COPY.items()
    )
    alternates = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{ORIGIN}{k}/">' for k in COPY)
    steps = "\n".join(f'      <li>{escape(s)}</li>' for s in c["steps"])
    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c["title"]} · AwesomeA4</title>
<meta name="description" content="{c["lead"]}">
<link rel="canonical" href="{canonical}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{ORIGIN}en/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AwesomeA4">
<meta property="og:title" content="{c["title"]} · AwesomeA4">
<meta property="og:description" content="{c["lead"]}">
<meta property="og:url" content="{canonical}">
<link rel="stylesheet" href="../community-print.css">
</head>
<body>
<header class="wrap sitebar">
  <a href="../../" class="wordmark"><bdi>AwesomeA4</bdi></a>
  <a href="../../browse/{lang}/">{c["browse"]}</a>
</header>
<main class="wrap">
  <section class="hero" aria-labelledby="headline">
    <p class="eyebrow">{c["eyebrow"]}</p>
    <h1 id="headline">{c["title"]}</h1>
    <p class="lead">{c["lead"]}</p>
  </section>
  <section class="support">
    <h2>{c["support"]}</h2>
    <p>{c["funding"]}</p>
  </section>
  <section class="article">
    <h2>{c["who"]}</h2>
    <p>{c["host"]}</p>
    <h2>{c["how"]}</h2>
    <ol>
{steps}
    </ol>
    <p class="privacy">{c["privacy"]}</p>
    <div class="actions">
      <a class="primary" href="{ISSUES}">{c["cta"]}</a>
      <a class="secondary" href="{X_PROFILE}">{c["social"]}</a>
    </div>
  </section>
</main>
<footer class="wrap footer">
  <nav aria-label="{c["languages"]}"><ul>
{switches}
  </ul></nav>
</footer>
</body>
</html>
"""


if __name__ == "__main__":
    for lang, copy in COPY.items():
        output = ROOT / "docs/community-print" / lang / "index.html"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render(lang, copy), encoding="utf-8")
