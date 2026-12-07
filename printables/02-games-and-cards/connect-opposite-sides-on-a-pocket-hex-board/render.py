import json,math
from pathlib import Path
from html import escape
root=Path(__file__).resolve().parent
def symbol(x,y,k,s=1):
 v='<circle r="2.8" fill="#202020"/>' if k=='dot' else '<path d="M-3 1.6l4.6-4.6m-3.2 6 4.6-4.6m-2.45 4.55 2.45-2.45" stroke="#222" stroke-width=".78" fill="none"/>'
 return f'<g transform="translate({x:.2f} {y:.2f}) scale({s})">{v}</g>'
def svg(w,h,b):
 return f'<svg viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm" direction="ltr" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
def board(r,sample=False):
 step=math.sqrt(3)*r;ox=.99*step;oy=1.7*r
 def pos(j,i):return ox+step*(i+j*.5),oy+r*1.5*j
 side=[];cells=[];inside=[]
 for j in range(4):
  for i in range(4):
   x,y=pos(j,i)
   pts=[(x+r*math.cos(k*math.pi/3-math.pi/2),y+r*math.sin(k*math.pi/3-math.pi/2)) for k in range(6)]
   mark="dot" if j==1 else "stripe" if (j,i) in {(0,0),(0,2),(3,3)} else ""
   cells.append(f'<polygon data-row="{j+1}" data-col="{i+1}" points="'+ ' '.join(f'{u:.2f},{v:.2f}' for u,v in pts)+f'" fill="{"#eee" if sample and mark=="dot" else "white"}" stroke="#333" stroke-width=".45" stroke-linejoin="round"/>')
   if sample and mark:inside.append(symbol(x,y,mark,r*.13))
   if i==0:side.append(symbol(x-step*.77,y,'dot',r*.105))
   if i==3:side.append(symbol(x+step*.77,y,'dot',r*.105))
   if j==0:side.append(symbol(x,y-1.39*r,'stripe',r*.107))
   if j==3:side.append(symbol(x,y+1.39*r,'stripe',r*.107))
 return svg(step*6.55,r*7.98,''.join(cells+side+inside))
chips=[]
for i in range(16):
 x=1+20*(i%8);y=1+14*(i//8); k='dot' if i<8 else 'stripe'
 chips.append(f'<g data-team="{k}"><rect x="{x}" y="{y}" width="12.8" height="12.8" fill="none" stroke="#555" stroke-dasharray="1.6 1.05" stroke-width=".42"/>{symbol(x+6.4,y+6.4,k)}</g>')
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:10.7pt/1.26 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;min-height:297mm;padding:11.5mm 13mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.17}h2{font-size:12pt}.sub{margin:1mm 0}.tiny{font-size:8.7pt}.sep{border-bottom:.27mm solid #666;padding-bottom:2.5mm;margin-bottom:2.4mm}.boards{display:flex;align-items:start;justify-content:space-between;gap:3mm;margin-top:3mm}.boards figcaption{text-align:center}.short{flex:1;max-width:62mm}.short p{margin-top:1.1mm}.rules{display:grid;grid-template-columns:1.15fr 1fr;gap:2.5mm;margin:3mm 0}.rule{border:.25mm solid #aaa;padding:2.4mm}.caption{margin:2mm 0 .8mm}svg{display:block;max-width:100%;margin:auto}footer{border-top:.25mm solid #aaa;margin-top:2.4mm;padding-top:1.3mm}.rtl{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}bdi{unicode-bidi:isolate}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);rtl=l=='ar'
 e=lambda k:escape(t[k])
 def c(h,k):return f'<section class="rule"><h2>{e(h)}</h2><p>{e(k)}</p></section>'
 o=root/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{'rtl' if rtl else 'ltr'}"><header class="sep"><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="tiny">{e('instructions')}</p></header><h2>{e('setuphead')}</h2><p>{e('setup')}</p><div class="boards"><figure><figcaption class="tiny">{e('board')}</figcaption>{board(9.8)}</figure><div class="short"><figure><figcaption class="tiny">{e('sample')}</figcaption>{board(4.9,True)}</figure><h2>{e('examplehead')}</h2><p>{e('example')}</p></div></div><div class="rules">{c('turnhead','turn')}{c('endhead','end')}</div><p class="caption tiny">{e('cut')}</p>{svg(156,29,''.join(chips))}<footer class="tiny">{e('credit')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
