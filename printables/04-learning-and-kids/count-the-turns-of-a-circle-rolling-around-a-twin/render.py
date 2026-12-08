from pathlib import Path
from html import escape
from math import sin,cos,pi,hypot
import json,re
D=Path(__file__).resolve().parent
def diagrams():
    p=[]
    for i,k in enumerate('ABCDE'):
        x=17+35*i;y=17;r=4.55;t=i*pi/4
        a=x+2*r*cos(t);b=y+2*r*sin(t)
        d=a+(r-1.15)*sin(2*t);e=b-(r-1.15)*cos(2*t)
        assert abs(hypot(a-x,b-y)-2*r)<1e-6
        assert abs(hypot(d-a,e-b)-(r-1.15))<1e-6
        p.append(f'<circle cx="{x}" cy="{y}" r="{2*r}" fill="none" stroke="#555" stroke-width=".36" stroke-dasharray="1.25 .9"/><circle cx="{x}" cy="{y}" r="{r}" fill="#e4e4e4" stroke="#777" stroke-width=".31"/><circle cx="{a:.3f}" cy="{b:.3f}" r="{r}" fill="white" stroke="#111" stroke-width=".5"/><circle cx="{d:.3f}" cy="{e:.3f}" r=".9"/><text x="{x}" y="37" font-family="DejaVu Sans, sans-serif" text-anchor="middle" font-size="4.1">{k}</text>')
    return '<svg viewBox="0 0 174 39" xmlns="http://www.w3.org/2000/svg" direction="ltr">'+''.join(p)+'</svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#181818;font:12pt/1.46 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}p,h1{margin:0}h1{font-size:25pt;line-height:1.25}header p{margin-top:1.2mm}header{border-bottom:.35mm solid #333;padding-bottom:2.4mm;margin-bottom:4mm}.small,footer{font-size:9pt}svg{display:block;width:100%;height:44mm;direction:ltr;border:.25mm solid #777;margin:3mm 0}.key{border-top:.35mm dashed #333;margin-top:3mm;padding-top:2.5mm}.key+p{margin-top:3mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.56}'''
for f in sorted((D/'translations').glob('*.json')):
    l=f.stem;v=json.loads(f.read_text());assert len(v)==6
    def e(i):
        s=escape(v[i]);return re.sub(r'A4|[AE]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{diagrams()}<p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
