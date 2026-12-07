import json
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
layouts=({(0,2),(0,3)},{(0,2),(1,2)})
starts={(0,0):'A',(0,1):'B'}
targets={(3,3):'A',(3,4):'B'}
cell=15
def txt(x,y,mark,size=5,bold=False):
 return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{700 if bold else 400}">{mark}</text>'
def mat(blocked):
 s=[]
 for r in range(4):
  for c in range(5):
   x=1+c*cell;y=1+r*cell
   s.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="none" stroke="#595959" stroke-width=".36"/>')
   t=(r,c)
   if t in starts or t in targets:
    dash='stroke-dasharray="1.4 0.9"' if t in targets else ''
    s.append(f'<circle cx="{x+7.5}" cy="{y+7.5}" r="5" fill="none" stroke="#333" {dash} stroke-width=".5"/>')
    s.append(txt(x+7.5,y+9.2,(starts|targets)[t],5,True))
   if t in blocked:
    s.append(f'<path d="M{x+3} {y+3}l9 9m0-9-9 9" fill="none" stroke="#333" stroke-width="1.25"/>')
 return svg(77,62,''.join(s))
def svg(w,h,body):
 return f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" direction="ltr" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
piece=svg(34,19,'<rect x="2" y="2" width="30" height="15" fill="none" stroke="#333" stroke-width=".45" stroke-dasharray="1.6 1.05"/><path d="M17 2v15" stroke="#777" stroke-width=".4"/>'+txt(9.5,11.2,'A',5,True)+txt(24.5,11.2,'B',5,True))
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.5pt/1.26 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;min-height:297mm;padding:12mm 14mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.14}h2{font-size:12pt}.sub{margin:1mm 0}.tiny{font-size:8.7pt}.sep{padding-bottom:2.3mm;border-bottom:.28mm solid #666;margin-bottom:3mm}.maps{display:flex;gap:6mm;justify-content:center;margin:3mm 0}.map{text-align:center}.rules{display:grid;grid-template-columns:1.2fr 1fr;gap:3mm;margin-top:3mm}.rule{border:.25mm solid #aaa;padding:2.4mm}.piece{display:flex;align-items:center;gap:5mm;margin:2mm 0}svg{display:block;max-width:100%;flex-shrink:0}footer{border-top:.25mm solid #999;padding-top:1.6mm;margin-top:2.3mm}.rtl{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}bdi{unicode-bidi:isolate}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);rtl=l=='ar'
 e=lambda k:escape(t[k])
 def c(h,k):return f'<section class="rule"><h2>{e(h)}</h2><p>{e(k)}</p></section>'
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{'rtl' if rtl else 'ltr'}"><header class="sep"><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="tiny">{e('instructions')}</p></header><h2>{e('setuphead')}</h2><p>{e('setup')}</p><div class="maps"><div class="map"><h2>{e('map1')}</h2>{mat(layouts[0])}</div><div class="map"><h2>{e('map2')}</h2>{mat(layouts[1])}</div></div><div class="rules">{c('turnhead','turn')}{c('examplehead','example')}</div><div style="margin-top:2.5mm">{c('endhead','end')}</div><div class="piece">{piece}<p class="tiny">{e('cut')}</p></div><footer class="tiny"><p>{e('hint')}</p><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
