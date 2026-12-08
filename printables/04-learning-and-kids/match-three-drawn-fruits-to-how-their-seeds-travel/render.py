from pathlib import Path
from html import escape
import math,json
R=Path(__file__).resolve().parent
FRUIT=R.name.startswith('match-three-drawn-fruits')
SURVEY=R.name.startswith('notice-what')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.44 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:15mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.16}h2{font-size:11.2pt}header{margin-bottom:4mm;border-bottom:.25mm solid #777;padding-bottom:3mm}header p{margin-top:1mm}.spec,footer{font-size:9.4pt}.row{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm;margin:4mm 0;direction:ltr}.pair{grid-template-columns:1fr 1fr}figure{margin:0;text-align:center;direction:ltr;min-width:0;border:.25mm solid #777;border-radius:2mm;padding:2mm 1mm}figcaption{font-size:10pt}svg{display:block;margin:auto;max-width:100%}.form{border:.25mm solid #777;border-radius:2mm;padding:3mm}.form ol{padding-inline-start:5mm;margin:2mm 0 0}.form li{padding-bottom:1mm}.form li bdi{white-space:nowrap}section{margin:4mm 0;border:.25mm solid #777;padding:3mm}.rtl{font:10.6pt/1.52 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}"""
def svg(w,h,s):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" font-family="Arial, Noto Sans Arabic, sans-serif" font-size="4.6" aria-hidden="true">{s}</svg>'
def txt(x,y,v):return f'<text x="{x}" y="{y}" text-anchor="middle">{v}</text>'
def n(i,l):return str(i).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else str(i)
def drawing(i):
 line='fill="none" stroke="#272727" stroke-width=".66" stroke-linejoin="round" stroke-linecap="round"'
 if i==0:
  s=f'<path d="M29 31C17 34 7 30 4 10C14 11 25 19 28 28C33 19 42 13 53 12C52 25 42 32 31 32" {line}/><path d="M27 29Q14 24 8 14 M31 29Q42 23 49 15 M28 32Q28 36 29 40 M31 32Q32 36 29 40" {line}/><ellipse cx="28" cy="30" rx="3" ry="2" {line}/><ellipse cx="31" cy="30" rx="3" ry="2" {line}/>'
 elif i==1:
  s=f'<circle cx="29" cy="24" r="10" {line}/>'
  for t in range(0,360,20):
   s+=f'<path d="M29 14Q28.6 10.5 29 8Q30.6 6 31.4 8.7" transform="rotate({t} 29 24)" {line}/>'
  s+=f'<path d="M22 24Q29 27 36 24 M25 17Q25 24 26 31 M32 17Q31 22 33 31" {line}/>'
 else:
  s=f'<path d="M10 26Q9 14 25 10Q42 8 50 22Q54 33 43 39Q27 46 17 38Q10 33 10 26Z" {line}/><path d="M16 25Q24 13 37 14 M14 30Q29 19 46 20 M18 36Q33 27 49 25 M24 40Q37 34 48 31" {line}/>'
 return svg(58,50,s+txt(29,48,'ABC'[i]))
def boundary(k):
 gone=(k,0)
 cells={(x,y) for x in range(6) for y in range(4)}-{gone}
 def seg(a,b,c,d,w,col):return f'<path d="M{13+9*a} {8+9*b}L{13+9*c} {8+9*d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
 out=[]
 for x,y in sorted(cells):
  for dx,dy,a,b,c,d in ((0,-1,x,y,x+1,y),(1,0,x+1,y,x+1,y+1),(0,1,x+1,y+1,x,y+1),(-1,0,x,y+1,x,y)):
   out.append(seg(a,b,c,d,.72,'#222') if (x+dx,y+dy) not in cells else seg(a,b,c,d,.24,'#999'))
 return svg(79,54,''.join(out)+txt(40,51,'A' if k==0 else 'B'))
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 if FRUIT:
  parts=[f'<figure>{drawing(i)}<figcaption dir="{d}">{e(k)}</figcaption></figure>' for i,k in enumerate(('wing','burr','coconut'))]
  cl=''
 elif SURVEY:
  parts=[]
  for i,pts in [('A',[('puzzle',8),('draw',4)]),('B',[('draw',7),('puzzle',5)])]:
   li=''.join(f'<li>{e(k)} <bdi>· {n(v,l)}</bdi></li>' for k,v in pts)
   parts.append(f'<div class="form" dir="{d}"><h2><bdi>{i}</bdi></h2><p>{e("question")}</p><ol>{li}</ol></div>')
  cl='pair'
 else:
  parts=[f'<figure>{boundary(i)}<figcaption dir="{d}">{e(k)}</figcaption></figure>' for i,k in [(0,'corner'),(2,'edge')]]
  cl='pair'
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header><p>{e('read')}</p><div class="row {cl}" dir="ltr">{''.join(parts)}</div><p>{e('ask')}</p><section><p>{e('check')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
