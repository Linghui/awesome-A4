import json,re
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
def svg(w,h,parts):
 return f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" xmlns="http://www.w3.org/2000/svg" direction="ltr" aria-hidden="true">{parts}</svg>'
def text(x,y,v):return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="4">{v}</text>'
def board():
 s='<rect x="8" y="8" width="80" height="80" fill="none" stroke="#222" stroke-width=".5"/>'
 for j in range(4):
  s+=text(18+j*20,5.3,'ABCD'[j])+text(3.9,19+j*20,j+1)
  if j:s+=f'<path d="M{8+j*20} 8v80M8 {8+j*20}h80" stroke="#444" stroke-width=".4" fill="none"/>'
 return svg(89,92,s)
def tiles():
 s=''
 for i in range(8):
  x=1+(i%4)*45;y=1+(i//4)*24
  s+=f'<rect x="{x}" y="{y}" width="40" height="20" fill="none" stroke="#555" stroke-width=".5" stroke-dasharray="1.6 1"/>'
  s+=f'<path d="M{x+20} {y+2}v16" fill="none" stroke="#aaa" stroke-width=".3"/>'
  for u in (x+10,x+30):
   if i<4:s+=f'<circle cx="{u}" cy="{y+10}" r="3.1" fill="#212121"/>'
   else:s+=f'<path d="M{u} {y+6.4}l3.65 6.3h-7.3z" fill="none" stroke="#212121" stroke-width=".95"/>'
 return svg(178,46,s)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11.1pt/1.3 Arial,'Noto Sans','Noto Sans CJK SC',sans-serif} main{width:210mm;padding:12mm 13mm}
h1,h2,p,figure{margin:0}h1{font-size:20.5pt}h2{font-size:12pt;margin-bottom:.7mm}header,footer{border-bottom:.25mm solid #666;margin-bottom:2mm;padding-bottom:2mm}.summary{margin:1mm 0}.small,footer{font-size:9pt}
.layout{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:3mm 0}.rules section+section{margin-top:2.2mm}.example{border:.3mm solid #888;padding:2.5mm;margin:2mm 0}.cut{margin:2mm 0 1mm} svg{display:block;margin:auto;max-width:100%}
footer{margin-top:2mm;border-bottom:none;border-top:.25mm solid #aaa;padding-top:1.4mm}.rtl{font:11pt/1.37 'Noto Sans Arabic','Noto Sans',sans-serif}bdi{unicode-bidi:isolate}
html[lang="zh-Hans"] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang="zh-Hans"] h1,html[lang="zh-Hans"] h2{font-weight:400}"""
for f in (root/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 def val(k):
  s=escape(t[k]);return re.sub(r'[A-D][1-4]–[A-D][1-4]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 def block(h,b,cl=''):return f'<section class="{cl}"><h2>{val(h)}</h2><p>{val(b)}</p></section>'
 body=f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{val('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{val('title')}</h1><p class="summary">{val('summary')}</p><p class="small">{val('instructions')}</p></header>
<div class="layout"><figure>{board()}</figure><div class="rules">{block('setuphead','setup')}{block('movehead','move')}{block('replayhead','replay')}</div></div>
{block('examplehead','example','example')}<p class="cut small">{val('cut')}</p>{tiles()}<footer>{val('credit')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(body,encoding='utf-8')
