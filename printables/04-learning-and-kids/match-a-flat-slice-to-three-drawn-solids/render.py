from pathlib import Path
from html import escape
import json,math
R=Path(__file__).resolve().parent
SLICE=R.name.startswith('match-a-flat-slice')
STAMP=R.name.startswith('predict-where')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.44 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:15mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.16}h2{font-size:11.5pt}header{margin-bottom:4mm;border-bottom:.25mm solid #777;padding-bottom:3mm}header p{margin-top:1mm}.spec,footer{font-size:9.4pt}.row{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;margin:3mm 0;direction:ltr}.pair{grid-template-columns:1fr 1fr}figure{margin:2mm auto;text-align:center;direction:ltr}.row figure{width:100%;border:.25mm solid #777;border-radius:2mm;margin:0;padding:1mm}svg{display:block;margin:auto;max-width:100%}section{margin:4mm 0;border:.25mm solid #777;padding:3mm}.rtl{font:10.6pt/1.52 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}"""
def svg(w,h,s):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" font-family="Arial, Noto Sans Arabic, sans-serif" font-size="4.6" aria-hidden="true">{s}</svg>'
def txt(x,y,n):return f'<text x="{x}" y="{y}" text-anchor="middle">{n}</text>'
def n(i,l):return str(i).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else str(i)
def solid(i):
 line='fill="none" stroke="#333" stroke-width=".62"'
 shade='fill="#bbb" fill-opacity=".88" stroke="#222" stroke-width=".6"'
 p=[
 f'<path d="M11 52L39 52 49 43 21 43Z M11 52L30 6 39 52 M30 6L49 43 M30 6L21 43" {line}/><path d="M20.5 29L34.5 29 39.5 24.5 25.5 24.5Z" {shade}/>',
 f'<path d="M7 47L41 47 52 37 18 37Z M7 47V16L41 16 52 6 18 6 7 16 M41 16V47 M52 6V37 M18 6V37" {line}/><path d="M7 31.5L41 31.5 52 21.5 18 21.5Z" {shade}/>',
 f'<circle cx="29" cy="31" r="21" {line}/><ellipse cx="29" cy="31" rx="21" ry="7.3" {shade}/><circle cx="29" cy="31" r=".7" fill="#333"/>'][i]
 return svg(58,62,p+txt(29,59,'ABC'[i]))
def flat(i,l):
 s=['<rect x="14" y="9" width="27" height="13"/>','<circle cx="27.5" cy="15" r="9"/>','<rect x="20" y="7" width="15" height="15"/>'][i]
 return svg(55,31,f'<g fill="#bbb" stroke="#333" stroke-width=".65">{s}</g>'+txt(27.5,28,n(i+1,l)))
def face(i):
 s='<path d="M8 8H43V24H36V32H8Z" fill="#f6f6f6" stroke="#333" stroke-width=".8"/><circle cx="16" cy="14" r="2.15" fill="#333"/>'
 tr={'B':'translate(51 0) scale(-1 1)','C':'rotate(180 25.5 20)'}.get(i,'')
 ax='<path d="M25.5 4V36" stroke="#545454" stroke-width=".48" stroke-dasharray="2 1.8"/>'
 return svg(51,42,f'<g transform="{tr}">{s}</g>'+(ax if i=='start' else txt(25.5,39,i)))
def layerstart():
 return svg(73,27,'<path d="M8 10H60" stroke="#333" stroke-width="2.1" stroke-dasharray="3.2 1.6"/><path d="M8 17H60" stroke="#333" stroke-width="2.1"/><path d="M12 11V16M26 11V16M40 11V16M54 11V16" stroke="#777" stroke-width=".5"/>'+txt(67,11,'A')+txt(67,18.5,'B'))
def curve(i,l):
 cy=7 if i==1 else 41
 def pt(r,t):return 42+r*math.sin(t),cy+(1 if i==1 else -1)*r*math.cos(t)
 s=[]
 for t in (-.60,-.30,0,.30,.60):
  p,q=pt(27,t),pt(34,t)
  s.append(f'<path d="M{p[0]:.2f} {p[1]:.2f}L{q[0]:.2f} {q[1]:.2f}" stroke="#777" stroke-width=".53"/>')
 for r,k in [(27,'A' if i==1 else 'B'),(34,'B' if i==1 else 'A')]:
  p,q=pt(r,-.64),pt(r,.64)
  dash='stroke-dasharray="3.2 1.6"' if k=='A' else ''
  s.append(f'<path d="M{p[0]:.2f} {p[1]:.2f}A{r} {r} 0 0 {0 if i==1 else 1} {q[0]:.2f} {q[1]:.2f}" fill="none" stroke="#333" stroke-width="2.1" {dash}/>'+txt(q[0]+5,q[1]+1.5,k))
 return svg(81,50,''.join(s)+txt(42,47,n(i,l)))
def row(items,pair=False):
 cl='pair' if pair else ''
 return f'<div class="row {cl}" dir="ltr">'+''.join(f'<figure>{x}</figure>' for x in items)+'</div>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 if SLICE:
  content=row([solid(i) for i in range(3)])+f'<p>{e("ask")}</p><h2>{e("choices")}</h2>'+row([flat(i,l) for i in range(3)])
 else:
  top=face('start') if STAMP else layerstart()
  bottom=row([face(i) for i in 'ABC']) if STAMP else row([curve(i,l) for i in (1,2)],True)
  content=f'<h2>{e("start")}</h2><figure>{top}</figure><p>{e("ask")}</p><h2>{e("choices")}</h2>{bottom}'
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header><p>{e('read')}</p>{content}<section><p>{e('check')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
