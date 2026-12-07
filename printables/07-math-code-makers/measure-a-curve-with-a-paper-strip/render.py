from pathlib import Path
from html import escape
import json,math,re
D=Path(__file__).resolve().parent
R=32
P=[(85+R*math.cos(math.pi-j*math.pi/4),43-R*math.sin(math.pi-j*math.pi/4)) for j in range(5)]
assert math.isclose(math.dist(P[0],P[4]),64)
large=[math.dist(P[a],P[b]) for a,b in [(0,2),(2,4)]]
small=[math.dist(a,b) for a,b in zip(P,P[1:])]
assert sum(map(round,large))==90 and sum(map(round,small))==96
assert 64<sum(large)<sum(small)<math.pi*R
def fig():
 dots=''.join(f'<circle cx="{x:.6f}" cy="{y:.6f}" r="0.8"/><text x="{x+[-4,-3,0,3,4][j]:.6f}" y="{y+([5,-3,-3,-3,5][j]):.6f}" text-anchor="middle" stroke="none" fill="#111">{chr(65+j)}</text>' for j,(x,y) in enumerate(P))
 return f'''<svg class="curve" viewBox="0 0 170 54" role="presentation" xmlns="http://www.w3.org/2000/svg" direction="ltr">
<path d="M53 43 A32 32 0 0 1 117 43" fill="none" stroke="#222" stroke-width=".48"/>
<path d="M53 43 H117" fill="none" stroke="#333" stroke-width=".31" stroke-dasharray="2 1.4"/>
<g fill="#111" font-size="3.7" font-family="sans-serif">{dots}</g></svg>'''
def scale():
 ticks=''.join(f'<path d="M{x+12} 10 V{5 if x%10==0 else (6.5 if x%5==0 else 8)}"/>' for x in range(71))
 labels=''.join(f'<text x="{x+12}" y="15" text-anchor="middle">{x}</text>' for x in range(0,71,10))
 return f'''<svg class="scale" viewBox="0 0 100 18" xmlns="http://www.w3.org/2000/svg" role="presentation" direction="ltr"><g fill="none" stroke="#222" stroke-width=".23"><path d="M12 10 H82"/>{ticks}</g><g font-size="3.1" fill="#111" font-family="sans-serif">{labels}<text x="87" y="15">mm</text></g></svg>'''
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.55}h1,p{margin:0}h1{font-size:22pt;line-height:1.25}header{padding-bottom:2mm;margin-bottom:3mm;border-bottom:.4mm solid #333}.sub{font-size:13pt}.print,footer{font-size:9pt}.read{margin:2mm 0}.curve,.scale{display:block;margin:2mm auto}.curve{width:170mm;height:54mm}.scale{width:100mm;height:18mm}.ex{display:flex;gap:5mm;align-items:end;justify-content:space-between;min-height:18mm;padding:2mm 0;border-top:.22mm solid #999}.answer{width:42mm;height:5mm;border-bottom:.24mm solid #444;flex:none}.fold{border-top:.32mm dashed #444;padding-top:2mm;margin-top:7mm;font-size:9pt;text-align:center}.key{margin:4mm 0 2mm;font-weight:600}footer{margin-top:4mm}html[lang=zh] .key,html[lang=zh] h1{font-weight:400}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;t={k:escape(v) for k,v in json.loads(f.read_text()).items()}
 def isolate(s):
  return re.sub(r'\b([A-E]|A4|0)\b',r'<bdi dir="ltr">\1</bdi>',s) if l=='ar' else s
 label,fold=(isolate(x) for x in t['labels'].split('·',1))
 e=''.join(f'<div class="ex"><p>{isolate(t[k])}</p><span class="answer"></span></div>' for k in ('long','short','straight'))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{isolate(t['instructions'])}</p></header>
<p>{t['tools']}</p><p class="read">{isolate(t['use'])}</p>{fig()}{e}{scale()}<p class="print" style="text-align:center">{label}</p><p class="fold">{fold}</p>
<p class="key">{isolate(t['key'])}</p><p>{t['explain']}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
