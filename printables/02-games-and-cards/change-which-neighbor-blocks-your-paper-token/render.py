from pathlib import Path
from html import escape
import json,re
from math import cos,sin,pi
D=Path(__file__).resolve().parent
XY={1:(12,25),2:(28,8),3:(28,42),4:(58,25),5:(76,8),6:(76,42)}
EDGE=((1,2),(2,3),(3,1),(3,4),(4,5),(5,6),(6,4))
def diagram(demo,label):
    ls=''.join(f'<line x1="{XY[i][0]}" y1="{XY[i][1]}" x2="{XY[j][0]}" y2="{XY[j][1]}"/>' for i,j in EDGE)
    disks=''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="white" stroke="#222" stroke-width=".58"/><text x="{x}" y="{y+1.45}" font-size="4.6">{"×" if demo and n==1 else "○" if demo and n==5 else n}</text>' for n,(x,y) in XY.items())
    labels='<text x="7" y="36" font-size="3.7">1</text><text x="81" y="19" font-size="3.7">5</text>' if demo else ''
    return f'<article><h2>{label}</h2><svg dir="ltr" viewBox="0 0 88 50" xmlns="http://www.w3.org/2000/svg" style="height:47mm"><g stroke="#222" stroke-width=".64">{ls}</g><g text-anchor="middle">{disks}{labels}</g></svg></article>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.4pt/1.43 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.16}h2{font-size:12pt;margin-bottom:1.1mm}header{border-bottom:.4mm solid #444;padding-bottom:3mm;margin-bottom:3.5mm}header p{margin-top:1.7mm}.small,footer{font-size:9.5pt}.diagrams{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:4mm 0}.diagram{border:.3mm solid #555;border-radius:2mm;text-align:center;padding:2.5mm 1mm 1mm}.diagram svg{display:block;width:100%;height:auto}.prompts{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.prompts article{border:.28mm solid #666;border-radius:1.8mm;padding:2.5mm}.key{border-top:.35mm dashed #555;margin-top:5mm;padding-top:3mm}.again{margin-top:3mm}footer{border-top:.25mm solid #777;margin-top:4mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.46}"""
css+=".diagrams{grid-template-columns:1fr 1fr;gap:5mm}.diagrams article{border:.28mm solid #555;border-radius:2mm;padding:3mm}.numbers{display:grid;grid-template-columns:repeat(4,1fr);gap:1.8mm}.numbers b{border:.27mm solid #444;text-align:center;font-size:17pt;padding:2.2mm 0}svg{display:block;width:100%;height:36mm}.key{margin-top:4mm}"
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==13
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i]);return re.sub(r'(?<![A-Za-z])(?:[AB][0-5]?|[0-9]+(?:[–،][ ]*[0-9]+)*)',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    frames=diagram(True,e(5))+diagram(False,e(7))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="diagrams">{frames}</div><p>{e(6)}</p><p style="margin-top:2mm">{e(8)}</p><section class="key"><h2>{e(9)}</h2><p>{e(10)}</p></section><p class="again"><b>{e(11)}:</b> {e(12)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['two types of small household markers'],ink_friendly=True,tags=['logic','strategy','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,s in v.items():meta[k+'_'+l]=s
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
