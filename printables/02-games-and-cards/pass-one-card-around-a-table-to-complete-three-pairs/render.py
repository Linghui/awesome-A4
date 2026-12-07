from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
def svg(w,h,g):
 return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">'+g+'</svg>'
def mark(x,y,k,size):
 a=['<circle cx="0" cy="0" r=".42"/>','<rect x="-.39" y="-.39" width=".78" height=".78"/>','<path d="M0 -.45 L.46 .34 H-.46Z"/>'][k]
 return f'<g transform="translate({x} {y}) scale({size})" fill="none" stroke="#222" stroke-width=".075" stroke-linejoin="round">{a}</g>'
def start(seq):
 groups=[]
 for i in range(3):
  x=1+i*37
  groups.append(f'<rect x="{x}" y="1" width="34" height="27" rx="1.5" fill="none" stroke="#555" stroke-width=".35"/><text x="{x+17}" y="10" font-size="5.4" text-anchor="middle">{i+1}</text>'+mark(x+10,19,seq[2*i],8)+mark(x+24,19,seq[2*i+1],8))
 return svg(110,29,''.join(groups))
def sol(seq):
 graph=[]
 for j in range(len(seq)//3):
  y=6+j*12
  graph.append(f'<text x="5" y="{y+1.5}" font-size="4.8" text-anchor="middle">{j+1}</text>')
  for i in range(3):
   graph.append(mark(19+15*i,y,seq[3*j+i],7))
 return svg(59,12*(len(seq)//3),''.join(graph))
def cut():
 g=[]
 for i,k in enumerate([0,0,1,1,2,2]):
  x=1+i%3*31;y=1+i//3*31
  g.append(f'<rect x="{x}" y="{y}" width="29" height="29" rx="1.3" fill="none" stroke="#777" stroke-width=".38" stroke-dasharray="1.2 1"/>'+mark(x+14.5,y+14.5,k,14))
 return svg(94,63,''.join(g))
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:10.3pt/1.3 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,h3,p,figure{margin:0}h1{font-size:20pt;line-height:1.16}h2{font-size:11.5pt;margin-bottom:.7mm}h3{font-size:9.6pt;margin-bottom:.65mm}header{border-bottom:.26mm solid #666;padding-bottom:2.1mm;margin-bottom:2.7mm}.sub{margin:1mm 0}.small,footer{font-size:9pt}.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:3.2mm}.rules section{border:.24mm solid #777;padding:2.1mm}.example{display:grid;grid-template-columns:1fr 61mm;gap:2.6mm;border-bottom:.22mm solid #888;align-items:center;padding:1.25mm 0}.example svg{max-width:100%}.solhead{margin:2mm 0 .6mm;font-size:9pt}.cut{margin-top:3mm}svg{display:block;margin:auto;max-width:100%;font-family:Arial,sans-serif}footer{border-top:.24mm solid #888;margin-top:2mm;padding-top:.8mm}.rtl{font:10.55pt/1.36 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2,html[lang=zh-Hans] h3{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 def e(k):return escape(t[k])
 def sect(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 def pair(i,grid,answer):return f'<div class="example"><figure><h3>{e("start"+str(i))}</h3>{start(grid)}</figure><figure><h3>{e("round")}</h3>{sol(answer)}</figure></div>'
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 html=f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="rules">{sect('s1','p1')}{sect('s2','p2')}{sect('s3','p3')}</div>
<div class="solhead"><h2>{e('sol')}</h2><p>{e('p4')}</p></div>
{pair(0,[0,1,1,2,2,0],[1,2,0])}{pair(1,[1,2,0,0,1,2],[1,0,1,1,0,2])}
<figure class="cut"><h2>{e('cut')}</h2>{cut()}</figure><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
