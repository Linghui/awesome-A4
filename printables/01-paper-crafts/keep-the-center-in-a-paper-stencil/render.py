import json
from pathlib import Path
from html import escape
P=Path(__file__).resolve().parent
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:11pt/1.28 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;min-height:297mm;padding:11mm 13mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.15}h2{font-size:12.3pt}.sub{margin-top:1mm}.tiny{font-size:8.7pt}.sep{padding-bottom:2.5mm;border-bottom:.29mm solid #555;margin-bottom:3mm}.di{margin:2.4mm 0;text-align:center}svg{display:block;max-width:100%;margin:auto}.checks{border-top:.25mm solid #888;margin-top:3mm;padding-top:1.6mm}.twocol{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-top:3mm}.twocol section{padding:2.4mm;border:.25mm solid #999}footer{margin-top:2.2mm;border-top:.24mm solid #999;padding-top:1.3mm}.rtl{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}bdi{unicode-bidi:isolate}'''
def circle(r):
 return f'M{-r} 0a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'
def cover(y,clip):
 return f'<rect x="-2.1" y="{y}" width="4.2" height="10" fill="white" clip-path="url(#{clip})"/>'
def pics(result=False):
 # SVG clip shapes preserve the outer and inner curved borders at every bridge.
 pre='<defs><pattern id="stripe" width="2.3" height="2.3" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0v2.3" stroke="#444" stroke-width=".56"/></pattern><clipPath id="ring-clip"><path clip-rule="evenodd" d="'+circle(17)+circle(9)+'"/></clipPath></defs>' if not result else '<defs><clipPath id="mark-clip"><path clip-rule="evenodd" d="'+circle(15)+circle(8)+'"/></clipPath></defs>'
 a=[]
 for i,letter in enumerate('ABC'):
  x=28+i*56
  if result:
   graphics=f'<path d="{circle(15)+(circle(8) if i else "")}" fill-rule="evenodd" fill="{ "#565656" if not i else "#333"}"/>'
   if i: graphics+=cover(-17,'mark-clip')
   if i==2:graphics+=cover(7,'mark-clip')
  else:
   graphics=f'<rect x="-23" y="-20" width="46" height="40" rx="1" fill="#fff" stroke="#777" stroke-width=".4"/><path d="{circle(17)+circle(9)}" fill-rule="evenodd" fill="url(#stripe)" stroke="#444" stroke-width=".42"/>'
   if i:graphics+=cover(-18,'ring-clip')
   if i==2:graphics+=cover(8,'ring-clip')
   # White lift over the ring contours where the bridge reaches intact paper.
   if i:graphics+='<path d="M-2.1 -17.15H2.1V-8.85H-2.1Z" fill="#fff"/>'
   if i==2:graphics+='<path d="M-2.1 8.85H2.1V17.15H-2.1Z" fill="#fff"/>'
  a.append(f'<g data-case="{letter}" transform="translate({x} {23 if not result else 19})">{graphics}<text x="0" y="{26 if not result else 21}" text-anchor="middle" font-size="4.7" font-weight="700" fill="#222">{letter}</text></g>')
 h=52 if not result else 44
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 168 {h}" width="171mm" height="{h}mm" direction="ltr" aria-hidden="true">{pre}{"".join(a)}</svg>'
for f in sorted((P/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text());lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);rtl=l=='ar'
 e=lambda k:escape(d[k]);o=P/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{'rtl' if rtl else 'ltr'}"><header class="sep"><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="tiny">{e('instructions')}</p></header><h2>{e('lookhead')}</h2><p>{e('look')}</p><figure class="di"><figcaption class="tiny">{e('stencil')}</figcaption>{pics()}</figure><h2>{e('predicthead')}</h2><p>{e('predict')}</p><div class="checks"><figure class="di"><figcaption class="tiny">{e('marks')}</figcaption>{pics(True)}</figure></div><div class="twocol"><section><h2>{e('checkhead')}</h2><p>{e('check')}</p></section><section><h2>{e('replayhead')}</h2><p>{e('replay')}</p></section></div><footer class="tiny">{e('foot')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
