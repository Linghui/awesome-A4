from pathlib import Path
from html import escape
import json,re
from math import cos,sin,pi
D=Path(__file__).resolve().parent
def diagram(n,label):
    xs=[11+16*i for i in range(n+1)]
    support=''.join(f'<path d="M{x} 10V26" stroke="{("#191919" if n==3 and i==0 else "#606060")}" stroke-width="{(1 if n==3 and i==0 else .48)}" {("" if n==3 and i==0 else 'stroke-dasharray="1.1 1.75"')}/>' for i,x in enumerate(xs))
    pts=''.join(f'<circle cx="{x}" cy="{y}" r="1" fill="#171717"/>' for x in xs for y in (10,26))
    labels=''.join(f'<text x="{x}" y="35" text-anchor="middle" font-size="4.6">{("A" if n==3 else "B")}{i}</text>' for i,x in enumerate(xs))
    return f'<article><h2>{label}</h2><svg dir="ltr" viewBox="0 0 {xs[-1]+11} 37" xmlns="http://www.w3.org/2000/svg"><path d="M{xs[0]} 10H{xs[-1]} M{xs[0]} 26H{xs[-1]}" stroke="#191919" fill="none" stroke-width="1"/>{support}{pts}{labels}</svg></article>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.4pt/1.43 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.16}h2{font-size:12pt;margin-bottom:1.1mm}header{border-bottom:.4mm solid #444;padding-bottom:3mm;margin-bottom:3.5mm}header p{margin-top:1.7mm}.small,footer{font-size:9.5pt}.diagrams{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:4mm 0}.diagram{border:.3mm solid #555;border-radius:2mm;text-align:center;padding:2.5mm 1mm 1mm}.diagram svg{display:block;width:100%;height:auto}.prompts{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.prompts article{border:.28mm solid #666;border-radius:1.8mm;padding:2.5mm}.key{border-top:.35mm dashed #555;margin-top:5mm;padding-top:3mm}.again{margin-top:3mm}footer{border-top:.25mm solid #777;margin-top:4mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.46}"""
css+=".diagrams{grid-template-columns:2fr 3fr;gap:5mm}.diagrams article{border:.28mm solid #555;border-radius:2mm;padding:3mm}.numbers{display:grid;grid-template-columns:repeat(4,1fr);gap:1.8mm}.numbers b{border:.27mm solid #444;text-align:center;font-size:17pt;padding:2.2mm 0}svg{display:block;width:100%;height:36mm}.key{margin-top:4mm}"
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==13
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i]);return re.sub(r'(?<![A-Za-z])(?:[AB][0-5]?|[0-9]+(?:[–،][ ]*[0-9]+)*)',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    frames=diagram(3,e(5))+diagram(5,e(7))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="diagrams">{frames}</div><p>{e(6)}</p><p style="margin-top:2mm">{e(8)}</p><section class="key"><h2>{e(9)}</h2><p>{e(10)}</p></section><p class="again"><b>{e(11)}:</b> {e(12)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['logic','strategy','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,s in v.items():meta[k+'_'+l]=s
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
