from pathlib import Path
import json
from html import escape
R=Path(__file__).resolve().parent
TRIO=R.name.startswith('find-three-cards')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:10.7pt/1.41 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,h2,p,figure{margin:0}h1{font-size:20pt;line-height:1.14}h2{font-size:11pt}header{margin-bottom:3mm;border-bottom:.25mm solid #777;padding-bottom:3mm}header p{margin-top:.9mm}.spec,footer{font-size:9.4pt}figure{margin:2mm auto;text-align:center;direction:ltr}svg{display:block;margin:auto;max-width:100%}section{margin:3mm 0;border:.25mm solid #777;padding:2mm 3mm}p+p{margin-top:1.5mm}.rtl{font:10.5pt/1.5 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}"""
def svg(w,h,s):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" font-family="Arial, Noto Sans Arabic, sans-serif" font-size="4.3" aria-hidden="true">{s}</svg>'
def txt(x,y,val,size=4.3):
 return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}">{val}</text>'
def cards():
 out=[]
 for j,i in enumerate((0,7,4,5,1,6,8,3,2)):
  x,y=2+(j%3)*44,2+(j//3)*32
  shape,k=divmod(i,3)
  mark=(shape+k)%3
  out.append(f'<rect x="{x}" y="{y}" width="41" height="29" rx="1.5" fill="none" stroke="#333" stroke-width=".38" stroke-dasharray="1.5 1"/>')
  code=['M-2 0H2','M-2 0H2M0 -2V2','M-2 -2L2 2M2 -2L-2 2'][mark]
  out.append(f'<path d="{code}" transform="translate({x+20.5} {y+5})" stroke="#333" stroke-width="1" stroke-linecap="round"/>')
  for k2 in range(k+1):
   dx=x+20.5+(k2-k/2)*9.5;dy=y+15.4
   if shape==0:out.append(f'<circle cx="{dx}" cy="{dy}" r="3.45" fill="none" stroke="#242424" stroke-width=".68"/>')
   if shape==1:out.append(f'<rect x="{dx-3.4}" y="{dy-3.4}" width="6.8" height="6.8" fill="none" stroke="#242424" stroke-width=".68"/>')
   if shape==2:out.append(f'<path d="M{dx} {dy-3.7}l3.65 6.7h-7.3Z" fill="none" stroke="#242424" stroke-width=".68"/>')
  out.append(txt(x+20.5,y+26,chr(65+i)))
 return svg(134,99,''.join(out))
def board(start,home):
 a=22;x=6;y=6;o=[]
 for col,row in [(4,1),(0,4)]:
  o.append(f'<rect x="{x+col*a}" y="{y+row*a}" width="{a}" height="{a}" fill="#e4e4e4"/>')
 for i in range(6):
  o.append(f'<path d="M{x+i*a} {y}V{y+5*a} M{x} {y+i*a}H{x+5*a}" stroke="#333" stroke-width=".46"/>')
 o += [txt(105,40.5,start,3.4),txt(17,106.5,home,3.4)]
 # A separate, unlabelled arrow key: left, down, and diagonally lower left.
 o.append('<path d="M148 42H127m5-4-5 4 5 4 M148 42v21m-4-5 4 5 4-5 M148 42l-18 18m1-6-1 6 6-1" fill="none" stroke="#333" stroke-width=".95" stroke-linecap="round" stroke-linejoin="round"/>')
 return svg(158,121,''.join(o))
def pawn():return svg(24,23,'<rect x="3" y="2" width="18" height="18" rx="2" fill="none" stroke="#333" stroke-width=".45" stroke-dasharray="1.4 1"/><circle cx="12" cy="11" r="4.3" fill="none" stroke="#333" stroke-width="1.2"/>')
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 if TRIO:
  body=f'<p>{e("play")}</p><h2>{e("cards")}</h2><figure>{cards()}</figure><section><p>{e("check")}</p><p>{e("replay")}</p></section>'
 else:
  body=f'<p>{e("setup")}</p><figure>{board(e("start"),e("home"))}</figure><p>{e("end")}</p><section><p>{e("replay")}</p></section><h2>{e("pawn")}</h2><figure>{pawn()}</figure>'
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>{body}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
