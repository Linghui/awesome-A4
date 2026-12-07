from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
def svg(w,h,g):
 return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{g}</svg>'
board=svg(176,113,'<path d="M14 3H162V90H14Z M14 32H162 M14 61H162" fill="none" stroke="#202020" stroke-width=".62"/><path d="M76 94H100V111H76Z" fill="none" stroke="#333" stroke-width=".48" stroke-dasharray="2 1.2"/><path d="M88 92V83M86 85L88 83L90 85" fill="none" stroke="#333" stroke-width=".66"/>'+''.join(f'<text x="22" y="{18+i*29+2}" font-size="6.7" text-anchor="middle">{3-i}</text>' for i in range(3)))
strips=svg(113,18,''.join(f'<rect x="{x}" y="1" width="48" height="16" fill="none" stroke="#222" stroke-width=".4"/><path d="M{x+16} 1V17 M{x+32} 1V17" fill="none" stroke="#555" stroke-width=".4" stroke-dasharray="1 1"/>' for x in [1,64]))
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:10.2pt/1.28 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,figure,p{margin:0}h1{font-size:20pt;line-height:1.14}h2{font-size:11.6pt;margin-bottom:.65mm}header{border-bottom:.26mm solid #777;padding-bottom:1.8mm;margin-bottom:2.4mm}.sub{margin:1mm 0}.small,footer{font-size:9.2pt}.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:2.4mm 0}.rules section{border:.23mm solid #777;padding:2.1mm}.board,.cut{margin:2mm 0}.board figcaption,.cut figcaption{text-align:center;font-size:9.9pt}.board svg,.cut svg{display:block;max-width:100%;margin:auto;font-family:Arial,sans-serif}footer{border-top:.24mm solid #777;margin-top:1.75mm;padding-top:.8mm}.rtl{font:10.3pt/1.38 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());locale={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 def e(k):return escape(t[k])
 def sect(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 html=f'''<!doctype html><html lang="{locale}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="rules">{sect('s1','p1')}{sect('s2','p2')}{sect('s3','p3')}</div>
<figure class="board">{board}<figcaption>{e('start')}</figcaption></figure>
<figure class="cut"><figcaption>{e('cut')}</figcaption>{strips}</figure><p class="small">{e('example')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
