# Contributing to awesome-A4 / 参与贡献指南

Thank you for helping make great, printable A4 content freely accessible to everyone on Earth!  
感谢你一起把有趣、有用的 A4 可打印内容免费分享给全世界！

---

## Core Design Principles / 核心设计原则

1. **Standard A4 (`210 × 297 mm`)** — Design strictly for A4 (`portrait` or `landscape`) with safe printable margins (`≥ 8 mm`, except deliberate full-bleed fold lines).
2. **Ink-Saving & Monochrome-Friendly / 黑白省墨优先** — Every page must look sharp on a cheap black-and-white printer. Use crisp lines, whitespace, and subtle gray accents; avoid heavy black fills.
3. **100% Open & Legal / 版权清白** — Only submit original work (`CC0-1.0` or `CC-BY-4.0`) or verified Public Domain works. Never upload copyrighted books or paid templates.
4. **Zero-Dependency Source / 自包含源码** — Every printable lives in `printables/<category>/<slug>/` with:
   - `meta.json` — structured metadata
   - `source.html` — standalone HTML + inline CSS/SVG (no external CDNs or remote fonts required to render)
   - `printable.pdf` — generated vector A4 PDF
   - `preview.png` — generated preview image

---

## Folder Structure / 单个作品目录规范

```text
printables/<category>/<slug>/
├── meta.json        # Metadata (title, summary, print mode, tools, license, tags)
├── source.html      # Self-contained printable HTML/SVG source
├── printable.pdf    # Auto-generated A4 PDF
└── preview.png      # Auto-generated preview thumbnail
```

### `meta.json` Schema

```json
{
  "id": "classic-dart-airplane",
  "category": "01-paper-crafts",
  "title_zh": "经典高速滑翔纸飞机（打印即折版）",
  "title_en": "Classic Dart Paper Airplane (Print & Fold)",
  "summary_zh": "直接印在 A4 纸上的精确折痕线，按 1-6 步骤折叠即可飞出流畅直线。",
  "summary_en": "Print directly on A4 with mathematically aligned crease lines and numbered steps.",
  "languages": ["zh", "en"],
  "pages": 1,
  "orientation": "portrait",
  "print_mode": "single-sided",
  "tools_needed": ["none"],
  "ink_friendly": true,
  "license": "CC0-1.0",
  "tags": ["origami", "paper-airplane", "kids", "print-and-fold"],
  "created_at": "2026-12-07",
  "instructions_zh": "100% 实际大小单面打印，按编号虚线依次折叠。",
  "instructions_en": "Print single-sided at 100% scale and fold along numbered creases."
}
```

---

## Building Locally / 本地构建与预览

```bash
python3 scripts/build.py
```

This script automatically:
1. Renders every `source.html` to a crisp A4 vector `printable.pdf` via headless Chrome.
2. Verifies exact A4 page dimensions and page count.
3. Exports `preview.png` thumbnails.
4. Rebuilds `catalog.json`, `README.md`, and `docs/catalog.json`.

---

## Ideas Welcome! / 欢迎提建议与翻译

- **Translate**: Fork any `source.html` and add your language (Spanish, French, Japanese, Arabic, Hindi, etc.)!
- **Suggest**: Open an Issue or check [BACKLOG.md](BACKLOG.md) to pick an upcoming printable to craft.

## Seven-language publication rule / 七语言同质同量

- Publish the same work, page count and educational intent in English, Chinese, French, Spanish, Kiswahili, Brazilian Portuguese and Arabic. Supply the full printable, answer key and assembly steps where relevant, not just a translated title. In `meta.json` add `i18n[language] = {title, summary, instructions}` with equivalent meaning. Use stable work IDs across all editions.
- For Arabic, check right-to-left text and joined glyphs while keeping fixed artwork, grids, coordinates, formulas and measurement scales in their correct directions. Localize wordplay where a direct translation cannot work. Review every PDF at print size.
- A truly language-neutral PDF may be marked `language_neutral: true`, with all seven localized metadata/usage notes. A bilingual PDF or an English fallback is not language-neutral. The Pages build checks edition parity before publishing.


## Shared intake and language expansion

Before producing a new printable, use the [shared intake and release guide](intake/README.md) to avoid parallel duplicate work and meet the low-data budget. See the [language roadmap](LANGUAGE-ROADMAP.md) for the 5M / 1M / 200k coverage milestones.
