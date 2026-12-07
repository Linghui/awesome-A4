from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
def cards(seq,cols,u,g,cut):
 n=(len(seq)+cols-1)//cols
 lines=[]
 for i,v in enumerate(seq):
  x=1+(i%cols)*(u+g);y=1+(i//cols)*(u+g)
  lines.append(f'<rect x="{x}" y="{y}" width="{u}" height="{u}" rx="1.4" fill="none" stroke="#252525" stroke-width=".33"'+(' stroke-dasharray="1.15 1"' if cut else '')+f'/><text direction="ltr" x="{x+u/2}" y="{y+u*.70}" font-size="{u*.49}" text-anchor="middle">{v}</text>')
 w=2+cols*u+(cols-1)*g;h=2+n*u+(n-1)*g
 return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">'+''.join(lines)+'</svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.5pt/1.3 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,p,figure{margin:0}h1{font-size:20pt;line-height:1.15}h2{font-size:12pt;margin-bottom:.65mm}header{border-bottom:.3mm solid #444;padding-bottom:2mm;margin-bottom:3mm}.sub{margin:1mm 0}.small,footer{font-size:9.3pt}.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:3.3mm}.rules section{border:.23mm solid #666;padding:2.4mm}.row{margin-top:3mm}.sample{margin-top:2mm;border-top:.25mm solid #777;padding-top:2mm}.cut{margin:3mm 0 2mm}svg{display:block;max-width:100%;margin:auto; font-family:Arial,sans-serif}footer{border-top:.24mm solid #777;margin-top:2mm;padding-top:1mm}.rtl{font:10.3pt/1.45 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 def e(k): return escape(t[k])
 def section(a,b): return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 html=f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="rules">{section('sh','setup')}{section('th','turn')}{section('eh','end')}</div>
<figure class="row"><figcaption><h2>{e('rh')}</h2></figcaption>{cards([6,1,3,9,2,4,5],7,23,1.2,False)}</figure>
<div class="sample">{section('xh','example')}</div><figure class="cut"><figcaption><h2>{e('cut')}</h2></figcaption>{cards(list(range(1,10)),3,31,2.2,True)}</figure>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
