from pathlib import Path
import json
from html import escape
ROOT=Path(__file__).resolve().parent
def svg(w,h,s):
 return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{s}</svg>'
def num(x,y,n,size):
 return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" fill="#171717">{n}</text>'
def grid(unit,values):
 s=''
 for i,n in enumerate(values):
  x=1+(i%3)*unit;y=1+(i//3)*unit
  s+=f'<rect x="{x}" y="{y}" width="{unit}" height="{unit}" fill="none" stroke="#333" stroke-width=".46"/>'
  if n and n!='0':s+=num(x+unit/2,y+unit*.66,n,unit*.42)
 return svg(unit*3+2,unit*3+2,s)
def cards():
 s=''
 for i in range(8):
  x=2+i%4*27;y=2+i//4*27
  s+=f'<rect x="{x}" y="{y}" width="24" height="24" fill="none" stroke="#666" stroke-width=".45" stroke-dasharray="1.5 1"/>'
  s+=num(x+12,y+16,i+1,9)
 return svg(109,54,s)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:10.7pt/1.28 Arial,'Noto Sans','Noto Sans CJK SC',sans-serif;color:#191919}main{width:210mm;padding:11mm 13mm}
h1,h2,figure,p{margin:0}h1{font-size:21pt;line-height:1.15}h2{font-size:12pt;margin-bottom:.6mm}.small,footer{font-size:9pt}header{border-bottom:.26mm solid #777;padding-bottom:2.1mm;margin-bottom:2.6mm}.sub{margin:1mm 0}
.panels{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:3mm 0}.examples{display:flex;gap:2mm;justify-content:space-around;margin:2mm 0}.examples figcaption,.cut{text-align:center;font-size:9pt}.math{text-align:center;font-size:10pt;line-height:1.36}.rules section+section{margin-top:2mm}.pair{display:grid;grid-template-columns:1fr 1fr;gap:4mm;border:.26mm solid #888;padding:2.5mm}.pair figcaption{font-size:9pt;margin:0 0 1mm;text-align:center}svg{display:block;margin:auto;max-width:100%}footer{border-top:.23mm solid #aaa;margin-top:2mm;padding-top:1mm}
.rtl{font:10.55pt/1.34 'Noto Sans Arabic','Noto Sans',sans-serif} html[lang="zh-Hans"] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang="zh-Hans"] h1,html[lang="zh-Hans"] h2{font-weight:400}"""
for f in (ROOT/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);di='rtl' if l=='ar' else 'ltr'
 out=ROOT/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 def e(k):return escape(t[k])
 def part(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 doc=f'''<!doctype html><html lang="{loc}" dir="{di}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{di}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="panels"><figure>{grid(24,'000000000')}</figure><div class="rules">{part('movehead','move')}{part('goalhead','goal')}</div></div>
<div class="examples" dir="ltr"><figure><figcaption dir="{di}">{e('easy')}</figcaption>{grid(10,'152403786')}</figure><figure><figcaption dir="{di}">{e('hard')}</figcaption>{grid(10,'012853476')}</figure><figure><figcaption dir="{di}">{e('target')}</figcaption>{grid(10,'123456780')}</figure></div>
{part('answerhead','answer')}<p class="math" dir="ltr">1: 5, 2, 3, 6<br>2: 1, 5, 8, 4, 7, 8, 5, 2, 3, 6</p><p class="cut">{e('cut')}</p>{cards()}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(doc,encoding='utf-8')
