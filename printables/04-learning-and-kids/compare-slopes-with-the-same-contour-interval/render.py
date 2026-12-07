import json,re
from pathlib import Path
from html import escape
root=Path(__file__).resolve().parent
def label(x,y,n,s=4,bold=False):
 return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{s}" font-weight="{700 if bold else 400}" fill="#202020">{n}</text>'
def diagram(letter,step,distance):
 assert step*3==distance
 xs=[24+step*j for j in range(4)];a=[]
 a.append(f'<rect x="1" y="2" width="172" height="27" rx=".6" fill="none" stroke="#777" stroke-width=".33"/>')
 a.append(label(9,16,letter,6,True))
 for i,x in enumerate(xs):
  a.append(f'<path d="M{x} 10v14" stroke="#4a4a4a" stroke-width="{.75 if i in (0,3) else .52}"/>')
  a.append(label(x,7,100+i*10,3.5))
  a.append(f'<circle cx="{x}" cy="17" r="1" fill="white" stroke="#333" stroke-width=".43"/>')
 x0,x1=xs[0],xs[-1]
 a.append(f'<path d="M{x0} 17H{x1}m-2 -1.4 2 1.4-2 1.4" fill="none" stroke="#222" stroke-width=".72" stroke-dasharray="1.6 1.05"/>')
 a.append(label((x0+x1)/2,27,f"{distance} m",4.5,True))
 # Bar lengths match the route unit spacing in both drawings.
 a.append('<path d="M144 23h10m-10 -1v2m10 -2v2" stroke="#333" stroke-width=".48"/>')
 a.append(label(149,27,"10 m",3.5))
 return f'<svg viewBox="0 0 174 31" width="177mm" height="31.53mm" direction="ltr" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{"".join(a)}</svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11pt/1.28 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;min-height:297mm;padding:11mm 13mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.16}h2{font-size:12.3pt}.sub{margin:1mm 0}.tiny{font-size:8.6pt}.sep{padding-bottom:2.5mm;border-bottom:.28mm solid #666;margin-bottom:2.5mm}.draw{margin-top:2mm}.box{border:.26mm solid #aaa;padding:2.4mm;margin-top:2.8mm}.line{display:grid;grid-template-columns:5mm 1fr;gap:1mm;margin-top:1.1mm}.line b{font-weight:700}.key{margin-top:3mm;border-top:.3mm solid #666;padding-top:2mm}.replay{margin-top:2.3mm}footer{margin-top:2.2mm;border-top:.24mm solid #777;padding-top:1.4mm}.rtl{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}bdi{unicode-bidi:isolate}svg{display:block;margin:auto;max-width:100%}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);rtl=l=='ar'
 o=root/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 def e(k):
  s=escape(t[k]);return re.sub(r'130 − 100 = 30|(?<![A-Za-z])[AB](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if rtl else s
 def items(prefix):return ''.join(f'<div class="line"><b>{i}.</b><p>{e(prefix+str(i))}</p></div>' for i in range(1,4))
 (o/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{'rtl' if rtl else 'ltr'}"><header class="sep"><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="tiny">{e('instructions')}</p></header><h2>{e('setuphead')}</h2><p>{e('setup')}</p><div class="draw">{diagram('A',10,30)}{diagram('B',30,90)}</div><section class="box"><h2>{e('questions')}</h2>{items('q')}</section><section class="key"><h2>{e('answers')}</h2>{items('a')}</section><p class="replay">{e('replay')}</p><footer class="tiny">{e('disclaimer')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
