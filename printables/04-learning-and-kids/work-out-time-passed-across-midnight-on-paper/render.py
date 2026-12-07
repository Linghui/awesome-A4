from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
def chart(row):
 start,middle,end,first,second=row
 k=3.07
 pos=[12,12+first*k,12+(first+second)*k]
 g=f'<path d="M{pos[0]} 16H{pos[2]}" fill="none" stroke="#191919" stroke-width=".66"/>'
 for mins in range(0,first+second+1,5):
  x=12+mins*k
  g+=f'<path d="M{x:.2f} 14V18" stroke="#555" stroke-width=".43"/>'
 for i,(x,t) in enumerate(zip(pos,[start,middle,end])):
  g+=f'<circle cx="{x:.2f}" cy="16" r="1.23" fill="'+('#fff' if i==1 else '#191919')+f'" stroke="#191919" stroke-width=".55"/><text x="{x:.2f}" y="'+('7' if i==1 else '23.5')+f'" font-size="5" text-anchor="middle">{t}</text>'
 return f'<svg width="170mm" height="27mm" viewBox="0 0 170 27" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{g}</svg>'
DATA=[('23:45','00:00','00:30',15,30),('23:50','00:00','00:15',10,15),('21:55','22:00','22:20',5,20)]
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.7pt/1.3 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}h2{font-size:12pt;margin-bottom:.7mm}header{border-bottom:.26mm solid #777;padding-bottom:2.2mm;margin-bottom:2.3mm}.sub{margin:1mm 0}.small,footer{font-size:9.3pt}.rules,.answer{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:2.5mm 0}.rules section,.answer section{border:.24mm solid #777;padding:2.1mm}.graph{border:.24mm solid #777;margin-bottom:2mm;padding:1.35mm 2.1mm}.graph figcaption{font-size:10pt;font-weight:bold}.graph svg{display:block;max-width:100%;margin:auto;font-family:Arial,sans-serif}.note{font-size:9.2pt}.rtl{font:10.6pt/1.41 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2,html[lang=zh-Hans] figcaption{font-weight:400}footer{border-top:.24mm solid #777;margin-top:2mm;padding-top:.8mm}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());locale={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 def e(k):return escape(t[k])
 def sect(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 plots=[]
 for i,row in enumerate(DATA):
  caption=e('case')+f' <bdi>{i+1}</bdi>'
  if i!=2:caption+=' · '+e('midnight')+' · '+e('next')
  plots.append(f'<figure class="graph"><figcaption>{caption}</figcaption>{chart(row)}</figure>')
 html=f'''<!doctype html><html lang="{locale}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="rules">{sect('s1','p1')}{sect('s2','p2')}</div>{''.join(plots)}
<div class="answer">{sect('check','answers')}{sect('again','replay')}</div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
