from pathlib import Path
from html import escape as esc
from math import sin,cos,radians
import json,re
root=Path(__file__).resolve().parent
css="""
@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;color:#171717;background:white;font-family:"Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}
main{position:relative;width:210mm;height:297mm;padding:10mm 12mm;font-size:11pt;line-height:1.35}
h1{margin:0 0 1mm;font-size:23pt;line-height:1.18}p{margin:0 0 2mm}h2{margin:3mm 0 1mm;font-size:13pt}
.small,footer{font-size:9pt;color:#404040}.setup{display:grid;grid-template-columns:1fr 49mm;gap:4mm;align-items:center}.setup figure{margin:0}.setup svg{display:block;width:100%;height:17mm}
.key{display:flex;gap:2mm;justify-content:space-between;font-size:8pt}.key span{white-space:normal}.key span:before{content:"";display:inline-block;width:4mm;border-top:.35mm solid #333;vertical-align:middle;margin-inline-end:1mm}.key span+span:before{border-top-style:dashed}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:2mm;margin:2mm 0}
.card{position:relative;border:.25mm solid #555;border-radius:1mm}.card svg{display:block;width:100%;height:38mm}
.card b{position:absolute;inset-block-start:2mm;inset-inline-start:3mm;font-size:12pt}
.responses{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;font-size:9.7pt}.responses div{display:flex;flex-direction:column;gap:1mm;padding:1.4mm;border:.25mm solid #777;min-height:11mm}.responses span{display:block;border-bottom:.25mm solid #555;min-height:4mm}
.draw{height:43mm;border:.25mm dotted #555;margin-top:1mm}
.answer{margin:3mm 0 0;font-size:9.5pt}footer{position:absolute;bottom:9.5mm;inset-inline:12mm}
:lang(ar){font-family:"Noto Sans Arabic","Noto Sans",sans-serif;line-height:1.33}
"""
def point(a,r):return 44+r*cos(radians(a)),20+r*sin(radians(a))
def num(p):return ' '.join(f'{v:.3f}' for v in p)
def card(key,start,width):
 a,b=point(start,13),point(start+width,13)
 u,v=point(start,6),point(start+width,6)
 return f'<div class="card"><b><bdi>{key}</bdi></b><svg viewBox="0 0 88 36" aria-hidden="true"><g fill="none" stroke="#222" stroke-width=".65" stroke-linecap="round"><path d="M {num(a)} L44 20 L {num(b)}"/><path d="M {num(u)} A6 6 0 0 1 {num(v)}" stroke-width=".38"/></g><circle cx="44" cy="20" r=".92" fill="#222"/></svg></div>'
spec=[('A',-135,60),('B',-60,90),('C',-145,120),('D',12,45)]
assert [l for l,a,w in spec if w<90]==['A','D']
assert [l for l,a,w in spec if w==90]==['B']
assert [l for l,a,w in spec if w>90]==['C']
cards=''.join(card(*x) for x in spec)
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t={k:esc(v) for k,v in json.loads(f.read_text()).items()}
 solution=t['solution']
 for key in 'ABCD':
  solution=re.sub(r'(?<!\w)'+key+r'(?!\w)',f'<bdi>{key}</bdi>',solution)
 docs=f'''<!doctype html>
<html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8">
<title>{t['title']}</title><style>{css}</style><main>
<h1>{t['title']}</h1><p>{t['summary']}</p><p class="small">{t['instructions']}</p>
<h2>{t['first']}</h2><div class="setup"><p>{t['fold']}</p><figure><svg viewBox="0 0 45 19" aria-hidden="true">
<path d="M4 3H41V16H4Z" fill="none" stroke="#222" stroke-width=".4"/><path d="M22.5 3V16" stroke="#333" stroke-dasharray="1.2 .85" stroke-width=".4"/><path d="M22.5 6H25.5V3" fill="none" stroke="#333" stroke-width=".36"/>
</svg><div class="key"><span>{t['edge']}</span><span>{t['crease']}</span></div></figure></div>
<h2>{t['second']}</h2><p>{t['compare']}</p><div class="grid">{cards}</div>
<div class="responses">{''.join(f'<div>{t[k]}<span aria-hidden="true"></span></div>' for k in ('acute','right','obtuse'))}</div>
<h2>{t['third']}</h2><p>{t['draw']}</p><div class="draw" aria-hidden="true"></div>
<p class="answer"><strong>{t['answers']}:</strong> {solution}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>
'''
 d=root/'editions'/l;d.mkdir(parents=True,exist_ok=True);(d/'source.html').write_text(docs,encoding='utf-8')
