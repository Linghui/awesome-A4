# Contributing & Pull Request Rules / PR 贡献与合并规范

Welcome to **awesome-A4**! Every printable or translation you share helps children, teachers, families, and low-resource communities worldwide print great content for pennies.  
欢迎向 **awesome-A4** 提交新作品或新语种翻译！你的每一次贡献都将通过几分钱的 A4 纸惠及世界各地的人。

---

## Mandatory PR Quality Gates / PR 强制审查标准

Every Pull Request is automatically checked in the cloud by **PR Guardian** (`.github/workflows/pr-guardian.yml`). A PR must satisfy **all 6 rules**:

1. **100% Open & Legal License / 版权绝对清白**
   - Allowed `meta.json` `license` values ONLY:
     - `CC0-1.0`
     - `CC-BY-4.0`
     - `Public Domain`
     - `Public Domain / CC0-1.0`
   - Never upload copyrighted books, commercial worksheets, or scraped paid PDFs.
2. **Exact Standard A4 Dimensions & Page Count / 精确 A4 尺寸与页数**
   - Portrait `210 × 297 mm` or Landscape `297 × 210 mm` (`±2 mm` tolerance).
   - Actual rendered PDF page count must **exactly match** `meta.json["pages"]` (no accidental overflow blank pages).
3. **Monochrome & Ink-Saving / 黑白省墨优先**
   - Must print crisply on a cheap black-and-white printer (high contrast, clean vector lines, avoid large dark fills).
4. **Low-Bandwidth File Size Budget / 流量友好体积上限**
   - Latin / Universal printables: **`≤ 200 KB` per A4 page** (target `< 80 KB`).
   - CJK / Arabic printables: **`≤ 650 KB` per A4 page** (auto-compressed losslessly by `pypdf` + `qpdf` in cloud).
   - Never commit huge raster images inside HTML/SVG; use crisp inline SVG.
5. **Offline Self-Contained & Security-Clean / 安全离线无外链**
   - `source.html` must contain **zero** `<script>` tags, **zero** inline JS event handlers (`onclick=`, `onload=`, etc.), **zero** `<iframe>`/`<object>`/`<embed>`, and **zero** remote `http://` or `https://` asset loads (`src=`, `href=`, `url(`).
6. **Valid Folder & Metadata / 规范目录结构**
   - Place items under `printables/<01..08-category>/<lowercase-kebab-slug>/`.
   - Include a valid `meta.json` matching the schema below.

---

## Automated Review & Merge Policy / 自动审查与合并机制

- **⚡ Fast-Track Cloud Auto-Merge Eligible**：
  - PRs that **only** add or improve translation JSON files (`printables/*/*/translations/*.json`) OR add/update **pure static** A4 printables (`meta.json` + sanitized `source.html`, no Python code) **and pass 100% of PR Guardian checks** (A4 validation, license, security scan, file-size budget) are automatically marked `auto-merge-eligible` and merged automatically in the cloud!
- **🔒 Manual Maintainer Review Required (`needs-maintainer-review`)**：
  - Any PR modifying `.github/workflows/`, `scripts/`, `docs/`, `LICENSE`, or adding/editing Python (`*.py`) scripts is **never auto-merged** and waits for maintainer review.

---

## Easiest Ways to Contribute / 最简单的两种参与方式

### Option A: Add a New Language Translation (2 minutes!)
1. Pick any multilingual item under `printables/<category>/<slug>/translations/`.
2. Copy `en.json` to `<your-lang-code>.json` (e.g., `ha.json` Hausa, `am.json` Amharic, `hi.json` Hindi, `id.json` Indonesian, `vi.json` Vietnamese, `ur.json` Urdu).
3. Translate the text values cleanly and open a Pull Request! Cloud CI builds the compressed A4 PDF and updates the website automatically.

### Option B: Submit a Brand-New Static A4 Printable
Create `printables/<category>/<your-slug>/`:
- `meta.json` (required fields: `id`, `category`, `title_en`, `title_zh`, `summary_en`, `summary_zh`, `languages`, `pages`, `orientation`, `print_mode`, `tools_needed`, `ink_friendly`, `license`, `tags`, `created_at`, `instructions_en`, `instructions_zh`)
- `source.html` (standalone offline HTML + inline SVG with `@page { size: 210mm 297mm; margin: 0; }` or `297mm 210mm`)

Build & verify locally (optional — Cloud CI also builds for you):
```bash
python3 scripts/build.py <your-slug>
```
