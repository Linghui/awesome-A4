#!/usr/bin/env python3
"""Render the localized A4 worksheet using only local source files."""
from pathlib import Path
from html import escape
import json

root = Path(__file__).resolve().parent
langs = 'en zh es fr sw pt ar'.split()
keys = 'title kicker intro notice notice_text share share_text q1 p1 q2 p2 q3 p3 answers answers_text summary print'.split()
css = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;padding:12mm 14mm 10mm;font-family:"Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif;font-size:11pt;line-height:1.42;color:#161616}
h1{font-size:25pt;line-height:1.12;margin:1mm 0 2mm}
h2{font-size:12pt;line-height:1.3;margin:0 0 1.5mm}
p{margin:0}
header{margin-block-end:4mm}
.kicker,footer{font-size:8.5pt;letter-spacing:.03em;color:#444}
[dir=rtl] .kicker{letter-spacing:0}
.message,.answer{border:.35mm solid #333;border-radius:1.6mm;padding:3mm 3.8mm;margin-block-end:3mm;break-inside:avoid}
.message:nth-of-type(2){border-style:dashed}
.question{margin-block-start:3.8mm;break-inside:avoid}
.question h2{margin-block-end:.9mm}
.line{height:7mm;border-block-end:.25mm solid #777}
.answer{margin-block-start:5mm;border-color:#555}
.answer p{font-size:10pt}
footer{border-block-start:.25mm solid #666;padding-block-start:1.5mm}
"""
meta=dict(id=root.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['pen'],ink_friendly=True,created_at='2026-12-07',tags=['media-literacy','evidence','source-checking','worksheet'],languages=langs,i18n={})
for lang in langs:
    strings=json.loads((root/'translations'/f'{lang}.json').read_text(encoding='utf-8'))
    assert len(strings)==len(keys) and all(isinstance(x,str) and x.strip() for x in strings)
    source=dict(zip(keys,strings))
    meta['i18n'][lang]={key:source[key] for key in ('title','summary')}
    meta['i18n'][lang]['instructions']=source['print']
    if lang in ('en','zh'):
        for k,v in meta['i18n'][lang].items(): meta[f'{k}_{lang}']=v
    t={key:escape(value) for key,value in source.items()}
    direction='rtl' if lang=='ar' else 'ltr'
    messages=''.join(f'<section class="message"><h2>{t[key]}</h2><p>{t[key+"_text"]}</p></section>' for key in ('notice','share'))
    tasks=''.join(f'<section class="question"><h2>{t["q"+i]}</h2><p>{t["p"+i]}</p><div class="line" aria-hidden="true"></div><div class="line" aria-hidden="true"></div></section>' for i in '123')
    page=f'''<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><title>{t['title']}</title><style>{css}</style></head><body><main><header><div class="kicker">{t['kicker']}</div><h1>{t['title']}</h1><p>{t['intro']}</p></header>{messages}{tasks}<section class="answer"><h2>{t['answers']}</h2><p>{t['answers_text']}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>'''
    filename=root/'editions'/lang/'source.html'
    filename.parent.mkdir(parents=True,exist_ok=True)
    filename.write_text(page+'\n',encoding='utf-8')

(root/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
