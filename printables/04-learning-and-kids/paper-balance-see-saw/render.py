#!/usr/bin/env python3
"""Render the single A4 master as self-contained localized HTML."""
from html import escape as esc
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
LANGS = ('en', 'zh', 'es', 'fr', 'sw', 'pt', 'ar')
CSS = """
@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;color:#181818;background:white}
main{width:210mm;min-height:297mm;padding:11mm 12mm 10mm;font:11pt/1.25 "Noto Sans","Noto Sans CJK SC",sans-serif}
[lang=ar] main{font:13pt/1.15 "Noto Naskh Arabic","Noto Sans Arabic",sans-serif}
h1{font-size:23pt;line-height:1.12;margin:0 0 2mm}h2{font-size:12pt;margin:0 0 1.2mm}
p{margin:0 0 2mm}.muted{font-size:.88em}
ol{margin:0 0 2.5mm;padding-inline-start:5mm}li{padding-inline-start:1mm;margin-bottom:1.2mm}
.parts{border-top:.7pt solid #444;border-bottom:.7pt solid #444;padding:2.2mm 0;margin:2mm 0 3mm}
.parts p{margin:0}.parts svg{display:block;margin:1mm auto}
table{width:100%;table-layout:fixed;border-collapse:collapse;text-align:start;margin:2mm 0}
th,td{text-align:start;border:.65pt solid #444;padding:1.3mm 1.9mm;overflow-wrap:break-word}
th:nth-child(3),td:nth-child(3){width:36%}.axis{direction:ltr}.blank{height:7mm}
[lang=ar] table{direction:ltr}[lang=ar] th,[lang=ar] td{direction:rtl;text-align:right}
footer{margin-top:2.3mm;border-top:.65pt solid #666;padding-top:1.8mm;font-size:.85em}footer p{margin:0}
"""

def svg(w, height, strokes, labels=''):
    return f'<svg aria-hidden="true" dir="ltr" xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{height}mm" viewBox="0 0 {w} {height}"><g fill="none" stroke="#202020" stroke-width=".27">{strokes}</g><g fill="#202020" font-family="Noto Sans,sans-serif" font-size="2.7" text-anchor="middle">{labels}</g></svg>'

def parts(t):
    beam = '<rect x="1" y="1" width="160" height="26"/><path d="M1 5H161M1 23H161" stroke-dasharray="1.4 1"/>'
    beam += '<path d="M81 5v18" stroke-dasharray=".7 .8"/><path d="M79 4l2 1 2-1m-4 20 2-1 2 1"/>'
    beam += ''.join(f'<circle cx="{x}" cy="14" r="8.5"/><path d="M{x-1} 14h2m-1-1v2" stroke-width=".19"/>' for x in (41,61,101,121))
    marks = ''.join(f'<text x="{x}" y="25.9">{n}</text>' for x,n in ((41,40),(61,20),(81,0),(101,20),(121,40)))
    strip = '<rect x="1" y="1" width="75" height="32"/><path d="M21 1v32M41 1v32M61 1v32" stroke-dasharray="1.4 1"/>'
    strip += ''.join(f'<path d="M{x} 2l{e} 4m-{e} 2 {e} 4m-{e} 2 {e} 4" stroke-width=".17"/>' for x,e in [(62,4),(67,4),(72,3)])
    strip += ''.join(f'<circle cx="{x}" cy="{y}" r="8.5"/>' for x in (91,111) for y in (10,29))
    strip += '<path d="M146 21h19l-9.5-16.45zM142 4h27" stroke-width=".42"/><path d="M155.5 1v3m-1.4-1.4 1.4 1.4 1.4-1.4" stroke-width=".23"/>'
    labels = ''.join(f'<text x="{x}" y="30">{n}</text>' for x,n in ((11,'1'),(31,'2'),(51,'3'),(69,'↔'),(112,'4 ×')))
    return f'<section class="parts"><p><b>{t["beam"]}</b> · {t["marks"]}</p>{svg(162,28,beam,marks)}<p><b>{t["support"]}</b> · {t["disks"]}</p>{svg(170,38,strip,labels)}</section>'

def page(lang, raw):
    t = {k:esc(v) for k,v in raw.items()}
    steps=''.join(f'<li>{t[f"s{i}"]}</li>' for i in range(1,5))
    rows = ''.join(f'<tr><td><bdi dir="ltr">{a}</bdi></td><td><bdi dir="ltr">{b}</bdi></td><td class="blank"></td></tr>' for a,b in [('1 × 20','1 × 20'),('2 × 20','1 × 40'),('1 × 20','1 × 40')])
    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']} | AwesomeA4</title><style>{CSS}</style>
<main><h1>{t['title']}</h1><p>{t['summary']}</p><p class="muted">{t['instructions']}</p>
<h2>{t['make']}</h2><ol>{steps}</ol>
{parts(t)}
<h2>{t['test']}</h2><p>{t['place']}</p>
<table><thead><tr><th>{t['left']}</th><th>{t['right']}</th><th>{t['result']}</th></tr></thead><tbody>{rows}</tbody></table>
<p><b>{t['check']}</b> {t['answer']}</p>
<footer><p>{t['note']}</p><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""

def main():
    data = {}
    for lang in LANGS:
        data[lang] = json.loads((ROOT/'translations'/f'{lang}.json').read_text())
        out = ROOT/'editions'/lang
        out.mkdir(parents=True, exist_ok=True)
        (out/'source.html').write_text(page(lang,data[lang]),encoding='utf-8')
    fields = ('title','summary','instructions')
    meta = dict(id=ROOT.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',
                print_mode='single-sided',tools_needed=['scissors','tape','pencil'],ink_friendly=True,
                created_at='2026-12-07',tags=['forces','levers','cut-and-fold','science'],languages=list(LANGS),
                i18n={l:{k:t[k] for k in fields} for l,t in data.items()})
    meta.update({f'{k}_{l}':data[l][k] for l in ('en','zh') for k in fields})
    (ROOT/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')

if __name__ == '__main__':
    main()
