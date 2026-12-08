from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
icons=[
'M7 14Q7 9 12 8Q14 3 19 7Q23 5 26 10Q30 10 30 14Q30 18 26 18H11Q7 18 7 14Z M12 22l-2 4 M19 22l-2 4 M26 22l-2 4',
'M7 23V9h15v10h7v4Z M22 12h5v7 M10 15h7v-4h-7Z M12 23a3 3 0 1 0 0 6a3 3 0 1 0 0 -6 M25 23a3 3 0 1 0 0 6a3 3 0 1 0 0 -6',
'M8 17Q6 11 12 9Q15 6 17 12Q20 12 23 12Q25 6 29 9Q34 11 31 17Q34 27 21 27Q7 27 8 17Z M13 12v1 M27 12v1 M13 20q7 5 14 0',
'M10 30V6h16v24 M10 30h16 M21 19v1 M5 12l-3 -2 M5 18H1 M5 24l-3 2',
'M18 5a13 13 0 1 0 0 26a13 13 0 1 0 0 -26 M18 10v8l6 4 M18 7v1 M18 29v-1',
'M4 14h20q8 0 8-4q0-5-5-5q-4 0-5 4 M3 19h29 M6 24h17q7 0 7 4q0 3-4 3q-4 0-4-3',
'M7 10l10-3l7 4l7 1l-3 13l-7 3l-7-3l-8-2z M7 10l10 7l4 11 M17 7v10l11 8 M6 23l11-6l7-6',
'M8 15a10 4 0 1 0 20 0a10 4 0 1 0-20 0 M8 15v10q10 7 20 0V15 M9 7l10 6 M29 6l-9 7 M12 20l4 7l4-7l4 7',
'M9 16h15v10H9z M9 17L4 13v5l5 4 M24 18q8 0 8 4q0 4-8 3 M9 16q2-5 7-5q5 0 8 5 M17 10V8 M6 9q-4-4 0-6 M11 9q-4-4 0-6']
def iconsvg(i):
    return f'<svg viewBox="0 0 36 36" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="{icons[i]}" fill="none" stroke="#222" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.2pt/1.38 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.14}h2{font-size:11pt;margin-bottom:1mm}header{border-bottom:.35mm solid #444;padding-bottom:2.5mm;margin-bottom:3mm}header p{margin-top:1.5mm}.small,footer{font-size:9.3pt}.rounds{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;margin:3mm 0}.rounds article{border:.3mm solid #666;border-radius:1.5mm;padding:2mm}.flow{margin-top:2mm}.cards{display:grid;grid-template-columns:repeat(3,1fr);border-top:.3mm dashed #555;border-inline-start:.3mm dashed #555;margin-top:3.5mm}.cards div{min-height:30mm;display:grid;place-items:center;align-content:center;gap:1.1mm;border-inline-end:.3mm dashed #555;border-bottom:.3mm dashed #555;font-weight:700;text-align:center;padding:1.2mm}.cards svg{width:13mm;height:13mm;display:block}footer{margin-top:3mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.46}"""
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==24 and len(icons)==9
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i]);return s.replace('A4','<bdi dir="ltr">A4</bdi>') if l=='ar' else s
    rounds=''.join(f'<article><h2>{e(i)}</h2><p>{e(i+1)}</p></article>' for i in [5,7,9])
    cards=''.join(f'<div>{iconsvg(i)}<span>{e(15+i)}</span></div>' for i in range(9))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="rounds">{rounds}</div><p class="flow"><b>{e(11)}:</b> {e(12)}</p><p class="flow"><b>{e(13)}:</b> {e(14)}</p><div class="cards">{cards}</div><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['scissors'],ink_friendly=True,tags=['family','memory','cooperative','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,t in v.items():meta[k+'_'+l]=t
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
