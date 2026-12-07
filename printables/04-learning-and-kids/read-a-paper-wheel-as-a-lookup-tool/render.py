from pathlib import Path
from html import escape
import json,math,re
D=Path(__file__).resolve().parent
CENTER=(55,55)
RING=[
 (55,14,64,17,'<circle cx="55" cy="14" r="3.4"/>'),
 (96,55,96,66,'<path d="M96 50.7l4.2 7.4h-8.4z"/>'),
 (55,96,64,99,'<rect x="51.5" y="92.5" width="7" height="7"/>'),
 (14,55,14,66,'<path d="M14 50.8l4.2 4.2-4.2 4.2-4.2-4.2z"/>'),
]
TIP={1:(55,24),2:(86,55)}
for k,(x,y) in TIP.items():
 tx,ty,*_=RING[k-1]
 dx,dy=x-CENTER[0],y-CENTER[1]
 ax,ay=tx-CENTER[0],ty-CENTER[1]
 assert dx*ay==dy*ax and dx*ax+dy*ay>0 and math.hypot(dx,dy)<33<math.hypot(ax,ay)
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.43 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.53}p,h1,figure,ol{margin:0}h1{font-size:22pt;line-height:1.25}.sub{font-size:12.5pt}.spec,footer{font-size:9pt}header{border-bottom:.37mm solid #444;margin-bottom:2.7mm;padding-bottom:2.3mm}.wheels{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4mm;margin:3mm 0}.wheels figure{border:.24mm solid #555;text-align:center;padding:2mm}.wheels svg{display:block;width:100%;height:77mm;margin:auto}.wheels figcaption{font-size:11pt;font-weight:600}.play{margin:3mm 0}.q{padding-inline-start:5mm}.q li+li{margin-top:1mm}.fold{border-top:.34mm dashed #444;margin:5mm 0 1.9mm;text-align:center;padding-top:1.4mm;font-size:9pt}.meta{font-size:9pt;margin-top:3mm;border-top:.23mm solid #777;padding-top:1.4mm}footer{margin-top:2mm}footer a{color:inherit;text-decoration:none}html[lang=zh] h1,html[lang=zh] .wheels figcaption{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 n=lambda i:str(i).translate(str.maketrans('1234','١٢٣٤')) if l=='ar' else str(i)
 iso=lambda s:re.sub(r'(?<![A-Za-z0-9])([AB]|A4)(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',s) if l=='ar' else s
 sectors=''.join(f'M{55+33*math.cos(a):.3f} {55+33*math.sin(a):.3f}L{55+47*math.cos(a):.3f} {55+47*math.sin(a):.3f}' for a in [math.pi/4+i*math.pi/2 for i in range(4)])
 marks=''.join(f'<g fill="none" stroke="#333" stroke-width="1">{shape}</g><text x="{nx}" y="{ny}" text-anchor="middle" font-size="4.1" fill="#171717">{n(i)}</text>' for i,(_,_,nx,ny,shape) in enumerate(RING,1))
 fixed=f'<g fill="none" stroke="#555" stroke-width=".82"><circle cx="55" cy="55" r="47"/><circle cx="55" cy="55" r="33"/><path d="{sectors}"/></g>{marks}'
 def pic(k):
  x,y=TIP[k];a=math.degrees(math.atan2(y-55,x-55))
  unique=f'arr{k}'
  return f'<svg viewBox="0 0 110 110" role="presentation" xmlns="http://www.w3.org/2000/svg" direction="ltr" data-centre="55 55" data-entry="{k}"><defs><marker id="{unique}" viewBox="0 0 10 10" refX="8.8" refY="5" markerWidth="5.3" markerHeight="5.3" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#222"/></marker></defs>{fixed}<path d="M49 55H86" transform="rotate({a} 55 55)" stroke="#222" stroke-width="1.48" marker-end="url(#{unique})"/><circle cx="55" cy="55" r="2.4" fill="white" stroke="#222" stroke-width="1.05"/></svg>'
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 pics=''.join(f'<figure>{pic(k)}<figcaption>{iso(t[label])}</figcaption></figure>' for k,label in ((1,'a'),(2,'b')))
 qa=''.join(f'<li>{iso(t[f"q{i}"])}</li>' for i in range(1,4))
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="spec">{iso(t['instructions'])}</p></header>
<p>{t['read']}</p><div class="wheels">{pics}</div><p class="play">{t['play']}</p><ol class="q">{qa}</ol>
<p class="fold">{t['fold']}</p><p>{iso(t['key'])}</p><p class="meta">{t['meta']}</p>
<footer><bdi dir="ltr"><a href="https://www.loc.gov/item/2007681105/">Library of Congress · LCCN 2007681105</a> · AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
