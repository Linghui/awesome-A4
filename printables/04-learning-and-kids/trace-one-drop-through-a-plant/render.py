from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
points={1:(26,124),2:(52,80),3:(86,50),4:(109,12)}
edges=[(1,2,'M26 124Q43 116 51 103L52 80',False),(2,3,'M52 80L52 66Q70 55 86 50',False),(3,4,'M86 50Q107 44 109 12',True)]
assert [(a,b) for a,b,*_ in edges]==[(1,2),(2,3),(3,4)]
assert [i for i,*_ in edges if i==3]==[3] and edges[-1][-1]
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#151515;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}p,h1,h2,ol{margin:0}h1{font-size:23pt;line-height:1.25}h2{font-size:13pt}.sub{font-size:13pt}.spec,footer{font-size:9pt}header{border-bottom:.37mm solid #333;margin-bottom:3mm;padding-bottom:2.2mm}.figure{display:grid;grid-template-columns:1fr 1fr;gap:5mm;align-items:center;margin:3mm 0;padding:2mm;border:.26mm solid #555}.figure svg{display:block;width:100%;height:94mm}.nodes{display:grid;gap:2mm}.node{display:flex;gap:2mm;align-items:start;border-bottom:.22mm solid #777;padding:1.8mm 0}.node:last-child{border-bottom:none}.node b{display:block;border:.23mm solid #555;border-radius:50%;min-width:6mm;height:6mm;line-height:5.6mm;text-align:center}.legend{font-size:9pt;margin:2mm 0 3mm}.play p{margin:1mm 0}.questions{padding-inline-start:5mm;margin:2mm 0 0}.questions li+li{margin-top:1mm}.fold{border-top:.32mm dashed #333;margin:6mm 0 2.7mm;padding-top:1.4mm;text-align:center;font-size:9pt}.key{margin:0 0 2mm}footer{margin-top:3mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 n=lambda i:str(i).translate(str.maketrans('1234','١٢٣٤')) if l=='ar' else str(i)
 dashed_attr='stroke-dasharray="2.8 2.6"'
 segments=''.join(f'<path d="{d}" fill="none" stroke="#222" stroke-width="1.45" {dashed_attr if dash else ""} marker-end="url(#tip)"/>' for a,b,d,dash in edges)
 marks=''.join(f'<circle cx="{x}" cy="{y}" r="5.4" fill="#fff" stroke="#222" stroke-width="1.12"/><text x="{x}" y="{y+1.8}" text-anchor="middle">{n(i)}</text>' for i,(x,y) in points.items())
 svg=f'''<svg viewBox="0 0 125 154" xmlns="http://www.w3.org/2000/svg" role="presentation" direction="ltr"><defs><marker id="tip" viewBox="0 0 10 10" refX="21" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#222"/></marker></defs>
 <g stroke="#444" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" fill="none">
 <path d="M8 105h110m-106 6h3m5 22h4m11 5h3m52-26h3m7 25h5m5-17h3m-34 11h4"/>
 <path d="M50 105L48 58M56 105L56 57Q63 49 72 47m-19 15Q62 74 70 77"/>
 <path d="M50 64Q42 46 25 47Q22 68 50 69m4-13Q62 37 99 44Q88 66 57 61m-1-3Q56 46 45 30Q35 38 47 55m13 12Q70 68 84 81Q76 89 65 83Q59 78 56 73"/>
 <path d="M48 104Q39 116 19 123m22-11Q37 126 27 135M53 105q-2 17-15 41m11-25q1 13 5 18M55 105q8 25 32 35m-25-19q-1 18 8 25m-10-28q17 13 33 9"/>
 </g>{segments}
 <g fill="#171717" font-family="Noto Sans Arabic,Noto Sans,sans-serif" font-size="5.1">{marks}</g></svg>'''
 cards=''.join(f'<div class="node"><b>{n(i)}</b><p>{t[k]}</p></div>' for i,k in enumerate(('roots','stem','leaf','air'),1))
 q=''.join(f'<li>{t[k]}</li>' for k in ('q1','q2','q3'))
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="spec">{t['instructions']}</p></header>
<p>{t['scope']}</p><div class="figure">{svg}<div class="nodes">{cards}</div></div><p class="legend">{t['review']}</p>
<section class="play"><h2>{t['ask']}</h2><p>{t['play']}</p><ol class="questions">{q}</ol></section>
<p class="fold">{t['fold']}</p><p class="key">{t['answers']}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
