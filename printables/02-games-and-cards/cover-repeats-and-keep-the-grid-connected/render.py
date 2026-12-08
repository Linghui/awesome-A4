from pathlib import Path
from html import escape
from itertools import combinations
import json,re
D=Path(__file__).resolve().parent
A=(2,2,3,4,2,3,4,4,2,4,3,2,4,1,2,3)
B=(2,2,3,1,2,3,2,1,3,4,1,2,3,1,3,3)
pts=set(range(16));nbr={i:{j for j in pts if abs(i//4-j//4)+abs(i%4-j%4)==1} for i in pts}
def connected(c):
    if not c:return False
    seen={next(iter(c))};front=seen.copy()
    while front:
        q=front.pop();new=(nbr[q]&c)-seen;seen|=new;front|=new
    return seen==c
def masks():
    for b in range(1<<16):
        h={i for i in pts if b>>i&1}
        if not any(nbr[i]&h for i in h) and connected(pts-h):yield h
def solve(g,pool):
    repeats=[{i,j} for i,j in combinations(sorted(pts),2) if (i//4==j//4 or i%4==j%4) and g[i]==g[j]]
    return [h for h in pool if all(h&x for x in repeats)]
pool=list(masks())
assert len(pool)==562
ans=[solve(g,pool) for g in (A,B)]
assert ans==[[{0,7,8,10}],[{0,3,6,12,14}]]
assert A[0]==A[4]==A[8]==2 and 4 not in ans[0][0]
def grid(label,g,hidden=()):
    return '<div class="puzzle" dir="ltr"><b>'+label+'</b><div class="grid">'+''.join(f'<span class="{("off" if i in hidden else "")}">{("×" if i in hidden else x)}</span>' for i,x in enumerate(g))+'</div></div>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#171717;font:11.4pt/1.38 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.14}h2{font-size:11.5pt;margin-bottom:1mm}header{border-bottom:.35mm solid #444;padding-bottom:2.5mm;margin-bottom:3mm}header p{margin-top:1.8mm}.small,footer{font-size:9.2pt}.brief{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-bottom:3mm}.brief section{border:.32mm solid #555;padding:3mm;border-radius:2mm}.two{display:flex;justify-content:center;gap:12mm;margin:2mm 0 3.5mm}.puzzle{width:53mm;text-align:center}.grid{display:grid;grid-template-columns:repeat(4,1fr);margin-top:1mm;border-top:.32mm solid #555;border-left:.32mm solid #555}.grid span{display:grid;place-content:center;border-right:.32mm solid #555;border-bottom:.32mm solid #555;height:11mm;font-size:17pt;line-height:1}.hint{padding:2.5mm 0;border-top:.3mm solid #555}.key{border-top:.35mm dashed #555;padding-top:2.5mm;margin-top:2mm}.key .puzzle{width:34mm}.key .grid span{height:7mm;font-size:11pt}.off{background:#ddd;color:#111;font-weight:bold}.replay{margin-top:2mm}footer{border-top:.25mm solid #777;margin-top:3mm;padding-top:1.5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.44}"""
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==13
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i])
        return re.sub(r'(?<![A-Za-z])(?:A4|A|2|×)(?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><div class="brief"><section><h2>{e(3)}</h2><p>{e(4)}</p></section><section><h2>{e(5)}</h2><p>{e(6)}</p></section></div><div class="two" dir="ltr">{grid('A',A)}{grid('B',B)}</div><section class="hint"><h2>{e(7)}</h2><p>{e(8)}</p></section><section class="key"><h2>{e(9)}</h2><p>{e(10)}</p><div class="two" dir="ltr">{grid('A',A,ans[0][0])}{grid('B',B,ans[1][0])}</div></section><p class="replay"><b>{e(11)}:</b> {e(12)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['logic','cooperative','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,t in v.items():meta[k+'_'+l]=t
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
