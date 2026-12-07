#!/usr/bin/env python3
"""
PR Guardian Validator for awesome-A4.

Validates any Pull Request against strict security, copyright/license, schema,
A4 layout, and low-bandwidth file-size budgets. Determines whether a PR is
safe for automated cloud merging (pure translations or sanitized static HTML
printables under printables/) vs requiring manual maintainer review.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import List, Set, Tuple

ROOT = Path.cwd().resolve()
STATIC_ONLY = os.environ.get("A4_GUARDIAN_STATIC_ONLY") == "1"
TRUSTED_SCRIPTS = Path(__file__).resolve().parent
CATEGORIES = {c["id"] for c in json.loads((TRUSTED_SCRIPTS / "categories.json").read_text(encoding="utf-8"))}

ALLOWED_LICENSES = {
    "CC0-1.0",
    "CC-BY-4.0",
    "Public Domain",
    "Public Domain / CC0-1.0",
}

REQUIRED_META_FIELDS = {
    "id", "category", "title_en", "title_zh", "summary_en", "summary_zh",
    "languages", "pages", "orientation", "print_mode", "tools_needed",
    "ink_friendly", "license", "tags", "created_at", "instructions_en", "instructions_zh",
}

# These exact public identities predate the lowercase policy. Keep their links and
# favourites stable when editing a published work, without allowing new legacy IDs.
LEGACY_ID_AT_PATH = {
    "printables/01-paper-crafts/tangram-puzzle-pack-2026-W50/meta.json": "tangram-puzzle-pack-2026-W50",
    "printables/07-math-code-makers/platonic-solids-nets-2026-W50/meta.json": "platonic-solids-nets-2026-W50",
    "printables/08-art-and-mindfulness/geometric-mandala-2026-W50/meta.json": "geometric-mandala-2026-W50",
}


def unchanged_legacy_id(meta_path: Path, value: str, base_ref: str) -> bool:
    rel = meta_path.relative_to(ROOT).as_posix()
    if not re.fullmatch(r"[a-fA-F0-9]{40,64}", base_ref or ""):
        return False
    if value != LEGACY_ID_AT_PATH.get(rel):
        return False
    prior = subprocess.run(
        ["git", "show", f"{base_ref}:{rel}"],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    if prior.returncode:
        return False
    try:
        return json.loads(prior.stdout).get("id") == value
    except (ValueError, AttributeError):
        return False


FORBIDDEN_HTML_PATTERNS = [
    (re.compile(r"<\s*script\b", re.I), "Forbidden <script> tag"),
    (re.compile(r"<\s*(iframe|object|embed|applet)\b", re.I), "Forbidden embedded active tag"),
    (re.compile(r"\bon[a-z]+\s*=", re.I), "Forbidden inline JS event handler"),
    (re.compile(r"javascript\s*:", re.I), "Forbidden javascript: URI"),
    (re.compile(r"""(?:src|href)\s*=\s*['"]\s*https?://""", re.I), "External HTTP(S) resource URL not allowed in offline printables"),
    (re.compile(r"""url\(\s*['"]?\s*https?://""", re.I), "External CSS url() not allowed in offline printables"),
]

MAX_KB_PER_PAGE_LATIN = 220.0
MAX_KB_PER_PAGE_CJK_AR = 700.0


def get_changed_files(base_ref: str) -> List[str]:
    res = subprocess.run(
        ["git", "diff", "--name-only", f"{base_ref}...HEAD"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    return [line.strip() for line in res.stdout.splitlines() if line.strip()]


def is_safe_static_path(rel: str) -> bool:
    """Only pure translations, static HTML printables, metadata, and generated outputs are auto-merge eligible."""
    p = Path(rel)
    if rel == "BACKLOG.md":
        return True
    if not rel.startswith("printables/"):
        return False
    if p.suffix.lower() == ".py":
        return False  # Never auto-run or auto-merge untrusted Python code!
    return p.suffix.lower() in {".json", ".html", ".pdf", ".png", ".webp", ".md"}


def validate_meta(meta_path: Path, errors: List[str], base_ref: str = "") -> dict:
    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"`{meta_path.relative_to(ROOT)}`: Invalid JSON ({e})")
        return {}

    missing = REQUIRED_META_FIELDS - set(meta.keys())
    if missing:
        errors.append(f"`{meta_path.relative_to(ROOT)}`: Missing fields: {sorted(missing)}")
    if meta.get("category") not in CATEGORIES:
        errors.append(f"`{meta_path.relative_to(ROOT)}`: Invalid category `{meta.get('category')}`")
    if meta.get("license") not in ALLOWED_LICENSES:
        errors.append(
            f"`{meta_path.relative_to(ROOT)}`: Disallowed license `{meta.get('license')}` "
            f"(allowed: {sorted(ALLOWED_LICENSES)})"
        )
    if meta.get("orientation") not in {"portrait", "landscape"}:
        errors.append(f"`{meta_path.relative_to(ROOT)}`: Invalid orientation `{meta.get('orientation')}`")
    if not isinstance(meta.get("pages"), int) or not (1 <= meta["pages"] <= 12):
        errors.append(f"`{meta_path.relative_to(ROOT)}`: `pages` must be an integer between 1 and 12")
    value = str(meta.get("id", ""))
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,64}", value) and not unchanged_legacy_id(meta_path, value, base_ref):
        errors.append(f"`{meta_path.relative_to(ROOT)}`: `id` must be lowercase kebab-case (except unchanged published legacy IDs)")
    return meta


def scan_html_security(html_path: Path, errors: List[str]) -> None:
    text = html_path.read_text(encoding="utf-8", errors="replace")
    rel = html_path.relative_to(ROOT)
    for pat, msg in FORBIDDEN_HTML_PATTERNS:
        if pat.search(text):
            errors.append(f"`{rel}`: Security check failed — {msg}")


def check_pdf_budgets(item_dir: Path, meta: dict, errors: List[str], notes: List[str]) -> None:
    pages = max(int(meta.get("pages", 1)), 1)
    pdfs = sorted(item_dir.rglob("*.pdf"))
    for pdf in pdfs:
        kb = pdf.stat().st_size / 1024.0
        lang = pdf.parent.name if pdf.parent.parent.name == "editions" else "universal"
        limit = (MAX_KB_PER_PAGE_CJK_AR if lang in {"zh", "ar", "ja", "ko"} else MAX_KB_PER_PAGE_LATIN) * pages
        rel = pdf.relative_to(ROOT)
        if kb > limit:
            errors.append(f"`{rel}`: Size `{kb:.1f} KB` exceeds low-bandwidth limit `{limit:.0f} KB` ({pages}p)")
        else:
            notes.append(f"✅ `{rel}` — **{kb:.1f} KB** ({pages}p A4)")


def main() -> None:
    base_ref = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
    report_path = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "pr_report.md"

    changed = get_changed_files(base_ref)
    errors: List[str] = []
    warnings: List[str] = []
    notes: List[str] = []

    if not changed:
        warnings.append("No changed files detected.")

    unsafe_paths = [f for f in changed if not is_safe_static_path(f)]
    if unsafe_paths:
        warnings.append(
            "Touches code/workflow/non-static files — requires **manual maintainer review** (auto-merge disabled):\n"
            + "\n".join(f"  - `{f}`" for f in unsafe_paths[:15])
        )

    # Identify affected printable directories
    affected_dirs: Set[Path] = set()
    for rel in changed:
        parts = Path(rel).parts
        if len(parts) >= 3 and parts[0] == "printables":
            d = ROOT / parts[0] / parts[1] / parts[2]
            if d.exists() and (d / "meta.json").exists():
                affected_dirs.add(d)

    # Validate metadata & scan HTML security BEFORE any build execution
    slugs_to_build: List[str] = []
    meta_by_dir = {}
    for d in sorted(affected_dirs):
        meta = validate_meta(d / "meta.json", errors, base_ref)
        meta_by_dir[d] = meta
        for hf in d.rglob("*.html"):
            scan_html_security(hf, errors)
        # Validate JSON syntax for all translation files
        for jf in (d / "translations").glob("*.json") if (d / "translations").exists() else []:
            try:
                json.loads(jf.read_text(encoding="utf-8"))
            except Exception as e:
                errors.append(f"`{jf.relative_to(ROOT)}`: Invalid translation JSON ({e})")
        # Only build items whose render.py was NOT untrustingly added/modified by this PR
        render_rel = (d / "render.py").relative_to(ROOT).as_posix()
        if render_rel in changed:
            warnings.append(f"`{render_rel}` was modified — skipped executing PR Python script until maintainer review.")
        elif meta.get("id"):
            slugs_to_build.append(meta["id"])

    # Build & validate A4 dimensions + lossless compression for safe changed printables
    if STATIC_ONLY:
        raw_diff = subprocess.run(["git", "diff", "--no-ext-diff", "--no-color", f"{base_ref}...HEAD"], cwd=ROOT, capture_output=True, check=True).stdout
        text_chars = len(raw_diff.decode("utf-8", errors="replace"))
        notes.append(f"Review diff: {text_chars:,} characters; {len(raw_diff):,} UTF-8 bytes.")
        if max(text_chars, len(raw_diff)) > 120_000:
            errors.append("Review budget exceeded (120,000 chars or bytes); split or remove generated catalog/README files before review.")
        warnings.append("Technical screening only; no submitted code ran and no content was approved. Review final rendered PDFs and every locale separately.")
        for d in sorted(affected_dirs):
            if isinstance(meta_by_dir[d].get("pages"), int):
                check_pdf_budgets(d, meta_by_dir[d], errors, notes)
    if slugs_to_build and not errors and not STATIC_ONLY:
        env = dict(os.environ)
        env["AWESOME_A4_ROOT"] = str(ROOT)
        res = subprocess.run(
            [sys.executable, str(TRUSTED_SCRIPTS / "build.py"), *slugs_to_build],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            errors.append(f"A4 build/validation failed:\n```\n{res.stderr or res.stdout}\n```")
        else:
            for d in sorted(affected_dirs):
                if meta_by_dir[d].get("id") in slugs_to_build:
                    check_pdf_budgets(d, meta_by_dir[d], errors, notes)

    auto_merge_safe = (not STATIC_ONLY) and (len(errors) == 0) and (len(unsafe_paths) == 0) and (len(affected_dirs) > 0)

    status_badge = "✅ PASSED" if not errors else "❌ CHANGES REQUESTED"
    merge_verdict = (
        "⚡ **Auto-Merge Eligible** (all A4, license, security & low-bandwidth checks passed on static/translation files)"
        if auto_merge_safe
        else ("🔒 **Manual Maintainer Review Required**" if not errors else "🛑 **Blocked — Fix items below**")
    )

    lines = [
        f"## 🤖 awesome-A4 PR Guardian Report — {status_badge}",
        "",
        f"- **Verdict**: {merge_verdict}",
        f"- **Files Changed**: {len(changed)} · **Affected Printables**: {len(affected_dirs)}",
        "",
    ]
    if errors:
        lines.append("### ❌ Blocking Issues")
        lines.extend(f"- {e}" for e in errors)
        lines.append("")
    if warnings:
        lines.append("### ⚠️ Review Notes")
        lines.extend(f"- {w}" for w in warnings)
        lines.append("")
    if notes:
        lines.append("### 📄 Verified Compact A4 PDFs")
        lines.extend(f"- {n}" for n in notes)
        lines.append("")

    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(report_path.read_text(encoding="utf-8"))

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a", encoding="utf-8") as f:
            f.write(f"passed={'true' if not errors else 'false'}\n")
            f.write(f"auto_merge_safe={'true' if auto_merge_safe else 'false'}\n")

    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
