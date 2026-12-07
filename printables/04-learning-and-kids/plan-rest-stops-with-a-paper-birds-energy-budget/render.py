from pathlib import Path
from html import escape
import json,math,re
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.2pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.14}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.diagram{border:.25mm solid #777;padding:3mm 0 2mm;margin:4mm 0}.diagram svg{display:block;margin:auto;max-width:100%;height:auto}.legend{display:flex;gap:3mm;justify-content:space-around;flex-wrap:wrap;font-size:10pt;margin:2mm 3mm}.key{border-top:.25mm dashed #777;padding-top:2.5mm;margin:4mm 0}.line{margin:3mm 0}.rtl{font:10.7pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:4mm}"""
points={'A':(18,41),'B':(85,11),'C':(85,71),'D':(152,41)}
legs=(('A','B',3),('A','C',4),('B','D',4),('B','C',2),('C','D',2))
def plot():
    path=[];labels=[]
    for a,b,k in legs:
        x,y=points[a];X,Y=points[b]
        n=math.hypot(X-x,Y-y);dx=(X-x)/n;dy=(Y-y)/n
        xx,yy=x+dx*8.2,y+dy*8.2
        XX,YY=X-dx*8.3,Y-dy*8.3
        mx,my=(xx+XX)/2,(yy+YY)/2
        p1=(XX-4.6*dx-1.7*dy,YY-4.6*dy+1.7*dx);p2=(XX-4.6*dx+1.7*dy,YY-4.6*dy-1.7*dx)
        path.append(f'<path d="M{xx:.2f} {yy:.2f}L{XX:.2f} {YY:.2f}" fill="none" stroke="#333" stroke-width=".68"/><path d="M{XX:.2f} {YY:.2f}L{p1[0]:.2f} {p1[1]:.2f}L{p2[0]:.2f} {p2[1]:.2f}Z" fill="#333"/>')
        labels.append(f'<circle cx="{mx:.2f}" cy="{my:.2f}" r="4.8" fill="white" stroke="#777" stroke-width=".32"/><text x="{mx:.2f}" y="{my+1.7:.2f}" font-size="4.9">{k}</text>')
    stops=[]
    for a,(x,y) in points.items():
        stops.append(f'<circle cx="{x}" cy="{y}" r="7.8" fill="white" stroke="#111" stroke-width=".65"/><text x="{x}" y="{y+2}" font-size="5.9">{a}</text>')
        if a in ('B','C'):
            stops.append(f'<circle cx="{x}" cy="{y}" r="6.8" fill="none" stroke="#555" stroke-width=".35" stroke-dasharray="2 1"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="170mm" height="84mm" viewBox="0 0 170 84" direction="ltr" font-family="Arial" text-anchor="middle" aria-hidden="true">{"".join(path+labels+stops)}</svg>'
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return re.sub(r"[ABCD](?:→[ABCD])+", lambda m: '<bdi dir="ltr">'+m.group()+'</bdi>', escape(t[k]))
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('intro')}</p><figure class="diagram">{plot()}<figcaption class="legend"><span><bdi>A</bdi> · {e('start')}</span><span><bdi>B, C</bdi> · {e('rest')}</span><span><bdi>D</bdi> · {e('finish')}</span></figcaption></figure>
<p class="line">{e('task')}</p><p class="line">{e('task2')}</p><p class="key">{e('check')}</p><p class="small">{e('note')}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
