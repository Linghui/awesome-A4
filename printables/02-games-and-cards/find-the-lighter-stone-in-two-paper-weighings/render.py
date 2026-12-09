from pathlib import Path
from html import escape
from string import ascii_uppercase
import itertools, json, re

D=Path(__file__).resolve().parent
letters=ascii_uppercase[:9]
groups=[letters[i:i+3] for i in (0,3,6)]
def weigh(secret,left,right):
    assert len(left)==len(right) and not set(left)&set(right)
    return 0 if secret in left else 1 if secret in right else 2
routes={}
for secret in letters:
    a=weigh(secret,*groups[:2])
    g=groups[a]
    b=weigh(secret,g[0],g[1])
    assert g[b]==secret
    routes[(a,b)]=secret
assert set(routes)==set(itertools.product(range(3),repeat=2))

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#202020;background:#fff;font:12pt/1.44 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:26pt;line-height:1.16}h2{font-size:12pt;font-weight:700;margin-bottom:1mm}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:2mm}.small,footer{font-size:9.5pt}.groups,.results{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}.groups{margin:4mm 0 2mm}.triplet{display:flex;justify-content:space-around;border:.35mm solid #444;border-radius:2.5mm;padding:2.5mm 1.5mm;font-size:17pt;font-weight:700}.pans{display:grid;grid-template-columns:1fr 1fr;gap:14mm;margin:3mm 8mm 2mm;text-align:center}.pans p{font-size:10pt}.pan{height:9mm;width:100%;display:block}.results{text-align:center;margin:2mm 0 4mm}.results span{border:.3mm solid #777;border-radius:2mm;padding:1.5mm 1mm;font-size:10pt}.roles{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:4mm}.roles article{padding:3mm;border:.35mm solid #777;border-radius:2mm}.key{border-top:.35mm dashed #555;margin-top:6mm;padding-top:4mm}.key p+p,.again{margin-top:2mm}footer{border-top:.2mm solid #777;margin-top:5mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.48}"""
pan="""<svg class="pan" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 30" aria-hidden="true"><path d="M 5,6 H165 Q143,23 85,23 Q27,23 5,6 Z" fill="none" stroke="#353535" stroke-width="2"/></svg>"""
board=''.join('<div class="triplet">'+''.join(f'<bdi>{v}</bdi>' for v in group)+'</div>' for group in groups)
locale=['en','zh','es','fr','sw','pt','ar']
i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text())
    assert len(v)==19
    def e(i):
        s=escape(v[i])
        return re.sub(r'(?<![A-Za-z])(?:A4|[A-I]{1,3})(?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    p=D/'editions'/l
    p.mkdir(parents=True,exist_ok=True)
    direction='rtl' if l=='ar' else 'ltr'
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{direction}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(17)}</p></header><p>{e(18)}</p><div class="groups" dir="ltr">{board}</div><div class="pans" dir="ltr"><div>{pan}<p dir="{direction}">{e(12)}</p></div><div>{pan}<p dir="{direction}">{e(13)}</p></div></div><div class="results" dir="ltr"><span dir="{direction}">{e(14)}</span><span dir="{direction}">{e(15)}</span><span dir="{direction}">{e(16)}</span></div><section class="roles"><article><h2>{e(2)}</h2><p>{e(3)}</p></article><article><h2>{e(4)}</h2><p>{e(5)}</p></article></section><section class="key"><h2>{e(6)}</h2><p>{e(7)}</p><p><strong>{e(8)}:</strong> {e(9)}</p></section><p class="again"><strong>{e(10)}:</strong> {e(11)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[17])
meta=dict(id=D.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['deduction','logic','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,t in v.items():meta[k+'_'+l]=t
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
