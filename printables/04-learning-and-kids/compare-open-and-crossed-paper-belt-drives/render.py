from html import escape
from pathlib import Path
from math import sqrt
import json
R=Path(__file__).resolve().parent
braille=R.name.startswith('read-four')
belt=R.name.startswith('compare-open')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.7pt/1.32 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.26mm solid #555;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:1mm}h2{font-size:11pt;margin-top:2mm}.spec,footer{font-size:9pt}.box{border:.24mm solid #777;padding:2mm 3mm 2.4mm;margin-top:2.6mm}.box h2{margin-top:0}figure{direction:ltr;margin:3mm auto;text-align:center}.rtl{font:10.6pt/1.47 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}.week{width:169mm;margin:3mm auto;display:grid;direction:ltr;grid-template-columns:repeat(7,1fr);text-align:center;gap:1mm}.day{border:.24mm solid #555;border-radius:1.5mm;padding:2mm 0;font-size:9pt;white-space:nowrap}.next{font:700 11pt Arial}footer{margin-top:2mm}"""
D={'a':{1},'b':{1,2},'c':{1,4},'d':{1,4,5}}
W={'en':'Mon Tue Wed Thu Fri Sat Sun','zh':'周一 周二 周三 周四 周五 周六 周日','es':'lun. mar. mié. jue. vie. sáb. dom.','fr':'lun. mar. mer. jeu. ven. sam. dim.','sw':'Jumatatu Jumanne Jumatano Alhamisi Ijumaa Jumamosi Jumapili','pt':'seg. ter. qua. qui. sex. sáb. dom.','ar':'الاثنين الثلاثاء الأربعاء الخميس الجمعة السبت الأحد'}
def n(i,l):return str(i).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else str(i)
def svg(body,w,h):
 return f'<figure dir="ltr"><svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" font-family="Arial, Noto Sans Arabic, sans-serif" aria-hidden="true">{body}</svg></figure>'
def dot_cells(l,quiz=False):
 z=[]
 for i,c in enumerate('cadb' if quiz else 'abcd'):
  x=15+38*i
  z.append(f'<rect x="{x}" y="3" width="28" height="36" rx="2" fill="none" stroke="#555" stroke-width=".36"/>')
  for k in range(1,7):
   dx=x+(8 if k<=3 else 20);dy=10+9*((k-1)%3);col='#111' if k in D[c] else 'white'
   z.append(f'<circle cx="{dx}" cy="{dy}" r="2.6" fill="{col}" stroke="#111" stroke-width=".47"/>')
  label=n(i+1,l) if quiz else c
  z.append(f'<text x="{x+14}" y="46" text-anchor="middle" font-size="5.4" font-weight="bold">{label}</text>')
 return svg(''.join(z),171,49)
def mechanical():
 # Internal tangent at r*2*r/d from wheel center, with y offset from Pythagoras.
 x,X,y,r=52.0,128.0,24.0,13.0
 off=2*r*r/(X-x);height=sqrt(r*r-off*off)
 g=[]
 for i in range(2):
  dy=49*i
  if i==0:
   lines=f'M{x} {y-r}H{X} M{x} {y+r}H{X}'
   wraps=f'M{x} {y-r} A{r} {r} 0 0 0 {x} {y+r} M{X} {y-r} A{r} {r} 0 0 1 {X} {y+r}'
   path=f'<path d="{lines} {wraps}" stroke="#151515" stroke-width="1.03" fill="none"/>'
  else:
   lines=f'M{x+off:.2f} {y-height:.2f}L{X-off:.2f} {y+height:.2f} M{x+off:.2f} {y+height:.2f}L{X-off:.2f} {y-height:.2f}'
   wraps=f'M{x+off:.2f} {y-height:.2f} A{r} {r} 0 1 0 {x+off:.2f} {y+height:.2f} M{X-off:.2f} {y-height:.2f} A{r} {r} 0 1 1 {X-off:.2f} {y+height:.2f}'
   path=f'<path d="{lines} {wraps}" stroke="#151515" stroke-width="1.03" fill="none"/>'
   seg=f'M86.4 22.69L93.6 25.31'
   path+=f'<path d="{seg}" stroke="white" stroke-width="3.1"/><path d="{seg}" stroke="#151515" stroke-width="1.03"/>'
  g.append(f'<g transform="translate(0 {dy})"><text x="8" y="25" font-size="6" font-weight="bold">{chr(65+i)}</text><circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#151515" stroke-width=".62"/><circle cx="{X}" cy="{y}" r="{r}" fill="#fff" stroke="#151515" stroke-width=".62"/>{path}<path d="M52 17A7 7 0 0 1 59 24L57.4 22.5 M59 24L60.4 22.4" fill="none" stroke="#151515" stroke-width=".72" stroke-linecap="round"/><circle cx="{X}" cy="{y}" r="1.1" fill="#151515"/></g>')
 return svg(''.join(g),180,92)
def weekdays(l):
 days=W[l].split(' ')
 return '<div class="week" dir="ltr">'+''.join(f'<div class="day" dir="auto">{escape(x)}</div>' for x in days)+''.join('<div class="next" aria-hidden="true">'+('→' if i<6 else '↷')+'</div>' for i in range(7))+'</div>'+svg('<path d="M151 3V9H18V3 M15 6L18 3L21 6" fill="none" stroke="#333" stroke-width=".46" stroke-linecap="round"/>',169,11)
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 def block(k):return f'<h2>{e(k+"head")}</h2><p>{e(k)}</p>'
 layout=block('start')+(dot_cells(l) if braille else mechanical() if belt else weekdays(l))+block('play')+(dot_cells(l,True) if braille else '')+f'<section class="box">{block("check")}</section>'+block('replay')
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
 <header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>{layout}
 <footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
