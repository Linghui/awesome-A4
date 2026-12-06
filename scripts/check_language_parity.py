"""Block a gallery build when a printable is missing an actual supported edition."""
from pathlib import Path

CONTENT_LANGUAGES = ("en", "zh", "fr", "es", "sw", "pt", "ar")


def check_language_parity(root, items):
    problems = []
    for item in items:
        editions = item.get("editions", {})
        universal = editions.get("universal")
        if universal and item.get("language_neutral") is True:
            translations = item.get("i18n", {})
            if all(all(str(translations.get(code, {}).get(k, "")).strip()
                       for k in ("title", "summary", "instructions"))
                   for code in CONTENT_LANGUAGES):
                if all((root / universal.get(k, "")).is_file() for k in ("html", "pdf", "preview")):
                    continue
        missing = [code for code in CONTENT_LANGUAGES
                   if not all(editions.get(code, {}).get(key) and
                              (root / editions[code][key]).is_file()
                              for key in ("html", "pdf", "preview"))]
        if missing:
            problems.append(f"{item['id']}: {', '.join(missing)}")
    if problems:
        raise ValueError("Required printable editions are missing:\n" + "\n".join(problems))
    print(f"Language parity verified: {len(items)} titles × {len(CONTENT_LANGUAGES)} languages.")
