from pathlib import Path
from html import escape
import json,re
from math import cos,sin,pi
D=Path(__file__).resolve().parent
def diagram(k):
    def box(x,y,w,h):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="#151515" stroke-width=".55"/>'
    def pier(r):
        return ''.join(box(x,39+y,r,6) for y in (0,6,12) for x in (36-r-14,50))
    if k==0:
        art=''
        for i,y in enumerate((36,29,22,15,8)):
            art+=box(7+i*3,y,15,7)+box(50-i*3,y,15,7)
        art+=box(19,3,34,5)+box(7,43,15,12)+box(50,43,15,12)
    elif k==1:
        art=pier(8)
        start=180
        for i in range(9):
            a=(start+i*20)*pi/180;b=(start+(i+1)*20)*pi/180
            point=lambda r,t:f'{36+r*cos(t):.3f},{39+r*sin(t):.3f}'
            art+=f'<path d="M{point(22,a)} A22 22 0 0 1 {point(22,b)} L{point(14,b)} A14 14 0 0 0 {point(14,a)} Z" fill="white" stroke="#171717" stroke-width=".55"/>'
    else:
        art=pier(11)+box(10,30,52,9)
    return f'<div class="diagram" dir="ltr"><b>{"ABC"[k]}</b><svg viewBox="0 0 72 60" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{art}</svg></div>'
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
meta=dict(id=D.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['architecture','museum','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,s in v.items():meta[k+'_'+l]=s
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
