# Awesome-A4 release intake / 内容认领台账

**用一张纸，把知识和快乐分享给更多人。** 作品打印后，应能在没网、没电的地方独立使用。

## Two lanes, one release gate / 投稿与出版分开

**Discovery lane / 收集。** [Suggest an activity in one language](https://github.com/Linghui/awesome-A4/issues/new?template=a4-content-suggestion.md). Describe who would use it and what they would do; give a public source URL or say it is original. Licence evidence is welcome, not a condition of making a suggestion. Do not upload third-party source content without permission or disclose private information. Duplicate issues can be linked to the same work. Issues are the intake inbox, not publishable files.

**Production lane / 整理、翻译与出版。** The editorial team owns the handoff after submission, even if the contributor can only provide the original language:

| Stage / 阶段 | Exit check / 完成标准 |
| --- | --- |
| Collected / 已收集 | Title, original language, practical use, source or original-work note. No PDF or translation needed. |
| Reviewed / 已审核 | Check exact redistribution/adaptation rights, safety and privacy, and compare the source and purpose against existing works and claims. Missing rights or unclear provenance stays pending; unsafe material is rejected. |
| Normalized / 已整理 | Claim the work, build the canonical A4 master with an editable layout, tools, materials, rules, answer key if applicable and source/attribution. Keep drafts outside `printables/`. |
| Localized / 已本地化 | Produce actual editions with translated instructions, labels, examples and answers in English, Simplified Chinese, French, Spanish, Kiswahili, Brazilian Portuguese and Arabic; see [language milestones](../LANGUAGE-ROADMAP.md) for expansion and backfill. |
| Independently checked / 已独立验收 | A reviewer other than the submitter checks that each rendered edition works offline, is faithful, legible, print-safe and within the download budget. Check Arabic RTL and that the metadata matches the files. |
| Released / 已发布 | Put approved work in `printables/`, update claims, verify Pages deployment for the batch of five. Count the work once. |

Ideas and in-progress editions stay in the issue or editorial queue, never in the built catalogue, sitemap or public release count. Only add a new language to catalogue-wide parity claims after verifying and backfilling its actual editions against the applicable milestone. Unknown rights are not a licence; publication must preserve the upstream terms.

贡献者只负责提供好线索，编辑团队负责核权、查重、A4 规范化、各语种翻译与独立验收。未完成的作品不进目录、不进站点地图，也不计入数量。

## Claim before making / 先认领，再做

1. Fetch latest `main`; search the catalogue, `BACKLOG.md`, all `intake/claims/`, and open content PRs. Compare how the work is used, not just its name. Claim a bounded collection/category range or a specific work; do not duplicate another contributor's active scope. Coordinate unpublished local work through the same registry.
2. Add one file `intake/claims/<work_id>.json` per candidate using a stable lowercase work ID, a shared English semantic `concept` key, public contributor handle and a use-case description:
   `{"work_id":"sample-id","concept":"distinct-learning-goal","owner":"public-handle","description":"What this makes or teaches","status":"claimed","source_ids":[],"item_urls":[],"fingerprints":[]}`
3. For an adaptation record the exact source item ID (`provider:item-id`) and canonical **item** URL. Keep shared inspiration/teaching index URLs in citations, not identity fields. Add SHA-256 of the normalized artwork or core content independent of translation when available. For a retired claim without published content, remove the file by review. For a release retain it as `published` in the same commit as the printable.
4. Run `python3 scripts/check_content_intake.py`; check again from latest `main` before non-force publication. New content should change a claim to published so other agents can see what's in flight. The build rejects equal IDs, source keys, normalized item URLs, exact supplied content hashes, and concept keys. It does not detect every similar idea or unreported private draft; a person or publishing agent must review near matches. IDs/source keys must be coordinated across forks before merging.
5. Release every **five QA-ready distinct works**, not at the top of the hour. Do not count translations, individual cards from a deck, random re-rolls, relayouts, links or unreviewed candidates. Five is a release batch, not a reason to postpone discovery; merge one batch atomically and let Pages verify it.
6. **PR diff budget (`≤ 120,000` diff chars/bytes — under GitHub & Sourcery's 150,000 limit)**: Commit **only hand-authored source files** in PRs (`meta.json`, `render.py` / `template.html` / static `source.html`, `translations/*.json`, `sources.md`, `intake/claims/*.json`). Omit generated `catalog.json`, `docs/catalog.json`, `docs/data.js`, `README*.md`, and `printables/*/*/editions/**` from PR diffs; if a 5-work batch still exceeds 120,000 chars, split into 1–2 works per PR.

## First edition target / 首版冲刺

7-day target starting 7 December 2026 (UTC+08): **5,000+ distinct printable works**. At the 12-work baseline, exceeding 5,000 requires about 713 verified additions/day. Drafts, repeat templates and rights-unverified records count zero. Publish actual totals even if below target; work count and per-language coverage are separate.

- Prefer curated runs across openly reusable domains plus original, reusable workbook families whose items differ materially. Verify each record's right to redistribute and adapt, provenance, use, black-and-white printability and real A4 output. Collection size is not a count of eligible works. Suggested discovery pools, not blanket licences: [Smithsonian CC0 Open Access](https://www.si.edu/openaccess/devtools) and [National Gallery of Art Open Access](https://www.nga.gov/artworks/free-images-and-open-access).
- The current full-catalog build renders every locale. A 5,000-work collection with even the existing 7 editions needs 35,000 PDFs. Before scaling volume, design changed-work/locale builds and caching, shard lightweight locale indexes, and measure transport and Pages deployment size. If needed, evaluate separately hosted downloadable assets before promising capacity. [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits). Existing repository automation does not itself do uninterrupted research.

## Low-connectivity acceptance / 低流量验收

- Default to true vector drawings, grayscale, sparse fills, subset fonts for the selected language, and no fetched fonts, background assets or tracking in the printable. Keep text searchable and exact-size rulers/fold lines intact. Do not turn pages into images just to squeeze bytes.
- Target **≤150 KiB** for a simple one-page PDF, **≤500 KiB** for a typical multi-page kit, and **≤40 KiB** per gallery preview. Prefer clean vector geometry and cropped/downsampled photos where necessary. If an exceptional work exceeds budget, document the reason and offer a smaller edition where feasible; never mislabel a larger original as lightweight.
- Show the actual edition size before download; only download on request. Preserve the text-only catalogue for slow connections. Measure bytes for each requested locale, review both 100% grayscale print and on-screen legibility, and measure a cold first visit on a constrained connection.
- SEO/GEO: lead with what the work lets people do offline and how many sheets/tools it requires. Index only real localized versions, never copy/fallback pages, and make print specs, source and licence readable without JS.

[Open work packets / 下一批协作选题](NEXT-BATCHES.md)
