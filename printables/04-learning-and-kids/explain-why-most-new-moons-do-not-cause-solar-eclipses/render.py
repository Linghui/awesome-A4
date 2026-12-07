from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
def diagram(center):
 y=25 if center else 16
 end=143 if center else 162
 slope=(y-25)/(82-17)
 sy=y+slope*(86-82); ey=y+slope*(end-82); wy=y+slope*(end-4-82)
 g=f'<g fill="#fff" stroke="#222" stroke-width=".56"><circle cx="17" cy="25" r="8"/><circle cx="148" cy="25" r="9"/><circle cx="82" cy="{y}" r="3.5"/></g><path d="M86 {sy:.2f} L{end} {ey:.2f}" fill="none" stroke="#242424" stroke-width=".65" stroke-dasharray="2.3 1.6"/><path d="M{end-4} {wy-2:.2f}L{end} {ey:.2f}L{end-4} {wy+2:.2f}" fill="none" stroke="#242424" stroke-width=".64"/>'
 for a,b,c,d in [(17,14,17,12),(17,36,17,38),(6,25,4,25),(28,25,30,25),(9,17,7,15),(25,17,27,15),(9,33,7,35),(25,33,27,35)]:
  g+=f'<path d="M{a} {b}L{c} {d}" fill="none" stroke="#222" stroke-width=".45"/>'
 return f'<svg width="164mm" height="41mm" viewBox="0 0 164 41" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{g}</svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.8pt/1.32 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,p,figure{margin:0}h1{font-size:20pt;line-height:1.14}h2{font-size:12pt;margin-bottom:.7mm}header{border-bottom:.26mm solid #777;padding-bottom:1.9mm;margin-bottom:2.4mm}.subtitle{margin:1mm 0}.small,footer{font-size:9.25pt}.questions{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-bottom:2.2mm}.questions section{border:.24mm solid #777;padding:2.3mm}.plot{border:.23mm solid #777;margin-bottom:2.6mm;padding:1.8mm 2.2mm}.plot figcaption{font-size:11pt;font-weight:bold}.labs{max-width:164mm;display:grid;grid-template-columns:repeat(3,1fr);align-items:center;text-align:center;margin:auto;font-size:10pt;font-weight:bold}.labs span:first-child{justify-self:start;padding-left:4mm}.labs span:last-child{justify-self:end;padding-right:4mm}svg{display:block;margin:auto;max-width:100%}.key{margin:2mm 0}.note{border-left:.6mm solid #555;padding-inline:2mm}.rtl{font:10.7pt/1.38 'Noto Sans Arabic','Noto Sans',sans-serif}html[dir=rtl] .note{border-left:0;border-right:.6mm solid #555}footer{border-top:.23mm solid #666;margin-top:2mm;padding-top:1mm}html[lang=zh-Hans] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2,html[lang=zh-Hans] .labs,html[lang=zh-Hans] figcaption{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 def e(k):return escape(t[k])
 def sect(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 def plot(i):
  labels=''.join(f'<span dir="{d}">{e(n)}</span>' for n in ('sun','moon','earth'))
  return f'<figure class="plot"><figcaption>{e("image"+str(i))}</figcaption>{diagram(i==2)}<div class="labs" dir="ltr">{labels}</div></figure>'
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 html=f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="subtitle">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="questions">{sect('s1','p1')}{sect('s2','p2')}</div>{plot(1)}{plot(2)}
<div class="key">{sect('s3','p3')}</div><p class="note small">{e('note')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
