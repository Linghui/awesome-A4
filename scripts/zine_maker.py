#!/usr/bin/env python3
"""
Multilingual 1-Sheet A4 Landscape 8-Page Pocket Zine Generator for awesome-A4.

Mathematically verified imposition (single-sided A4 landscape, 297 x 210 mm):
  Top row (rotated 180 deg):  [ Page 7 ] | [ Page 6 ] | [ Page 5 ] | [ Page 4 ]
  Bottom row (upright 0 deg): [ Page 8 ] | [ Page 1 ] | [ Page 2 ] | [ Page 3 ]
"""

import html
from typing import Dict

LANG_HTML_CODES = {
    "en": "en",
    "zh": "zh-CN",
    "fr": "fr",
    "sw": "sw",
    "es": "es",
    "pt": "pt",
    "ar": "ar",
}

FOLD_LABELS = {
    "en": ("1. Fold in 8ths", "2. Cut center slit", "3. Push into +", "4. Fold flat!", "HOW TO FOLD (1 SHEET -> 8 PAGES)", "CUT HERE ONLY"),
    "zh": ("1. 折出8等分", "2. 对折剪中缝", "3. 纵向推成十字", "4. 压平即成书", "一张 A4 折成 8 页小书", "仅剪开此线段"),
    "fr": ("1. Plier en 8", "2. Couper le centre", "3. Former un +", "4. Plier en livre", "PLIER 1 FEUILLE A4 EN 8 PAGES", "COUPER ICI SEULEMENT"),
    "sw": ("1. Kunja mara 8", "2. Kata katikati", "3. Sukuma kuwa +", "4. Kunja kitabu", "JINSI YA KUKUNJA KITABU (KURASA 8)", "KATA HAPA PEKEE"),
    "es": ("1. Doblar en 8", "2. Cortar el centro", "3. Empujar en +", "4. Doblar libro", "DOBLAR 1 HOJA A4 EN 8 PÁGINAS", "CORTAR SOLO AQUÍ"),
}


def render_zine_html(spec: Dict, lang: str = "en") -> str:
    pages_by_num = {int(p["num"]): p for p in spec["pages"]}
    f1, f2, f3, f4, fold_title, cut_label = spec.get("fold_labels") or FOLD_LABELS.get(lang, FOLD_LABELS["en"])
    html_lang = LANG_HTML_CODES.get(lang, lang)
    is_cjk = lang in ("zh", "ja", "ko")

    def render_cover() -> str:
        sub_line = (
            f'<div class="cover-title-sub">{html.escape(spec["cover_title_sub"])}</div>'
            if spec.get("cover_title_sub")
            else ""
        )
        return f"""
        <div class="panel-inner cover-panel">
          <div class="cover-frame">
            <div class="cover-eyebrow">{html.escape(spec["cover_eyebrow"])}</div>
            <div class="cover-ornament">{spec.get("cover_svg", "")}</div>
            <div>
              <h1 class="cover-title {'cjk' if is_cjk else ''}">{html.escape(spec["cover_title"])}</h1>
              {sub_line}
            </div>
            <div class="cover-rule"></div>
            <p class="cover-subtitle">{html.escape(spec["cover_subtitle"])}</p>
            <div class="cover-footer">
              <span>{html.escape(spec["cover_author"])}</span>
              <span class="badge">{html.escape(spec["cover_badge"])}</span>
            </div>
          </div>
        </div>
        """

    def render_inner_page(num: int) -> str:
        p = pages_by_num[num]
        sub_html = (
            f'<div class="story-subtitle">{html.escape(p["subtitle"])}</div>'
            if p.get("subtitle")
            else ""
        )
        moral_html = (
            f'<div class="page-moral">{p["moral"]}</div>' if p.get("moral") else ""
        )
        return f"""
        <div class="panel-inner story-panel">
          <div class="page-head">
            <span class="page-kicker">{html.escape(p.get("kicker", ""))}</span>
            <span class="page-num">{num}</span>
          </div>
          <h2 class="story-title {'cjk' if is_cjk else ''}">{html.escape(p["title"])}</h2>
          {sub_html}
          <div class="story-body">{p["body_html"]}</div>
          {moral_html}
        </div>
        """

    def render_back_cover() -> str:
        return f"""
        <div class="panel-inner back-panel">
          <div class="back-top">
            <div class="back-brand">AWESOME-A4 · {html.escape(spec.get("back_label", "POCKET ZINE"))} ({lang.upper()})</div>
            <p class="back-note">{html.escape(spec["back_note"])}</p>
          </div>
          <div class="fold-guide-box">
            <div class="fold-guide-title">✂ {html.escape(fold_title)}</div>
            <svg viewBox="0 0 210 64" class="fold-svg" xmlns="http://www.w3.org/2000/svg">
              <g transform="translate(2,3)">
                <rect x="0" y="5" width="42" height="30" fill="none" stroke="#111" stroke-width="1.2"/>
                <line x1="0" y1="20" x2="42" y2="20" stroke="#666" stroke-width="0.9" stroke-dasharray="2.5,2"/>
                <line x1="10.5" y1="5" x2="10.5" y2="35" stroke="#666" stroke-width="0.9" stroke-dasharray="2.5,2"/>
                <line x1="21" y1="5" x2="21" y2="35" stroke="#666" stroke-width="0.9" stroke-dasharray="2.5,2"/>
                <line x1="31.5" y1="5" x2="31.5" y2="35" stroke="#666" stroke-width="0.9" stroke-dasharray="2.5,2"/>
                <text x="21" y="48" text-anchor="middle" font-size="5.8" fill="#111" font-weight="700">{html.escape(f1)}</text>
              </g>
              <text x="48" y="23" font-size="8.5" fill="#444">→</text>
              <g transform="translate(56,3)">
                <rect x="6" y="5" width="28" height="30" fill="none" stroke="#111" stroke-width="1.2"/>
                <line x1="6" y1="20" x2="20" y2="20" stroke="#111" stroke-width="1.8"/>
                <circle cx="20" cy="20" r="1.5" fill="#111"/>
                <text x="0" y="22.5" font-size="6.8" fill="#111">✂</text>
                <text x="20" y="48" text-anchor="middle" font-size="5.8" fill="#111" font-weight="700">{html.escape(f2)}</text>
              </g>
              <text x="98" y="23" font-size="8.5" fill="#444">→</text>
              <g transform="translate(107,3)">
                <polygon points="4,20 21,11 38,20 21,29" fill="none" stroke="#111" stroke-width="1.2"/>
                <line x1="4" y1="20" x2="11" y2="20" stroke="#111" stroke-width="1.2"/>
                <line x1="31" y1="20" x2="38" y2="20" stroke="#111" stroke-width="1.2"/>
                <text x="21" y="48" text-anchor="middle" font-size="5.8" fill="#111" font-weight="700">{html.escape(f3)}</text>
              </g>
              <text x="154" y="23" font-size="8.5" fill="#444">→</text>
              <g transform="translate(163,3)">
                <rect x="8" y="5" width="22" height="30" fill="#fff" stroke="#111" stroke-width="1.3"/>
                <line x1="12" y1="5" x2="12" y2="35" stroke="#555" stroke-width="0.8"/>
                <rect x="15" y="12" width="11" height="2" fill="#111"/>
                <rect x="15" y="17" width="9" height="1.2" fill="#777"/>
                <text x="19" y="48" text-anchor="middle" font-size="5.8" fill="#111" font-weight="700">{html.escape(f4)}</text>
              </g>
            </svg>
          </div>
          <div class="back-license">
            <div>{html.escape(spec["license_line"])}</div>
            <div class="back-url">github.com/Linghui/awesome-A4</div>
          </div>
        </div>
        """

    t1 = render_inner_page(7)
    t2 = render_inner_page(6)
    t3 = render_inner_page(5)
    t4 = render_inner_page(4)
    b1 = render_back_cover()
    b2 = render_cover()
    b3 = render_inner_page(2)
    b4 = render_inner_page(3)

    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="UTF-8">
<title>{html.escape(spec["doc_title"])}</title>
<style>
  @page {{
    size: 297mm 210mm;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  html, body {{
    width: 297mm;
    height: 210mm;
    background: #fff;
    color: #111;
    font-family: "Noto Sans CJK SC", "PingFang SC", "Hiragino Sans GB", "Noto Sans", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
    overflow: hidden;
  }}
  .sheet {{
    position: relative;
    width: 297mm;
    height: 210mm;
    display: grid;
    grid-template-columns: repeat(4, 74.25mm);
    grid-template-rows: repeat(2, 105mm);
  }}
  .panel {{
    width: 74.25mm;
    height: 105mm;
    position: relative;
    overflow: hidden;
  }}
  .panel.rotated {{
    transform: rotate(180deg);
  }}
  .panel-inner {{
    width: 100%;
    height: 100%;
    padding: 6.8mm 6mm 6.2mm 6mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .guides-overlay {{
    position: absolute;
    inset: 0;
    pointer-events: none;
    z-index: 20;
  }}
  .cover-panel {{
    padding: 5.5mm;
  }}
  .cover-frame {{
    width: 100%;
    height: 100%;
    border: 1.4pt solid #111;
    outline: 0.5pt solid #111;
    outline-offset: -2.2mm;
    padding: 5.5mm 4.5mm 4.5mm 4.5mm;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    text-align: center;
  }}
  .cover-eyebrow {{
    font-size: 6pt;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #444;
    font-weight: 700;
  }}
  .cover-ornament {{
    width: 26mm;
    height: 24mm;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .cover-title {{
    font-family: Georgia, "Times New Roman", "Noto Serif CJK SC", "Songti SC", serif;
    font-size: 14.5pt;
    line-height: 1.22;
    font-weight: 700;
    color: #000;
  }}
  .cover-title.cjk {{
    font-size: 16pt;
    letter-spacing: 0.06em;
  }}
  .cover-title-sub {{
    font-family: Georgia, serif;
    font-size: 8.2pt;
    font-style: italic;
    color: #444;
    margin-top: 1mm;
  }}
  .cover-rule {{
    width: 22mm;
    height: 0.7pt;
    background: #111;
  }}
  .cover-subtitle {{
    font-size: 6.9pt;
    line-height: 1.45;
    color: #333;
    max-width: 53mm;
  }}
  .cover-footer {{
    width: 100%;
    border-top: 0.5pt solid #bbb;
    padding-top: 2mm;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 5.8pt;
    color: #444;
  }}
  .badge {{
    border: 0.6pt solid #111;
    padding: 0.4mm 1.5mm;
    font-weight: 700;
    font-size: 5.5pt;
    letter-spacing: 0.06em;
  }}
  .story-panel {{
    justify-content: flex-start;
  }}
  .page-head {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    border-bottom: 0.7pt solid #222;
    padding-bottom: 1.2mm;
    margin-bottom: 2.2mm;
  }}
  .page-kicker {{
    font-size: 5.6pt;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #555;
    font-weight: 700;
  }}
  .page-num {{
    font-family: Georgia, serif;
    font-size: 7.5pt;
    font-weight: 700;
    color: #111;
  }}
  .story-title {{
    font-family: Georgia, "Times New Roman", "Noto Serif CJK SC", "Songti SC", serif;
    font-size: 10pt;
    line-height: 1.25;
    font-weight: 700;
    color: #000;
    margin-bottom: 1.6mm;
  }}
  .story-title.cjk {{
    font-size: 11pt;
  }}
  .story-subtitle {{
    font-family: Georgia, serif;
    font-size: 7pt;
    font-style: italic;
    color: #555;
    margin-top: -1mm;
    margin-bottom: 2mm;
  }}
  .story-body {{
    flex: 1;
    font-size: 7.3pt;
    line-height: 1.52;
    color: #1a1a1a;
  }}
  .story-body p {{
    margin-bottom: 2.1mm;
  }}
  .story-body .poem-zh {{
    font-family: "Noto Serif CJK SC", "Songti SC", "STSong", Georgia, serif;
    font-size: 9.6pt;
    line-height: 1.85;
    letter-spacing: 0.1em;
    text-align: center;
    margin: 2.2mm 0 2.8mm 0;
    color: #000;
  }}
  .story-body .poem-verse {{
    font-family: Georgia, serif;
    font-size: 7.5pt;
    line-height: 1.65;
    font-style: italic;
    color: #222;
    border-left: 1.2pt solid #444;
    padding-left: 2.8mm;
    margin: 2.2mm 0;
  }}
  .story-body .poem-note {{
    font-size: 6.5pt;
    line-height: 1.48;
    color: #444;
    margin-top: 2.2mm;
  }}
  .page-moral {{
    margin-top: auto;
    padding-top: 1.8mm;
    border-top: 0.6pt dashed #888;
    font-size: 6.8pt;
    line-height: 1.4;
    color: #111;
    font-weight: 700;
  }}
  .back-panel {{
    padding: 6.2mm 5.5mm;
  }}
  .back-brand {{
    font-size: 6.2pt;
    font-weight: 700;
    letter-spacing: 0.12em;
    border-bottom: 0.8pt solid #111;
    padding-bottom: 1.2mm;
    margin-bottom: 2.2mm;
  }}
  .back-note {{
    font-size: 6.9pt;
    line-height: 1.5;
    color: #222;
  }}
  .fold-guide-box {{
    border: 0.7pt solid #444;
    padding: 2.2mm 2mm 1.5mm 2mm;
    background: #fafafa;
  }}
  .fold-guide-title {{
    font-size: 5.5pt;
    font-weight: 700;
    letter-spacing: 0.03em;
    text-align: center;
    margin-bottom: 1mm;
    color: #111;
  }}
  .fold-svg {{
    width: 100%;
    height: auto;
    display: block;
  }}
  .back-license {{
    border-top: 0.5pt solid #bbb;
    padding-top: 1.8mm;
    font-size: 5.5pt;
    line-height: 1.4;
    color: #555;
    text-align: center;
  }}
  .back-url {{
    font-family: Menlo, Consolas, monospace;
    font-size: 5.8pt;
    color: #111;
    margin-top: 0.5mm;
  }}
</style>
</head>
<body>
  <div class="sheet">
    <div class="panel rotated">{t1}</div>
    <div class="panel rotated">{t2}</div>
    <div class="panel rotated">{t3}</div>
    <div class="panel rotated">{t4}</div>

    <div class="panel">{b1}</div>
    <div class="panel">{b2}</div>
    <div class="panel">{b3}</div>
    <div class="panel">{b4}</div>

    <svg class="guides-overlay" viewBox="0 0 297 210" xmlns="http://www.w3.org/2000/svg">
      <line x1="74.25" y1="0" x2="74.25" y2="210" stroke="#cccccc" stroke-width="0.28" stroke-dasharray="2.5,2.5"/>
      <line x1="148.5" y1="0" x2="148.5" y2="210" stroke="#cccccc" stroke-width="0.28" stroke-dasharray="2.5,2.5"/>
      <line x1="222.75" y1="0" x2="222.75" y2="210" stroke="#cccccc" stroke-width="0.28" stroke-dasharray="2.5,2.5"/>
      <line x1="0" y1="105" x2="74.25" y2="105" stroke="#cccccc" stroke-width="0.28" stroke-dasharray="2.5,2.5"/>
      <line x1="222.75" y1="105" x2="297" y2="105" stroke="#cccccc" stroke-width="0.28" stroke-dasharray="2.5,2.5"/>
      <line x1="74.25" y1="105" x2="222.75" y2="105" stroke="#111" stroke-width="0.65" stroke-dasharray="4,2"/>
      <circle cx="74.25" cy="105" r="1.2" fill="#111"/>
      <circle cx="222.75" cy="105" r="1.2" fill="#111"/>
      <rect x="118" y="102.2" width="61" height="5.6" rx="1.2" fill="#fff" stroke="#111" stroke-width="0.35"/>
      <text x="148.5" y="106.1" text-anchor="middle" font-size="3.1" font-weight="700" fill="#111" font-family="sans-serif">✂ {html.escape(cut_label)} ✂</text>
    </svg>
  </div>
</body>
</html>
"""
