#!/usr/bin/env python3
"""Render editable, standalone, monochrome A4 sources from translation JSON."""
import html, json
from pathlib import Path
R = Path(__file__).resolve().parent
ICONS = [
 '<path d="M6 31h24v5H6Q2 36 2 33.5T6 31Zm24 0H43v5H30m2-5v-6m4 6v-6m4 6v-6m6-13v9m-4-4.5h8M24 15v6m-3-3h6"/>',
 '<path d="M3 27a23 23 0 0 1 46 0q-6-5-12 0-6-5-11 0-6-5-12 0-6-5-11 0Zm23-22v3m0 19v15q0 5 5 5 4 0 4-4"/><path d="M15 25q2-14 11-17 9 3 11 17"/>',
 '<path d="M29 12H7v32h29V30M13 20h10m-10 8h8m-8 8h15"/><path d="m24 29 2-7L42 6l5 5-16 16-7 2Zm14-19 5 5"/>',
 '<path d="M5 16q11-4 21 4 12-8 22-4v25q-13-2-22 4-10-6-21-4V16Zm21 4v24M34 13q2-8 9-8m-3-4 4 4-4 3M31 24q7-5 12-4"/>',
 '<circle cx="34" cy="21" r="15"/><path d="M25 19q2-6 8-7M14 31 4 47m3-17h5m-8-8h5"/><circle cx="11" cy="11" r="3"/>',
 '<path d="M6 25h40q0 18-20 18T6 25Zm8 18h24m-4-18 9-15q2-4-1-6-4-2-6 2l-9 19m-12-6q-4-4 0-8t0-7m8 15q-4-4 0-8"/>',
]
CSS = '''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:11pt/1.32 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;height:297mm;padding:10mm 11mm;margin:auto}.over{font-size:11pt;font-weight:bold;letter-spacing:.04em}h1{margin:2mm 0 .8mm;font-size:24pt;line-height:1.07}p{margin:0}.summary{font-size:12pt;margin-bottom:3mm}.rules{border-block:1px solid #555;padding:2mm 0}.rules p+p{margin-top:1.5mm}.example{margin-top:2mm;font-size:10.5pt}.cards{display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(3,51mm);margin-top:4mm;border-top:1px dashed #626262;border-inline-start:1px dashed #626262}article{position:relative;border-bottom:1px dashed #626262;border-inline-end:1px dashed #626262;padding:2mm;text-align:center;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:1.5mm}svg{width:26mm;height:26mm;fill:none;stroke:#252525;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}.num{position:absolute;inset-block-start:3mm;inset-inline-start:4mm;font-size:9pt}.caption{font-weight:bold;font-size:14pt;line-height:1.15}footer{margin-top:3mm;font-size:9.5pt;line-height:1.27}footer b{font-size:9pt;white-space:nowrap}html[dir=rtl] body{font-family:"DejaVu Sans","Noto Sans Arabic",sans-serif}[dir=rtl] h1{line-height:1.28}'''
def esc(s): return html.escape(s,quote=True)
for path in sorted((R/'translations').glob('*.json')):
    lang=path.stem; d=json.loads(path.read_text()); rtl=lang=='ar'
    cards=''.join(f'<article><span class="num">{chr(0x660+i) if rtl else i}</span><svg viewBox="0 0 52 52" aria-hidden="true">{icon}</svg><div class="caption">{esc(label)}</div></article>' for i,(icon,label) in enumerate(zip(ICONS,d['actions']),1))
    out=R/'editions'/lang
    out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{ 'pt-BR' if lang=='pt' else 'zh-Hans' if lang=='zh' else lang}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{esc(d['title'])}</title><style>{CSS}</style><main><header><div class="over">{esc(d['flow'])}</div><h1>{esc(d['title'])}</h1><p class="summary">{esc(d['summary'])}</p></header><section class="rules"><p>{esc(d['rule1'])}</p><p>{esc(d['rule2'])}</p></section><p class="example">{esc(d['example'])}</p><section class="cards">{cards}</section><footer>{esc(d['footer'])} <b dir="ltr">A4 · CC0 1.0</b></footer></main></html>\n''')
