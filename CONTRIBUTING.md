# Contributing & Pull Request Rules / PR 贡献与合并规范

Welcome to **awesome-A4**. A useful idea in **one language** is enough to contribute. People and AI agents can [suggest an A4 activity](https://github.com/Linghui/awesome-A4/issues/new?template=a4-content-suggestion.md) without drawing a layout, making a PDF, or translating it.

欢迎来到 **awesome-A4**。个人和 AI 都可以[用一种语言投稿](https://github.com/Linghui/awesome-A4/issues/new?template=a4-content-suggestion.md)：写清玩法和用途，附公开来源或注明原创即可。不用排版，不用做 PDF，也不用翻译。

---

## Mandatory PR Quality Gates / PR 强制审查标准

Pull requests are screened for technical issues by **PR Guardian** (`.github/workflows/pr-guardian.yml`). A PR proposing publication must satisfy **all 6 rules**. These are not entry requirements for suggesting an idea:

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

Suggestions go into the intake queue, not the catalogue. An idea can arrive without confirmed licensing; no source text, artwork, or PDF may be copied into an edition until publication and adaptation rights are verified. Give item-level creator, source, licence and attribution for all assets before release. Disclose AI assistance where applicable.

建议先进入待处理队列，不直接上架。投稿时可以不知道许可，但核实转载与改编权之前，不会复制原文、插图或 PDF。发布前逐项确认作者、来源、许可与署名；有 AI 协助请注明。

- **Keep each review small.** Limit the raw diff to 120,000 characters and UTF-8 bytes. Use shared layouts and compact locale files. Let trusted builds generate catalogue and README data instead of putting it in a contribution PR.
- **Technical checks are not approval.** No automatic merge. A maintainer other than the submitter must review the exact proposed revision before merging. A later edit requires re-review.
- **Content gate.** No unlawful material, explicit sexual content, violent or graphic material, instructions that facilitate harm, hatred, harassment, scams, or personal information. No unclear rights, hidden links or unsafe instructions. Artwork, answers, metadata and translations are all in scope.
- **Print and language gate.** Check every finished PDF, not just titles or source snippets. Compare the activities, steps and answers across editions, verify right-to-left layout, clear grayscale, A4, safe print margins, local dependencies and actual download size. Verify source and output alignment.
- **技术通过不等于审核通过。** 不自动合并；由非投稿人的维护者审查同一修订版本。修改后重新审核。
- **内容与印刷审核。** 违法、色情露骨、暴力血腥、助长伤害、仇恨、骚扰、欺诈、泄露个人信息、版权不清或藏匿有害链接的内容不收录。逐语种看最终 PDF、图案、步骤与答案；检查阿语方向、A4 黑白、边距和下载大小。
- **Report a concern / 举报。** Use GitHub’s private reporting tools for sensitive incidents; for ordinary corrections, list the work ID and issue without copying unsafe or personal material.

---

## How to contribute / 怎么参与

1. **Suggest an idea / 提供线索。** [Open a one-language suggestion](https://github.com/Linghui/awesome-A4/issues/new?template=a4-content-suggestion.md) with a title, original language, activity, and source link or original-work note. A licence link helps but isn't required to suggest something. The issue is public: no personal details, private URLs, or unlicensed attachments.
2. **Help with one production step / 协助一个环节。** If you can source-check, test-print, edit a layout, or review one language, that's useful too. Coordinate with the maintainer in the relevant work item before duplicating effort. A proposed translation stays in review until the full edition is checked.
3. **Editorial team / 编辑团队。** Triage ideas for rights, safety and duplicates; prepare one normalized A4 master; localize it into each supported edition; obtain independent print and language review; then publish in batches of five. Outstanding ideas and language drafts do not appear in the catalogue or count towards the target. See [the production stages](intake/README.md#two-lanes-one-release-gate--投稿与出版分开).

### Publishable source format / 已验收作品的源文件格式

Create `printables/<category>/<your-slug>/`:
- `meta.json` (required fields: `id`, `category`, `title_en`, `title_zh`, `summary_en`, `summary_zh`, `languages`, `pages`, `orientation`, `print_mode`, `tools_needed`, `ink_friendly`, `license`, `tags`, `created_at`, `instructions_en`, `instructions_zh`)
- `source.html` (standalone offline HTML + inline SVG with `@page { size: 210mm 297mm; margin: 0; }` or `297mm 210mm`)

Build & verify locally from sources you wrote or trust:
```bash
python3 scripts/build.py <your-slug>
```
