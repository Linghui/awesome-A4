from pathlib import Path
from html import escape
from math import sin,cos,radians,hypot,isclose
import json,re
D=Path(__file__).resolve().parent
base1=(39,58);base2=(99,58);r=32
coords=[]
for deg in (34,65,105):
    dx=r*cos(radians(deg));dy=-r*sin(radians(deg))
    a,b=[(x+dx,y+dy) for x,y in (base1,base2)]
    assert isclose(a[1],b[1]) and isclose(b[0]-a[0],60)
    assert all(isclose(hypot(p[0]-q[0],p[1]-q[1]),r) for p,q in ((a,base1),(b,base2)))
    coords.append((a,b))
assert len({a for a,b in coords})==3
def draw(i):
    a,b=coords[i]
    params=lambda p:f'{p[0]:.3f} {p[1]:.3f}'
    rods=f'<path d="M{params(base1)}L{params(a)} M{params(base2)}L{params(b)}" fill="none" stroke="#555" stroke-width="3.7" stroke-linecap="round"/>'
    bottom=f'<path d="M{params(base1)}H{base2[0]}" fill="none" stroke="#333" stroke-width="4" stroke-linecap="round"/>'
    top='' if i==2 else f'<path d="M{params(a)}H{b[0]:.3f}" fill="none" stroke="#171717" stroke-width="4.1" stroke-linecap="round"/>'
    pins=''.join(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="2.4" fill="white" stroke="#171717" stroke-width="1.2"/>' for x,y in (a,b,base1,base2))
    fixing='<path d="M34 63l-3 4m10-4l-3 4m60-4l-3 4m10-4l-3 4" stroke="#333" stroke-width="1" fill="none"/>'
    return f'<div class="diagram" dir="ltr"><b>{"ABC"[i]}</b><svg viewBox="0 0 144 73" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{fixing}{bottom}{rods}{top}{pins}</svg></div>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.8pt/1.44 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.16}h2{font-size:12pt;margin-bottom:1.1mm}header{border-bottom:.4mm solid #444;padding-bottom:3mm;margin-bottom:3.5mm}header p{margin-top:1.7mm}.small,footer{font-size:9.5pt}.diagrams{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:4mm 0}.diagram{border:.3mm solid #555;border-radius:2mm;text-align:center;padding:2.5mm 1mm 1mm}.diagram svg{display:block;width:100%;height:auto}.prompts{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.prompts article{border:.28mm solid #666;border-radius:1.8mm;padding:2.5mm}.key{border-top:.35mm dashed #555;margin-top:5mm;padding-top:3mm}.again{margin-top:3mm}footer{border-top:.25mm solid #777;margin-top:4mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.46}"""
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==13
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i]);return re.sub(r'(?<![A-Za-z])A4|[ABC](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    frames=''.join(draw(i) for i in range(3))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="diagrams" dir="ltr">{frames}</div><div class="prompts"><article><h2>{e(5)}</h2><p>{e(6)}</p></article><article><h2>{e(7)}</h2><p>{e(8)}</p></article></div><section class="key"><h2>{e(9)}</h2><p>{e(10)}</p></section><p class="again"><b>{e(11)}:</b> {e(12)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['engineering','geometry','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,s in v.items():meta[k+'_'+l]=s
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
