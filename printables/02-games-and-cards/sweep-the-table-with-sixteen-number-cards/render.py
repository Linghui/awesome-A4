from pathlib import Path
import re
import json
from html import escape
ROOT=Path(__file__).resolve().parent
def svg(w,h,s):
 return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{s}</svg>'
def cards():
 s=''
 for i in range(16):
  x=1+(i%4)*43;y=1+(i//4)*25
  s+=f'<rect x="{x}" y="{y}" width="39" height="22" fill="none" stroke="#666" stroke-width=".43" stroke-dasharray="1.5 1"/>'
  s+=f'<text x="{x+19.5}" y="{y+15}" text-anchor="middle" font-size="11" fill="#222">{i//4+1}</text>'
 return svg(171,99,s)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:10.7pt/1.28 Arial,'Noto Sans','Noto Sans CJK SC',sans-serif;color:#191919}main{width:210mm;padding:11mm 13mm}
h1,h2,figure,p{margin:0}h1{font-size:21pt;line-height:1.15}h2{font-size:12pt;margin-bottom:.6mm}.small,footer{font-size:9pt}header{border-bottom:.26mm solid #777;padding-bottom:2.1mm;margin-bottom:2.6mm}.sub{margin:1mm 0}
.panels{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:2.5mm 0}.panels section{border:.25mm solid #999;padding:2mm}.rules section+section{margin-top:2mm}.pair{margin:2.5mm auto}.pair figcaption{font-size:9pt;margin:0 0 1mm;text-align:center}svg{display:block;margin:auto;max-width:100%}footer{border-top:.23mm solid #aaa;margin-top:2mm;padding-top:1mm}
.rtl{font:10.55pt/1.34 'Noto Sans Arabic','Noto Sans',sans-serif} html[lang="zh-Hans"] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang="zh-Hans"] h1,html[lang="zh-Hans"] h2{font-weight:400}"""
for f in (ROOT/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);di='rtl' if l=='ar' else 'ltr'
 out=ROOT/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 def e(k):
  a=escape(t[k]); return re.sub(r"1\+2",lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',a) if l=="ar" else a
 def part(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 doc=f'''<!doctype html><html lang="{loc}" dir="{di}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{di}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
{part('setuphead','setup')}<div class="panels">{part('movehead','move')}{part('endhead','end')}</div>{part('replayhead','replay')}
<figure class="pair"><figcaption>{e('cut')}</figcaption>{cards()}</figure><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(doc,encoding='utf-8')
