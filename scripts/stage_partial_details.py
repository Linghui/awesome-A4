"""Stage reviewed short-form detail pages for four existing supplementary editions."""
import hashlib
import json
import re
from pathlib import Path
from html import escape as h
from xml.etree import ElementTree as ET
from PIL import Image
from build_discovery import document, ORIGIN, _PilotLinks
from page_tools import NATIVE, GLOBE
from stage_partial_gallery_locales import pilot_items

WORK = "family-paper-symbol-bingo"
CORE = ("en", "zh", "fr", "es", "sw", "pt", "ar")
TARGETS = {
    "ceb": ("ceb-Latn", "Sinugbuanong Binisaya", "Pinulongan", "I-download ang PDF", "6e34f4531644fb80904d22ebfacbb0d14f329a58875244c2d31487e969aa95aa"),
    "so": ("so-Latn", "Af-Soomaali", "Luqad", "Soo dejiso PDF", "efb47615d8f2dae14a2cebe568641b2fb43d06bd2fac5f191086457427b30096"),
    "th": ("th", "ไทย", "ภาษา", "ดาวน์โหลด PDF", "d1dd2cbed394507d7039ba3e327ac90ab9612178df6b7947922782173b6fe788"),
    "uk": ("uk", "Українська", "Мова", "Завантажити PDF", "48506943bd15fbbe8e320d5c5259966910f5b5decdf85cd1694e7fff934a67a8"),
    "af": ("af-Latn", "Afrikaans", "Taal", "Laai PDF af", "9ebefe7ee59234727bf50433acd67b44ef0fedaf746c3569e992d937b358698b"),
    "fil": ("fil-Latn", "Filipino", "Wika", "I-download ang PDF", "8769e9efb8992f2ef54aed469441385b22868ee09d2243cce0691adc0d0d2d87"),
}
ROUTES = {k: f"works/{WORK}/{k}/" for k in (*CORE, *TARGETS)}
ALTS = {k: ROUTES[k] for k in (*CORE, "so", "th", "uk", "af")}
LIC = "https://creativecommons.org/publicdomain/zero/1.0/"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
UP = "../../../"

def require(ok, why):
    if not ok:
        raise ValueError(why)

def one(s, old, new):
    require(s.count(old) == 1, f"Expected one anchor: {old[:80]}")
    return s.replace(old, new, 1)

def check_row(row, locale):
    prefix = f"language-gallery/{locale}/{WORK}/"
    require(row["id"] == WORK and row["lang"] == locale and row["pages"] == 1
            and row["orientation"] == "portrait", "Wrong row identity")
    require(row["pdf"] == f"language-pilots/{locale}/assets/{WORK}.pdf"
            and row["preview"] == prefix + "thumb.webp"
            and row["preview_pages"] == [prefix + "page-01.webp"], "Wrong asset route")
    require(row["title"].strip() and row["summary"].strip()
            and "work" not in row, "Invalid row / already linked")
    if locale == "fil":
        require(row["category"] == "02-games-and-cards" and row["title"] == "Bingo ng mga Simbolo sa Papel"
                and row["summary"] == "Makinig sa pahiwatig, hanapin ang simbolo at bumuo ng linya nang magkasama. · 2–4 manlalaro · edad 5 pataas kung may tagabasa · 5 minuto · I-print sa isang panig ng A4, itim at puti. Lapis ang kailangan; hindi kailangang gumupit."
                and row["instructions"] == "A4 · Aktuwal na laki · Isang pahina", "Unreviewed Filipino bingo row")
    if locale == "af":
        require(row["category"] == "02-games-and-cards" and row["title"] == "Simboolbingo op papier"
                and row["summary"] == "Luister na 'n leidraad, vind 'n simbool en maak saam 'n lyn. · 2–4 spelers · ouderdom 5+ met iemand wat lees · 5 minute · Moenie sny nie. Om die bord weer te gebruik, volg die lyn met 'n vinger eerder as om te merk, en hou saam tred met die gekose blokkies."
                and row["instructions"] == "A4 · werklike grootte · een bladsy", "Unreviewed Afrikaans bingo row")
    if locale == "th":
        require(row["category"] == "02-games-and-cards" and row["title"] == "บิงโกสัญลักษณ์บนกระดาษ"
                and row["summary"] == "ฟังคำใบ้ หารูปที่ตรงกัน แล้วช่วยกันทำให้ครบหนึ่งแถว ไม่ต้องตัด"
                and row["instructions"] == "A4 · ขนาดจริง · หน้าเดียว", "Unreviewed Thai bingo row")

    if locale == "uk":
        require(row["category"] == "02-games-and-cards" and row["title"] == "Паперове бінго з фігурами"
                and hashlib.sha256(row["summary"].encode()).hexdigest() == "28dc71a430026344f52e6fba9e01a4507de62737bdd7dcaa7f126859d32ccf06"
                and row["instructions"] == "A4 · Фактичний розмір · Одна сторінка", "Unreviewed Ukrainian bingo row")

def path(site, rel):
    p = site / rel
    require(p.resolve().is_relative_to(site) and p.is_file() and not p.is_symlink(),
            f"Missing/unsafe staged file: {rel}")
    return p

def validate_dir(text, locale, row):
    parsed = _PilotLinks(text)
    require(parsed.lang == TARGETS[locale][0] and not parsed.noindex
            and parsed.canonicals == [ORIGIN + f"language-pilots/{locale}/"],
            "Wrong/not public locale directory")
    chunks = list(re.finditer(r"<article>(.*?)</article>", text, re.S))
    target = [m for m in chunks if f'href="assets/{WORK}.pdf"' in m.group()]
    require(len(target) == 1, "Missing/duplicate target directory article")
    m = target[0]
    updated = re.sub(r"<h2>([^<]+)</h2>",
                     lambda x: f'<h2><a href="../../{ROUTES[locale]}">{x[1]}</a></h2>', m.group())
    require(updated != m.group() and updated.count(f'href="../../{ROUTES[locale]}"') == 1,
            "Unexpected target heading")
    return text[:m.start()] + updated + text[m.end():]

def language_link(k, current):
    label, tag = (TARGETS[k][1], TARGETS[k][0]) if k in TARGETS else (NATIVE[k], k)
    if k == current:
        return f'<span class="page-current" lang="{tag}" dir="auto" aria-current="page">{h(label)}</span>'
    return f'<a href="{UP + ROUTES[k]}" lang="{tag}" dir="auto">{h(label)}</a>'

def detail(locale, row, copy, tracker):
    tag, native, langlabel, download, _ = TARGETS[locale]
    require(copy["lang"] == tag and copy["name"] == native and len(copy["rules"]) == 3
            and all(x.strip() for x in copy["rules"]), "Wrong copy")
    route = ROUTES[locale]
    exact = ORIGIN + route
    hd = row["preview_pages"][0]
    title = copy.get("seo_title", row["title"])
    extra = f"<li>{h(copy['facts'])}</li>" if "facts" in copy else ""
    menu = (f'<details class="page-tool page-lang"><summary>{GLOBE}<span>{langlabel} · '
            f'<bdi lang="{tag}">{native}</bdi></span></summary><nav class="page-tool-panel" '
            f'aria-label="{langlabel}">' + ''.join(language_link(k, locale) for k in ROUTES)
            + '</nav></details>')
    rules = "".join(f"<li>{h(s)}</li>" for s in copy["rules"])
    body = f"""<header class="discovery-bar"><a class="brand" href="{UP}?lang={locale}">awesome-A4</a><a class="quiet" href="{UP}language-pilots/{locale}/">{h(copy['back'])}</a><div class="page-tool-group">{menu}</div></header>
<article><h1>{h(title)}</h1><p class="discovery-lead">{h(row['summary'])}</p><ul class="discovery-facts"><li>{h(row['instructions'])}</li>{extra}</ul>
<div class="discovery-actions"><a class="primary" href="{UP + row['pdf']}" download>{download} · <bdi>{row['pdf_kb']:.0f} KiB</bdi></a></div>
<figure class="discovery-preview"><a href="{UP + hd}"><img width="311" height="440" src="{UP + row['preview']}" alt="{h(row['title'])}" loading="lazy" decoding="async"></a><figcaption><a href="{UP + hd}">{h(copy['preview'])}</a></figcaption></figure>
<section><h2>{h(copy['how'])}</h2><ol>{rules}</ol><p>{h(copy['test'])}</p><p>{h(copy['reuse'])}</p></section>
<p class="discovery-credits">{h(copy['disclosure'])} · <a rel="license" href="{LIC}">CC0 1.0</a></p></article>"""
    j = {"@context": "https://schema.org", "@type": "CreativeWork", "name": title,
         "description": row["summary"], "url": exact, "inLanguage": tag,
         "isAccessibleForFree": True, "license": LIC,
         "encoding": {"@type": "MediaObject", "contentUrl": ORIGIN + row["pdf"],
                      "encodingFormat": "application/pdf"}, "image": ORIGIN + hd}
    # Cebuano and Filipino use valid three-letter BCP47 tags, not ISO639-1 hreflang codes.
    # Keep crawlable navigation without assigning either language the Tagalog code.
    page = document(tag, route, title, row["summary"], body,
                    ALTS if locale in ALTS else {}, UP, image=hd, structured=j)
    return one(page, "a4-analytics.js?v=11", tracker)

def link_core(page, locale):
    p = _PilotLinks(page)
    require(p.lang == locale and p.canonicals == [ORIGIN + ROUTES[locale]] and not p.noindex,
            "Wrong core route")
    current_alts = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', page)
    require(len(current_alts) == len(CORE)
            and set(current_alts) == {(k, ORIGIN + ROUTES[k]) for k in CORE},
            "Original alternate set changed")
    anchor = '<meta property="og:type" content="website">'
    page = one(page, anchor, ''.join(f'<link rel="alternate" hreflang="{k}" href="{ORIGIN + ROUTES[k]}">\n' for k in ("so", "th", "uk", "af")) + anchor)
    anchor = '</nav></details><details class="page-tool page-share"'
    return one(page, anchor, ''.join(language_link(k, locale) for k in TARGETS) + anchor)

def prepare(site):
    require(site.name == "_site", "Only operate on disposable staged Pages artifact")
    copies = json.loads((Path(__file__).parent / "partial_detail_copy.json").read_text(encoding="utf-8"))
    require(set(copies) == set(TARGETS), "Unexpected review copy set")
    catalog = json.loads(path(site, "catalog.json").read_text(encoding="utf-8"))
    items = [r for r in catalog["items"] if r["id"] == WORK]
    require(len(items) == 1 and items[0].get("license") == "CC0-1.0"
            and items[0]["category"] == "02-games-and-cards", "Source missing, duplicate or licence changed")
    home = path(site, "index.html").read_text(encoding="utf-8")
    tracker, = re.findall(r'src="(a4-analytics\.js\?v=[1-9][0-9]*)"', home)
    sitemap = path(site, "sitemap.xml")
    root = ET.fromstring(sitemap.read_bytes())
    require(root.tag == f"{{{NS}}}urlset", "Unexpected sitemap")
    urls = [e.text for e in root.findall(f"./{{{NS}}}url/{{{NS}}}loc")]
    require(len(urls) == len(set(urls)) and all(ORIGIN + ROUTES[k] in urls for k in CORE),
            "Bad original sitemap")
    changes = {}
    for locale in TARGETS:
        shard = path(site, f"gallery-data-v1/{locale}.json")
        data = json.loads(shard.read_text(encoding="utf-8"))
        require(data["schema"] == 1 and data["locale"] == locale
                and data["universal"] is False, "Wrong shard")
        matches = [r for r in data["items"] if r["id"] == WORK]
        require(len(matches) == 1, "Missing or duplicate reviewed row")
        row = matches[0]
        check_row(row, locale)
        legacy = [r for r in pilot_items(site, locale) if r["id"] == WORK]
        require(len(legacy) == 1 and (row["title"], row["summary"]) == (legacy[0]["h2"], legacy[0]["p"]),
                "Directory/shard mismatch")
        pdf = path(site, row["pdf"])
        b = pdf.read_bytes()
        require(hashlib.sha256(b).hexdigest() == TARGETS[locale][-1]
                and abs(row["pdf_kb"] - round(len(b) / 1024, 2)) < .0051, "Reviewed PDF changed")
        for rel, sz in ((row["preview"], (311, 440)), (row["preview_pages"][0], (1240, 1754))):
            with Image.open(path(site, rel)) as im:
                require(im.format == "WEBP" and im.size == sz, "Wrong preview size or encoding")
                im.load()
        out = site / ROUTES[locale] / "index.html"
        require(out.resolve().is_relative_to(site) and not out.parent.exists()
                and not out.parent.is_symlink() and not out.parent.parent.is_symlink()
                and ORIGIN + ROUTES[locale] not in urls, "Unexpected existing detail")
        changes[out] = detail(locale, row, copies[locale], tracker).encode()
        row["work"] = ROUTES[locale]
        changes[shard] = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()
        directory = path(site, f"language-pilots/{locale}/index.html")
        changes[directory] = validate_dir(directory.read_text(encoding="utf-8"), locale, row).encode()
        urls.append(ORIGIN + ROUTES[locale])
    for locale in CORE:
        p = path(site, ROUTES[locale] + "index.html")
        changes[p] = link_core(p.read_text(encoding="utf-8"), locale).encode()
    ET.register_namespace("", NS)
    for k in TARGETS:
        ET.SubElement(ET.SubElement(root, f"{{{NS}}}url"), f"{{{NS}}}loc").text = ORIGIN + ROUTES[k]
    changes[sitemap] = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    require(len(changes) == 26, "Unexpected candidate path count")
    from stage_reflection_details import extend
    from stage_bridge_details import extend as extend_bridge
    from stage_story_tamil_detail import extend as extend_story_tamil
    return extend_story_tamil(site, extend_bridge(site, extend(site, changes)))

def rollback(originals):
    for f, b in originals.items():
        if b is None:
            f.unlink(missing_ok=True)
            if f.parent.is_dir() and not any(f.parent.iterdir()):
                f.parent.rmdir()
        else:
            f.write_bytes(b)

def stage(site):
    site = site.resolve()
    changes = prepare(site)
    originals = {f: f.read_bytes() if f.exists() else None for f in changes}
    try:
        for f, b in changes.items():
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(b)
        for f, b in changes.items():
            require(f.read_bytes() == b, "Stage readback mismatch")
    except Exception:
        rollback(originals)
        raise
    return originals
