"""Project generated Pages data into a stable, schema-v1 per-language gallery.

The eager legacy endpoints and source homepage remain available for cached old
pages and for straightforward rollback. Only the staged homepage switches over.
"""
from pathlib import Path
import argparse
import gzip
import json
import re
from stage_partial_gallery_locales import PARTIAL, project_partial

LANGS = ("en", "zh", "fr", "es", "sw", "pt", "ar")
FIELDS = ("title", "summary", "instructions")
ITEM_KEYS = ("id", "category", "pages", "orientation", "created_at", "contributor_credit")
PART = r"[A-Za-z0-9][A-Za-z0-9_-]*"
ASSET = re.compile(rf"printables/{PART}/{PART}/(?:editions/(?:{'|'.join(LANGS)})/)?(?:printable\.pdf|preview\.png)\Z")
SLUG = re.compile(rf"{PART}\Z")
# Operational guard, deliberately generous enough for 5,000 curated works.
# The lower advisory threshold is a signal to design real lazy pagination.
MAX_RAW = 8 * 1024 * 1024
MAX_GZIP = 1024 * 1024
WARN_GZIP = 64 * 1024
RETRY = {
    "en": "Retry loading the collection", "zh": "重新加载作品库",
    "fr": "Recharger la collection", "es": "Volver a cargar la colección",
    "sw": "Jaribu kupakia mkusanyo tena", "pt": "Tentar carregar a coleção novamente",
    "ar": "إعادة محاولة تحميل المجموعة",
}


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def assignment(path, name):
    match = re.fullmatch(rf"window\.{name}\s*=\s*(\{{.*\}})\s*;\s*", path.read_text(encoding="utf-8"), re.S)
    if not match:
        raise ValueError(f"Invalid generated {name} assignment: {path.name}")
    return json.loads(match[1])


def write_budgeted(dst, content):
    body = content.encode("utf-8")
    wire = len(gzip.compress(body, compresslevel=6, mtime=0))
    if len(body) > MAX_RAW or wire > MAX_GZIP:
        raise ValueError(f"{dst.name} exceeds coarse decoded/compressed vocabulary budget")
    dst.write_bytes(body)
    mark = " (over slow-network advisory budget)" if wire > WARN_GZIP else ""
    print(f"Gallery {dst.name}: {len(body)} raw B, {wire} gzip B{mark}")
    return wire


def validate_path(site, path, pattern):
    if not isinstance(path, str) or not pattern.fullmatch(path):
        raise ValueError(f"Invalid public path: {path!r}")
    relative = Path(path)
    if relative.is_absolute():
        raise ValueError(f"Invalid public path: {path!r}")
    resolved = (site / relative).resolve()
    if not resolved.is_relative_to(site) or not resolved.is_file():
        raise ValueError(f"Missing public staged file: {path}")
    return path


def text_for(item, locale, ui):
    # Existing JS treats an empty localized object as selected (truthy).
    primary = item.get("localized", {}).get(locale)
    if primary is None:
        primary = item.get("i18n", {}).get(locale)
    primary = primary or {}
    legacy = ui["items"].get(locale, {}).get(item["id"], ())
    return {
        field: (primary.get(field) or item.get(f"{field}_{locale}")
                or (legacy[i] if i < 2 and i < len(legacy) else ""))
        for i, field in enumerate(FIELDS)
    }


def projection(site, catalog, discovery, ui, locale, universal):
    def public_rows():
        ids = set()
        for item in catalog["items"]:
            slug = item["id"]
            if not SLUG.fullmatch(slug) or slug.casefold() in ids:
                raise ValueError(f"Invalid or colliding work id: {slug}")
            ids.add(slug.casefold())
            editions = item["editions"]
            # These are exactly the selection/fallback rules of gallery.js.
            ed = editions.get("universal") if universal else editions.get(locale, editions.get("universal"))
            if not ed:
                continue
            lang = ed["lang"]
            if lang not in (locale, "universal") or (universal and lang != "universal"):
                raise ValueError(f"Invalid edition identity: {slug}/{locale}")
            row = {key: item[key] for key in ITEM_KEYS if key in item}
            row.update({field: value for field, value in text_for(item, locale, ui).items() if value})
            for key in ("pdf", "preview"):
                path = validate_path(site, ed[key], ASSET)
                expected = f"printables/{item['category']}/{slug}/"
                if lang != "universal":
                    expected += f"editions/{lang}/"
                if path != expected + ("printable.pdf" if key == "pdf" else "preview.png"):
                    raise ValueError(f"Changed print path identity: {path}")
                row[key] = path
            row.update(lang=lang, pdf_kb=ed["pdf_kb"])
            work = discovery.get("works", {}).get(slug, {}).get(locale)
            if work:
                expected = f"works/{slug}/{locale}/"
                if work != expected or not (site / expected / "index.html").is_file():
                    raise ValueError(f"Unexpected discovery path for {slug}/{locale}")
                row["work"] = work
            yield row

    return {"schema": 1, "locale": locale, "universal": universal,
            "categories": [
                [c["id"], ui["categories"].get(locale, {}).get(c["id"]) or c.get("name_"+locale, "")]
                for c in catalog["categories"]
            ],
            "items": list(public_rows())}


def replace_one(source, before, after):
    if source.count(before) != 1:
        raise ValueError(f"Unexpected staged homepage anchor: {before}")
    return source.replace(before, after, 1)


def replace_gallery_script(source, filename, alias):
    # Keep the version in the staged URL so a browser cannot reuse a stale alias.
    tag = re.compile(
        rf'<script defer src="{re.escape(filename)}(?P<version>\?v=[A-Za-z0-9._-]+)?"></script>'
    )
    if len(tag.findall(source)) != 1:
        raise ValueError(f"Expected exactly one source script tag: {filename}")
    return tag.sub(
        lambda match: f'<script defer src="{alias}{match["version"] or ""}"></script>',
        source,
        count=1,
    )


def stage(site):
    site = site.resolve()
    family = site / "gallery-data-v1"
    alias = site / "gallery-player-v1.js"
    chrome = site / "gallery-chrome-v1.js"
    for path in (family, alias, chrome):
        if path.exists() or path.is_symlink():
            raise ValueError(f"Refusing to overwrite gallery output: {path.name}")
    catalog = json.loads((site / "catalog.json").read_text(encoding="utf-8"))
    discovery = assignment(site / "discovery-data.js", "A4_DISCOVERY")
    ui = assignment(site / "gallery-locales.js", "A4_LOCALES")
    found=set(ui["chrome"])
    enabled=tuple(PARTIAL) if found == set(LANGS) | set(PARTIAL) else ()
    if found != set(LANGS) | set(enabled):
        raise ValueError("Gallery shard language set and chrome don't match")
    universal = any("universal" in item["editions"] for item in catalog["items"])
    nav = {}
    for locale in LANGS:
        directory = discovery["directories"].get(locale)
        if directory != f"browse/{locale}/" or not (site / directory / "index.html").is_file():
            raise ValueError(f"Missing expected error-safe plain catalogue: {locale}")
        rank = discovery["recognition"][locale]
        if rank["path"] != f"recognition/{locale}/" or not (site / rank["path"] / "index.html").is_file():
            raise ValueError(f"Missing expected recognition link: {locale}")
        nav[locale] = dict(native=catalog["languages"][locale]["native"],
                           directory=directory, plain=discovery["strings"][locale][1],
                           rank={key: rank[key] for key in ("path", "label", "byline")})
    for locale in enabled:
        native, plain, retry, _ = PARTIAL[locale]
        nav[locale] = dict(native=native, directory=f"language-pilots/{locale}/", plain=plain, partial=True)
        ui["chrome"][locale]["retryGallery"] = retry
    manifest = compact(dict(schema=1, locales=nav, universal=universal)).replace("<", r"\u003c")
    if len(manifest.encode("utf-8")) > 8 * 1024:
        raise ValueError("Inline route manifest exceeds 8 KiB")
    index = site / "index.html"
    home = index.read_text(encoding="utf-8")
    home = replace_one(home, '<script defer src="data.js"></script>',
                       f'<script id="gallery-shard-map" type="application/json">{manifest}</script>')
    home = replace_one(home, '<script defer src="discovery-data.js"></script>\n', '')
    home = replace_gallery_script(home, "gallery-locales.js", chrome.name)
    home = replace_gallery_script(home, "gallery.js", alias.name)
    home = replace_one(home, 'id="empty" class="empty" hidden',
                       'id="empty" class="empty" aria-live="polite" hidden')
    home = replace_one(home, '>Clear filters</button></div>',
                       '>Clear filters</button>'
                       '<button id="gallery-retry" type="button" data-msg="retryGallery" hidden>'
                       'Retry loading the collection</button></div>')
    # Validate and write data before flipping the root page. CI publishes only on success.
    family.mkdir()
    for locale in LANGS:
        names = (locale, f"{locale}-universal") if universal else (locale,)
        for name in names:
            write_budgeted(family / (name + ".json"),
                           compact(projection(site, catalog, discovery, ui, locale, name != locale)))
        ui["chrome"][locale]["retryGallery"] = RETRY[locale]
    if enabled and (site / "language-gallery").exists():
        raise ValueError("Refusing to overwrite language preview output")
    for locale in enabled:
        write_budgeted(family / (locale + ".json"), compact(project_partial(site, catalog, ui, locale)))
    write_budgeted(chrome, f'window.A4_LOCALES={compact(dict(chrome=ui["chrome"], items={}, categories=ui["categories"]))};\n')
    write_budgeted(alias, (site / "gallery.js").read_text(encoding="utf-8"))
    index.write_text(home, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    stage(parser.parse_args().site)
