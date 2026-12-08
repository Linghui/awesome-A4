from html import escape
from pathlib import Path
import json
R=Path(__file__).resolve().parent
tower=R.name.startswith('move-a-paper')
waves=R.name.startswith('add-two')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.7pt/1.33 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.26mm solid #555;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:1mm}h2{font-size:11pt;margin-top:2mm}.spec,footer{font-size:9pt}.box{border:.24mm solid #777;padding:2mm 3mm 2.4mm;margin-top:2.5mm}.box h2{margin-top:0}figure{direction:ltr;margin:3mm 0}.route{direction:ltr;text-align:start;font-size:10pt;margin:1mm 0}.route span{white-space:nowrap}.padgrid,.cuts{display:flex;justify-content:center;gap:2mm;direction:ltr;margin:2mm 0}.padcard{width:55mm;height:34mm;border:.28mm solid #555;border-radius:1.6mm;padding:1.1mm 2mm;font:700 12pt Arial}.disc{height:17mm;border:.24mm dashed #444;border-radius:1.9mm;display:grid;place-items:center;font:700 14pt Arial,'Noto Sans Arabic',sans-serif}.rtl{font:10.6pt/1.51 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:2mm}"""
PAT=((0,1,2,1,0),(0,-1,-2,-1,0))
COV=({0,1,2,5,6,8,10,12,13,17,19},{1,2,4,5,9,12,16,18})
def digits(lang):
 return str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩') if lang=='ar' else {}
def num(x,l): return str(x).translate(digits(l))
def route(n,fr='A',to='C',other='B'):
 return route(n-1,fr,other,to)+[(fr,to)]+route(n-1,other,to,fr) if n else []
def route_html(n):
 return ' · '.join(f'<span>{a}→{b}</span>' for a,b in route(n))
def pads():
 return '<div class="padgrid" dir="ltr">'+''.join(f'<div class="padcard">{a}</div>' for a in 'ABC')+'</div>'
def cuts(lang):
 return '<div class="cuts" dir="ltr">'+''.join(f'<div class="disc" style="width:{w}mm">{num(n,lang)}</div>' for n,w in enumerate((22,30,39,48),1))+'</div>'
def graphs(lang):
 s=[]
 for panel,pat in enumerate(PAT):
  shift=4+90*panel;x0=shift+20;y0=24
  s.append(f'<text x="{shift+3}" y="9" font-size="6" font-weight="bold">{chr(65+panel)}</text>')
  for j in range(-2,3):
   yy=y0-j*6; col='#151515' if j==0 else '#888';w='.55' if j==0 else '.27'
   s.append(f'<path d="M{x0} {yy}H{x0+56}" stroke="{col}" stroke-width="{w}"/><text x="{x0-2}" y="{yy+1.4}" text-anchor="end" font-size="4.1" direction="ltr">{num(j,lang)}</text>')
  for i in range(5):
   x=x0+14*i
   s.append(f'<path d="M{x} 12V36" stroke="#888" stroke-width=".27"/><text x="{x}" y="42" text-anchor="middle" font-size="4.1">{num(i+1,lang)}</text>')
  pts=[(x0+14*i,y0-6*v) for i,v in enumerate(pat)]
  s.append('<polyline points="'+' '.join(f'{x},{y}' for x,y in pts)+'" fill="none" stroke="#111" stroke-width="1.05"/>')
  s.extend(f'<circle cx="{x}" cy="{y}" r="1.15" fill="#111"/>' for x,y in pts)
 return svg(''.join(s),47)
def vegetation():
 s=[]
 for panel,hit in enumerate(COV):
  shift=2+91*panel
  s.append(f'<text x="{shift+4}" y="7" font-size="5.7" font-weight="bold">{chr(65+panel)}</text><rect x="{shift+2}" y="9" width="82" height="63" rx="2" fill="none" stroke="#555" stroke-width=".38"/>')
  for i in range(20):
   x=shift+10+16*(i%5);y=18+14*(i//5)
   if i in hit:s.append(f'<ellipse cx="{x}" cy="{y}" rx="6.7" ry="4.9" fill="#e7e7e7" stroke="#333" stroke-width=".44"/>')
   s.append(f'<path d="M{x-1.7} {y}h3.4 M{x} {y-1.7}v3.4" stroke="#171717" stroke-width=".53"/>')
 return svg(''.join(s),76)
def svg(content,h):
 return f'<figure dir="ltr"><svg xmlns="http://www.w3.org/2000/svg" width="180mm" height="{h}mm" viewBox="0 0 180 {h}" font-family="Arial, Noto Sans Arabic, sans-serif" aria-hidden="true">{content}</svg></figure>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 def block(k):return f'<h2>{e(k+"head")}</h2><p>{e(k)}</p>'
 if tower:
  layout=block('setup')+pads()+block('play')+block('goal')+f'<h2>{e("cut")}</h2>'+cuts(l)+f'<section class="box">{block("check")}<p>{e("three")}</p><p class="route" dir="ltr">{route_html(3)}</p><p>{e("four")}</p><p class="route" dir="ltr">{route_html(4)}</p></section>'
 else:
  layout=block('start')+(graphs(l) if waves else vegetation())+block('play')+f'<section class="box">{block("check")}</section>'+block('replay')
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
 <header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>{layout}
 <footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
