from pathlib import Path
from html import escape
import json,math
R=Path(__file__).resolve().parent
def chart(angle,answers):
 x,y=62,25
 start=x-19*math.tan(math.radians(angle))
 g=f'<path d="M2 {y}H139" stroke="#111" stroke-width=".52"/><path d="M{x} 2V46" stroke="#555" stroke-width=".58" stroke-dasharray="5 1.1 1 1.1"/><path d="M{x-3} {y}V{y+3}H{x}" fill="none" stroke="#555" stroke-width=".45"/><path d="M{start:.2f} 6L{x} {y}" fill="none" stroke="#171717" stroke-width=".84"/>'
 dx=x-start;dy=y-6; norm=math.hypot(dx,dy);ux=dx/norm;uy=dy/norm
 g+=f'<path d="M{x} {y}L{x-5*ux+1.4*uy:.2f} {y-5*uy-1.4*ux:.2f}L{x-5*ux-1.4*uy:.2f} {y-5*uy+1.4*ux:.2f}Z" fill="#171717"/>'
 g+=f'<text x="{start-5:.2f}" y="10" font-size="4.2" text-anchor="end">{angle}°</text>'
 for i,v in enumerate(answers):
  xf=x+19*math.tan(math.radians(v))
  pat=['',' stroke-dasharray="3 1.6"',' stroke-dasharray="1.2 1.2"'][i]
  g+=f'<path d="M{x} {y}L{xf:.2f} 44" stroke="#222" stroke-width=".59"{pat}/><text x="{xf:.2f}" y="50.7" font-size="4.25" text-anchor="middle">{chr(65+i)}</text>'
 return f'<svg width="140mm" height="53mm" viewBox="0 0 140 53" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{g}</svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.45pt/1.3 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,p,figure{margin:0}h1{font-size:20pt;line-height:1.14}h2{font-size:11.7pt;margin-bottom:.65mm}header{border-bottom:.25mm solid #777;padding-bottom:1.9mm;margin-bottom:2.3mm}.sub{margin:1mm 0}.small,footer{font-size:9.1pt}.rules{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:2.5mm 0}.rules section{border:.24mm solid #777;padding:2.2mm}.plot{border:.24mm solid #777;margin:0 0 2mm;padding:1.5mm 2mm}.plot figcaption{font-size:10pt;font-weight:bold}.row{display:grid;grid-template-columns:1fr 23mm;align-items:stretch}.labels{display:grid;grid-template-rows:24mm 25mm;text-align:center;align-items:center;font-size:10pt}.row svg{display:block;max-width:100%;height:auto;margin:auto;font-family:Arial,sans-serif}.answer{margin:2.4mm 0 1.25mm}footer{border-top:.23mm solid #777;margin-top:2mm;padding-top:.8mm}.rtl{font:10.4pt/1.39 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2,html[lang=zh-Hans] .plot figcaption{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());locale={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 def e(k):return escape(t[k])
 def sect(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 def plot(k,v,opts,up,down):return f'<figure class="plot"><figcaption>{e(k)}</figcaption><div class="row" dir="ltr">{chart(v,opts)}<div dir="{d}" class="labels"><span>{e(up)}</span><span>{e(down)}</span></div></div></figure>'
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 html=f'''<!doctype html><html lang="{locale}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="rules">{sect('s1','p1')}{sect('s2','p2')}</div>{plot('case1',45,[32,45,59],'air','water')}{plot('case2',30,[16,30,42],'water','air')}
<div class="answer">{sect('check','answer')}</div><p class="small">{e('note')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
