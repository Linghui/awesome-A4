from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
START='.....AB..BA.....'
AFTER='..A..AA..BA.....'
def svg(w,h,g):
 return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">'+g+'</svg>'
def disc(x,y,s,k):
 return f'<circle cx="{x}" cy="{y}" r="{s}" fill="'+('#222' if k=='B' else 'none')+'" stroke="#222" stroke-width=".68"/>'
def board(pattern,s,mark):
 g=[]
 for i,k in enumerate(pattern):
  x=1+(i%4)*s;y=1+(i//4)*s
  g.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none" stroke="#333" stroke-width=".38"/>')
  if k!='.':g.append(disc(x+s/2,y+s/2,s*.25,k))
  if mark and i==2:
   g.append(f'<path d="M{x+s*.68} {y+s*.21}h{s*.13}v{s*.12} M{x+s*.20} {y+s*.68}v{s*.12}h{s*.13}" fill="none" stroke="#555" stroke-width=".74"/>')
 return svg(4*s+2,4*s+2,''.join(g))
def counters():
 g=[]
 for j,k in enumerate('AB'):
  for i in range(16):
   x=1+75*j+17*(i%4);y=1+17*(i//4)
   g.append(f'<rect x="{x}" y="{y}" width="15.8" height="15.8" rx=".85" fill="none" stroke="#666" stroke-width=".33" stroke-dasharray="1 1"/>'+disc(x+7.9,y+7.9,3.8,k))
 return svg(144,70,''.join(g))
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:10.25pt/1.29 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,p,figure{margin:0}h1{font-size:20pt;line-height:1.14}h2{font-size:11.5pt;margin-bottom:.65mm}header{border-bottom:.26mm solid #777;padding-bottom:1.9mm;margin-bottom:2.5mm}.sub{margin:1mm 0}.small,footer,figcaption{font-size:9pt}.mainboard{display:grid;grid-template-columns:79mm 1fr;gap:3.7mm;align-items:start}.rules section{border:.23mm solid #777;padding:1.7mm;margin-bottom:1.55mm}.ex{display:grid;grid-template-columns:1fr 41mm;gap:3mm;border-top:.24mm solid #888;border-bottom:.24mm solid #888;padding:1.65mm 0;margin:1.6mm 0 2mm;align-items:center}.ex figcaption{text-align:center}svg{display:block;max-width:100%;margin:auto}footer{border-top:.24mm solid #888;margin-top:1.8mm;padding-top:.9mm}.rtl{font:10.25pt/1.36 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] .sub{display:none}html[lang=zh-Hans] h1{font-weight:400;font-size:18pt}html[lang=zh-Hans] h2,html[lang=zh-Hans] .small,html[lang=zh-Hans] figcaption{font-weight:400;font-size:10.25pt}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 def e(k):return escape(t[k])
 def sect(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 html=f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="mainboard"><figure>{board(START,18.5,True)}</figure><div class="rules">{sect('s1','p1')}{sect('s2','p2')}{sect('s3','p3')}</div></div>
<div class="ex">{sect('ex','example')}<figure>{board(AFTER,8,False)}<figcaption>{e('after')}</figcaption></figure></div>
<figure><h2>{e('cut')}</h2>{counters()}</figure><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
