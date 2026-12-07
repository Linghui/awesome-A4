import json, math, re
from itertools import combinations
from pathlib import Path
from html import escape
root=Path(__file__).resolve().parent
edges=list(combinations(range(1,7),2))
def svg(w,h,body):
 return f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" direction="ltr" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
def label(x,y,n,size=4.1,bold=False):
 return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{700 if bold else 400}" fill="#222">{n}</text>'
pts={i:(38+25*math.cos(-math.pi/2+(i-1)*math.pi/3),32+25*math.sin(-math.pi/2+(i-1)*math.pi/3)) for i in range(1,7)}
ref=[]
for a,b in edges:
 x,y=pts[a];u,v=pts[b]
 ref.append(f'<path d="M{x:.2f} {y:.2f}L{u:.2f} {v:.2f}" stroke="#6e6e6e" stroke-width=".39"/>')
for i,(x,y) in pts.items():
 ref.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.65" fill="#fff" stroke="#333" stroke-width=".56"/>')
 ref.append(label(round(x,2),round(y+1.45,2),i,4.25,True))
slots=[]
for i,(a,b) in enumerate(edges):
 x=1+(i%5)*17.6;y=1+(i//5)*20.3
 slots.append(f'<g data-claim="{a}-{b}"><rect x="{x:.1f}" y="{y:.1f}" width="16.2" height="18.8" rx=".8" fill="none" stroke="#666" stroke-width=".4"/>{label(x+8.1,y+4.3,f"{a}–{b}",3.55,True)}<circle cx="{x+8.1:.1f}" cy="{y+11.5:.1f}" r="5.3" fill="none" stroke="#aaa" stroke-width=".35"/></g>')
markers=[]
for i in range(16):
 x=1+21*(i%8);y=1+14*(i//8)
 marks=(f'<circle cx="{x+6.25}" cy="{y+6.25}" r="3.1" fill="#202020"/>' if i<8 else
 f'<path d="M{x+3} {y+8.7}l5.7-5.7m-4.3 7.4 6-6m-3.3 6 3.4-3.4" stroke="#333" stroke-width=".62" fill="none"/>')
 markers.append(f'<g data-marker="{"dot" if i<8 else "stripe"}"><rect x="{x}" y="{y}" width="12.5" height="12.5" fill="none" stroke="#5c5c5c" stroke-width=".45" stroke-dasharray="1.6 1.05"/>{marks}</g>')
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.8pt/1.26 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;min-height:297mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.14}h2{font-size:12pt}.sub{margin:1mm 0}.tiny{font-size:8.7pt}.sep{padding-bottom:2.4mm;border-bottom:.28mm solid #707070;margin-bottom:2.8mm}.layout{display:flex;justify-content:space-between;gap:2mm;margin-top:3mm;align-items:end}.layout figure{margin:0;text-align:center}.rules{display:grid;grid-template-columns:1.04fr 1fr;gap:2.8mm;margin:2.8mm 0}.rule{border:.25mm solid #aaa;padding:2.2mm}.section{margin-top:2.5mm}.caption{margin:2mm 0 .9mm}.tokens{margin:auto;max-width:100%}svg{display:block;max-width:100%;margin:auto}footer{border-top:.25mm solid #aaa;padding-top:1.5mm;margin-top:2.4mm}.rtl{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}bdi{unicode-bidi:isolate}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);rtl=l=='ar'
 def e(k):
  s=escape(t[k])
  return re.sub(r"\d+(?:–\d+)+",lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if rtl else s
 def c(h,k):return f'<section class="rule"><h2>{e(h)}</h2><p>{e(k)}</p></section>'
 o=root/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{'rtl' if rtl else 'ltr'}"><header class="sep"><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="tiny">{e('instructions')}</p></header><h2>{e('setuphead')}</h2><p>{e('setup')}</p><div class="layout"><figure><figcaption class="tiny">{e('diagram')}</figcaption>{svg(75,64,''.join(ref))}</figure><figure><figcaption class="tiny">{e('slots')}</figcaption>{svg(89,63,''.join(slots))}</figure></div><div class="rules">{c('turnhead','turn')}{c('examplehead','example')}</div>{c('endhead','end')}<p class="caption tiny">{e('cut')}</p><div class="tokens">{svg(164,29,''.join(markers))}</div><footer class="tiny">{e('credit')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
