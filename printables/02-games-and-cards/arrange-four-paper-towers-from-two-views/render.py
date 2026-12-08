from pathlib import Path
from html import escape
from itertools import permutations
import json,re
D=Path(__file__).resolve().parent
all_rows=list(permutations((1,2,3,4)))
def seen(row):
    best=0;out=[]
    for n in row:
        if n>best:best=n;out.append(n)
    return out
def clues(row):return (len(seen(row)),len(seen(row[::-1])))
samples=((2,2,1,2),(3,2,3,2))
ans=[]
for L,R,k,v in samples:
    matches=[row for row in all_rows if clues(row)==(L,R) and row[k]==v]
    assert len(matches)==1
    ans.append(matches[0])
assert ans==[(3,2,4,1),(1,3,4,2)]
ex=(2,1,4,3)
assert seen(ex)==[2,4] and seen(ex[::-1])==[3,4]
def row(i,pair,ns):
    a,b=pair
    cells=''.join(f'<span>{escape(str(n)) if n else "?"}</span>' for n in ns)
    return f'<div class="one" dir="ltr"><b>{i}</b><div class="lane"><span>{a} →</span>{cells}<span>← {b}</span></div></div>'
def example():
    vals=''.join(f'<div class="bar"><div style="height:{7*n}mm"></div><span>{n}</span></div>' for n in ex)
    return f'<div class="example" dir="ltr"><b>2 →</b>{vals}<b>← 2</b></div>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.6pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.17}h2{font-size:12pt;margin-bottom:1mm}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:2mm}.small,footer{font-size:9.5pt}.example{display:grid;grid-template-columns:1fr repeat(4,1fr) 1fr;width:120mm;max-width:100%;margin:3mm auto 4mm;align-items:end;gap:2mm;text-align:center}.bar{display:flex;flex-direction:column;align-items:center;gap:1mm}.bar div{width:13mm;border:.45mm solid #333;background:#f3f3f3}.example b{align-self:center}.lane{display:grid;grid-template-columns:1fr repeat(4,1fr) 1fr;gap:1mm;align-items:center;text-align:center}.lane span{min-width:10mm;white-space:nowrap;font-size:14pt}.lane span:nth-child(n+2):nth-child(-n+5){border:.3mm solid #555;border-radius:1.2mm;padding:1.5mm 0;font-weight:700}.one{margin:2.5mm auto 0;width:135mm;max-width:100%;text-align:center}.one>b{font-size:10pt}.key{margin-top:5mm;border-top:.35mm dashed #555;padding-top:3mm}.key .one{display:inline-grid;width:81mm;margin-inline-end:2mm}.key .lane span{font-size:10.8pt}.key .lane span:nth-child(n+2):nth-child(-n+5){padding:.85mm 0}.again{margin-top:4mm}footer{border-top:.25mm solid #777;margin-top:4mm;padding-top:1.5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.46}"""
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==10
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i]);return re.sub(r'A4|[1-4]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    examples=''.join(row(lbl,(L,R),[v if n==k else 0 for n in range(4)]) for lbl,(L,R,k,v) in zip('AB',samples))
    keys=''.join(row(lbl,clues(a),a) for lbl,a in zip('AB',ans))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p>{example()}<h2>{e(5)}</h2><p>{e(6)}</p>{examples}<section class="key"><h2>{e(7)}</h2><div dir="ltr">{keys}</div></section><p class="again"><b>{e(8)}:</b> {e(9)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['logic','perspective','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,t in v.items():meta[k+'_'+l]=t
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
