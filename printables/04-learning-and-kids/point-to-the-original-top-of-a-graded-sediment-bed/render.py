from pathlib import Path
from html import escape
import json,re
from math import cos,sin,pi
D=Path(__file__).resolve().parent
radii=(1.4,2,2.7,3.3,4.1)
assert all(a<b for a,b in zip(radii,radii[1:]))
def diagram(k):
    shape=''
    for row in range(5):
        for col in range(6):
            x=11+10*col+((row+col*2)%3-1)*.8
            y=10+10*row+((col+row*2)%3-1)*.75
            r=(2.7 if k==2 else radii[row])+((col*2+row)%5-2)*(.075 if k!=2 else 0)
            assert 3<x-r<x+r<69 and 4<y-r<y+r<56
            turns=[((row+col)%3)*.11+j*pi/3 for j in range(6)]
            shape+='M'+'L'.join(f'{x+r*cos(a):.1f} {y+r*sin(a):.1f}' for a in turns)+'z '
    shape=f'<path d="{shape}" fill="none" stroke="#454545" stroke-width=".38"/>'
    if k==1:shape=f'<g transform="rotate(180 36 30)">{shape}</g>'
    return f'<div class="diagram" dir="ltr"><b>{"ABC"[k]}</b><svg viewBox="0 0 72 60" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="3" y="4" width="66" height="52" fill="none" stroke="#222" stroke-width=".7"/>{shape}</svg></div>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.4pt/1.43 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.16}h2{font-size:12pt;margin-bottom:1.1mm}header{border-bottom:.4mm solid #444;padding-bottom:3mm;margin-bottom:3.5mm}header p{margin-top:1.7mm}.small,footer{font-size:9.5pt}.diagrams{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:4mm 0}.diagram{border:.3mm solid #555;border-radius:2mm;text-align:center;padding:2.5mm 1mm 1mm}.diagram svg{display:block;width:100%;height:auto}.prompts{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.prompts article{border:.28mm solid #666;border-radius:1.8mm;padding:2.5mm}.key{border-top:.35mm dashed #555;margin-top:5mm;padding-top:3mm}.again{margin-top:3mm}footer{border-top:.25mm solid #777;margin-top:4mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.46}"""
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==13
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i]);return re.sub(r'A4|[ABC](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    frames=''.join(diagram(i) for i in range(3))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="diagrams" dir="ltr">{frames}</div><div class="prompts"><article><h2>{e(5)}</h2><p>{e(6)}</p></article><article><h2>{e(7)}</h2><p>{e(8)}</p></article></div><section class="key"><h2>{e(9)}</h2><p>{e(10)}</p></section><p class="again"><b>{e(11)}:</b> {e(12)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['geology','science','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,s in v.items():meta[k+'_'+l]=s
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
