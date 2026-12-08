from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
W,H=210,297
front={'circle':(24,28),'square':(186,268)}
back={k:(W-x,y) for k,(x,y) in front.items()}
assert all(x+back[k][0]==W and y==back[k][1] for k,(x,y) in front.items())
assert all(y!=H-back[k][1] for k,(x,y) in front.items())
def marks(side):
    c,s=(side['circle'],side['square'])
    return f'<svg class="marks" viewBox="0 0 210 297" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><circle cx="{c[0]}" cy="{c[1]}" r="6" fill="none" stroke="#222" stroke-width=".65"/><rect x="{s[0]-6}" y="{s[1]-6}" width="12" height="12" fill="none" stroke="#222" stroke-width=".65"/></svg>'
arrow='<svg class="arrow" viewBox="0 0 32 44" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><path d="M16 40 V5 M5 16 L16 5 L27 16" fill="none" stroke="#222" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:13pt/1.45 'Noto Sans',sans-serif}.sheet{position:relative;width:210mm;height:297mm;padding:17mm 23mm;break-after:page}.sheet:last-child{break-after:auto}.marks{position:absolute;inset:0;width:210mm;height:297mm;pointer-events:none}.info{margin:8mm auto 5mm;text-align:center;font-size:15pt;font-weight:700}.arrow{display:block;width:14mm;height:19mm;margin:0 auto 5mm}h1,p{margin:0}h1{font-size:26pt;line-height:1.13;margin-bottom:3mm}.intro{margin-bottom:2.5mm}.small,footer{font-size:10pt}.divider{border-top:.35mm solid #444;margin:4mm 0}.steps p{margin-top:4mm;border:.3mm solid #555;border-radius:2mm;padding:3mm}.note{margin-top:5mm}.back-text{text-align:center;margin:45mm 10mm 0;font-size:20pt}footer{position:absolute;bottom:15mm;left:0;right:0;text-align:center;margin:0 23mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.48}"""
locales=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locales:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==10
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i]);return re.sub('A4|PDF',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    ft='<footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer>'
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><section class="sheet">{marks(front)}<p class="info">{e(2)}</p>{arrow}<h1>{e(0)}</h1><p class="intro">{e(1)}</p><p class="small">{e(9)}</p><div class="divider"></div><div class="steps"><p>{e(4)}</p><p>{e(5)}</p><p>{e(6)}</p></div><p class="note">{e(7)}</p>{ft}</section><section class="sheet">{marks(back)}<p class="info">{e(3)}</p>{arrow}<p class="back-text">{e(8)}</p>{ft}</section></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[9])
meta=dict(id=D.name,category='05-productivity-templates',license='CC0-1.0',pages=2,orientation='portrait',print_mode='double-sided',tools_needed=['duplex-capable printer'],ink_friendly=True,tags=['printing','duplex','low-ink'],created_at='2026-12-09',languages=locales,i18n=i18n)
for l,v in i18n.items():
    for k,t in v.items():meta[k+'_'+l]=t
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
