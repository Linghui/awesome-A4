from pathlib import Path
import json
from html import escape
ROOT=Path(__file__).resolve().parent
def svg(w,h,s):
 return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{s}</svg>'
def tile(x,y,n,k,u):
 s=[f'<circle cx="{u/2}" cy="{u*.37}" r="{u*.17}" fill="none" stroke="#171717" stroke-width="{u*.038}"/>',
 f'<rect x="{u*.33}" y="{u*.20}" width="{u*.34}" height="{u*.34}" fill="none" stroke="#171717" stroke-width="{u*.038}"/>',
 f'<path d="M{u*.5} {u*.2}L{u*.685} {u*.53}H{u*.315}Z" fill="none" stroke="#171717" stroke-width="{u*.038}"/>'][k]
 return f'<g transform="translate({x} {y})">{s}<text x="{u/2}" y="{u*.83}" font-size="{u*.24}" text-anchor="middle" fill="#222">{n}</text></g>'
def grid(u,how):
 s=''
 example=[0,4,8,5,6,1,7,2,3]
 for i,k in enumerate(example):
  x=1+(i%3)*u;y=1+(i//3)*u
  s+=f'<rect x="{x}" y="{y}" width="{u}" height="{u}" fill="none" stroke="#333" stroke-width=".48"/>'
  if how=='answer' or i<3: s+=tile(x,y,k//3+1,k%3,u)
 return svg(3*u+2,3*u+2,s)
def cards():
 s=''
 for k in range(9):
  x=2+k%3*28;y=2+k//3*28;u=24
  s+=f'<rect x="{x}" y="{y}" width="{u}" height="{u}" fill="none" stroke="#777" stroke-width=".44" stroke-dasharray="1.5 1"/>'
  s+=tile(x,y,k//3+1,k%3,u)
 return svg(84,84,s)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:10.7pt/1.28 Arial,'Noto Sans','Noto Sans CJK SC',sans-serif;color:#191919}main{width:210mm;padding:11mm 13mm}
h1,h2,figure,p{margin:0}h1{font-size:21pt;line-height:1.15}h2{font-size:12pt;margin-bottom:.6mm}.small,footer{font-size:9pt}header{border-bottom:.26mm solid #777;padding-bottom:2.1mm;margin-bottom:2.6mm}.sub{margin:1mm 0}
.panels{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:3mm 0}.rules section+section{margin-top:2mm}.pair{display:grid;grid-template-columns:1fr 1fr;gap:4mm;border:.26mm solid #888;padding:2.5mm}.pair figcaption{font-size:9pt;margin:0 0 1mm;text-align:center}svg{display:block;margin:auto;max-width:100%}footer{border-top:.23mm solid #aaa;margin-top:2mm;padding-top:1mm}
.rtl{font:10.55pt/1.34 'Noto Sans Arabic','Noto Sans',sans-serif} html[lang="zh-Hans"] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang="zh-Hans"] h1,html[lang="zh-Hans"] h2{font-weight:400}"""
for f in (ROOT/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);di='rtl' if l=='ar' else 'ltr'
 out=ROOT/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 def e(k):return escape(t[k])
 def part(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 doc=f'''<!doctype html><html lang="{loc}" dir="{di}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{di}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="panels"><figure>{grid(24,'start')}</figure><div class="rules">{part('setuphead','setup')}{part('checkhead','check')}{part('endhead','end')}</div></div>
<div class="pair"><figure><figcaption>{e('cut')}</figcaption>{cards()}</figure><figure><figcaption>{e('answer')}</figcaption>{grid(15,'answer')}</figure></div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(doc,encoding='utf-8')
