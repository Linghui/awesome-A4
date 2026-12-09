from pathlib import Path
from html import escape
import json
p=Path(__file__).resolve().parent
data={l:json.loads((p/'translations'/f'{l}.json').read_text()) for l in ('en','zh','es','fr','sw','pt','ar')}
# The large tree sits beside the Y junction at (60,43).
art=[
 '<path d="M60 75V43L36 30L20 30 M60 43L80 32L103 32 M67 63V30 M56 27C50 19 56 10 65 12C69 5 80 7 82 16C88 21 82 31 75 31H61Z M35 42v14 M27 42V28 M93 45v13" fill="none"/><circle cx="60" cy="43" r="1.8" fill="#222"/>',
 '<path d="M51 9L70 33L51 53L32 33Z M51 9V53 M32 33H70 M51 53Q63 58 60 66Q57 74 72 76 M62 63l6 -3m-6 3 5 4 M17 26q8 -6 16 -4 M68 16q13 -3 24 1" fill="none"/>',
 '<path d="M21 48H46L42 67H26Z M65 43H99L94 67H70Z M34 48V36q-8 -10 -15 -12q1 10 15 13q3 -18 12 -24q4 14 -12 24 M82 43V31q-11 -16 -24 -17q5 12 24 18q6 -12 16 -13q-3 10 -16 14 M15 67H105" fill="none"/>'
]
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:11.5pt/1.43 'Noto Sans',sans-serif}main{padding:14mm 15mm;width:210mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.18}h2{font-size:12pt}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:4mm}h1+p,p+p{margin-top:1.8mm}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:5mm 0}.card{border:.28mm solid #555;padding:2.5mm}.card svg{display:block;width:100%;height:43mm}.example{padding-top:4mm;border-top:.3mm dashed #555}.example p{margin-top:1.4mm}footer{font-size:9pt;margin-top:4mm}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.53}"""
i18n={}
for l,v in data.items():
 assert len(v)==10
 def e(i):return escape(v[i])
 cards=''.join(f'<article class="card"><h2>{e(5+i)}</h2><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 118 80" role="img" aria-label="{escape(v[5+i],quote=True)}" stroke="#222" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{shape}</svg></article>' for i,shape in enumerate(art))
 d=p/'editions'/l;d.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 (d/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{e(0)}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p><div class="cards">{cards}</div><section class="example"><h2>{e(8)}</h2><p>{e(9)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category="02-games-and-cards",license="CC0-1.0",pages=1,orientation="portrait",print_mode="single-sided",tools_needed=[],ink_friendly=True,tags=["creative feedback","conversation","family games","reusable"],created_at="2026-12-09",languages=list(data),i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
