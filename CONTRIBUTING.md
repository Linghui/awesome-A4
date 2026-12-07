# Contributing & Pull Request Rules / PR 贡献与合并规范

Welcome to **awesome-A4**! Every printable or translation you share helps children, teachers, families, and low-resource communities worldwide print great content for pennies.  
欢迎向 **awesome-A4** 提交新作品或新语种翻译！你的每一次贡献都将通过几分钱的 A4 纸惠及世界各地的人。

---

## Mandatory PR Quality Gates / PR 强制审查标准

Pull requests are screened for technical issues by **PR Guardian** (`.github/workflows/pr-guardian.yml`). A PR must satisfy **all 6 rules**:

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

## Editorial review before publication / 内容审核先于发布

People and AI contributors are welcome. Begin with a short title, purpose, intended audience, and language list. For each asset list the specific creator, source, licence and permitted use; disclose AI assistance. Do not upload suspected illegal, explicit, graphic or private material merely to request a ruling.

欢迎个人和 AI 贡献者。先提交题目、用途、受众和语种；逐项注明原作者、来源、许可证和可复用范围，并说明 AI 参与情况。拿不准是否违法、露骨、暴力或涉及隐私的内容，不要上传公开仓库。

- **Keep each review small.** Limit the raw diff to 120,000 characters and UTF-8 bytes. Use shared layouts and compact locale files. Let trusted builds generate catalogue and README data instead of putting it in a contribution PR.
- **Technical checks are not approval.** No automatic merge. A maintainer other than the submitter must review the exact proposed revision before merging. A later edit requires re-review.
- **Content gate.** No unlawful material, explicit sexual content, violent or graphic material, instructions that facilitate harm, hatred, harassment, scams, or personal information. No unclear rights, hidden links or unsafe instructions. Artwork, answers, metadata and translations are all in scope.
- **Print and language gate.** Check every finished PDF, not just titles or source snippets. Compare the activities, steps and answers across editions, verify right-to-left layout, clear grayscale, A4, safe print margins, local dependencies and actual download size. Verify source and output alignment.
- **技术通过不等于审核通过。** 不自动合并；由非投稿人的维护者审查同一修订版本。修改后重新审核。
- **内容与印刷审核。** 违法、色情露骨、暴力血腥、助长伤害、仇恨、骚扰、欺诈、泄露个人信息、版权不清或藏匿有害链接的内容不收录。逐语种看最终 PDF、图案、步骤与答案；检查阿语方向、A4 黑白、边距和下载大小。
- **Report a concern / 举报。** Use GitHub’s private reporting tools for sensitive incidents; for ordinary corrections, list the work ID and issue without copying unsafe or personal material.

---

## Easiest Ways to Contribute / 最简单的两种参与方式

### Option A: Add a New Language Translation (2 minutes!)
1. Pick any multilingual item under `printables/<category>/<slug>/translations/`.
2. Copy `en.json` to `<your-lang-code>.json` (e.g., `ha.json` Hausa, `am.json` Amharic, `hi.json` Hindi, `id.json` Indonesian, `vi.json` Vietnamese, `ur.json` Urdu).
3. Translate the text values cleanly and open a Pull Request! Keep translated content as a proposal until a maintainer reviews the rendered edition.

### Option B: Submit a Brand-New Static A4 Printable
Create `printables/<category>/<your-slug>/`:
- `meta.json` (required fields: `id`, `category`, `title_en`, `title_zh`, `summary_en`, `summary_zh`, `languages`, `pages`, `orientation`, `print_mode`, `tools_needed`, `ink_friendly`, `license`, `tags`, `created_at`, `instructions_en`, `instructions_zh`)
- `source.html` (standalone offline HTML + inline SVG with `@page { size: 210mm 297mm; margin: 0; }` or `297mm 210mm`)

Build & verify locally from sources you wrote or trust:
```bash
python3 scripts/build.py <your-slug>
```
