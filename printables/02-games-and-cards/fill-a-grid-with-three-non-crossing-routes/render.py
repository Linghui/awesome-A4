from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
boards=[(4,[(6,1),(14,0),(7,2)],[(6,5,1),(14,15,11,10,9,13,12,8,4,0),(7,3,2)]),(5,[(8,16),(19,9),(12,4)],[(8,7,6,11,16),(19,24,23,18,13,14,9),(12,17,22,21,20,15,10,5,0,1,2,3,4)])]
def solve(n,t):
    N=n*n
    adj=[[b for b in range(N) if abs(a//n-b//n)+abs(a%n-b%n)==1] for a in range(N)]
    endpoints=sum(1<<c for e in t for c in e)
    def paths(a,b):
        ban=endpoints^((1<<a)|(1<<b))
        def walk(v,route,mask):
            if v==b:yield route,mask;return
            for y in adj[v]:
                if not ((mask|ban)>>y)&1:yield from walk(y,route+(y,),mask|(1<<y))
        return list(walk(a,(a,),1<<a))
    options=[paths(a,b) for a,b in t]
    order=sorted(range(3),key=lambda i:len(options[i]))
    def pick(i,m,s):
        if i==3:
            if m==(1<<N)-1:yield [s[k] for k in range(3)]
            return
        k=order[i]
        for route,b in options[k]:
            if not m&b:yield from pick(i+1,m|b,{**s,k:route})
    return list(pick(0,0,{}))
for n,t,answer in boards:assert solve(n,t)==[answer]
assert list(reversed(boards[0][2][1]))[:2]==[0,4]
def grid(idx,shown=False):
    n,t,path=boards[idx];p=15;z=(n+1)*p
    def pt(k):return ((k%n)*p+p,(k//n)*p+p)
    marks=''
    for i in range(n+1):
        q=p/2+p*i;s=p/2;end=z-p/2
        marks+=f'<path d="M{s} {q}H{end} M{q} {s}V{end}" fill="none" stroke="#777" stroke-width=".48"/>'
    if shown:
        for route in path:
            marks+=f'<polyline points="{" ".join(f"{x},{y}" for x,y in map(pt,route))}" fill="none" stroke="#202020" stroke-width="2.15" stroke-linecap="round" stroke-linejoin="round"/>'
    for i,ab in enumerate(t,1):
        for k in ab:
            x,y=pt(k);marks+=f'<circle cx="{x}" cy="{y}" r="3.7" fill="#fff" stroke="#333" stroke-width=".6"/><text x="{x}" y="{y+1.6}" text-anchor="middle" font-size="4.7" font-weight="bold">{i}</text>'
    return f'<div class="board" dir="ltr"><b>{"AB"[idx]}</b><svg viewBox="0 0 {z} {z}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{marks}</svg></div>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.6pt/1.38 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.14}h2{font-size:11.8pt;margin-bottom:1mm}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:3mm}header p{margin-top:1.5mm}.small,footer{font-size:9.4pt}.how{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.how section{border:.32mm solid #555;border-radius:1.8mm;padding:2.6mm}.boards{display:flex;justify-content:center;gap:8mm;margin:3mm 0}.board{text-align:center}.board svg{display:block;width:65mm;height:65mm}.hint{border-top:.3mm solid #666;padding-top:2.5mm}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}.key .board svg{width:39mm;height:39mm}.key .boards{margin:1mm 0 2mm}footer{border-top:.25mm solid #777;margin-top:3mm;padding-top:1.5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.44}"""
locales=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locales:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==11
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i]);return re.sub(r'A4|[AB12]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><div class="how"><section><h2>{e(3)}</h2><p>{e(4)}</p></section><section><h2>{e(5)}</h2><p>{e(6)}</p></section></div><div class="boards" dir="ltr">{grid(0)}{grid(1)}</div><section class="hint"><h2>{e(7)}</h2><p>{e(8)}</p></section><section class="key"><h2>{e(9)}</h2><p>{e(10)}</p><div class="boards" dir="ltr">{grid(0,True)}{grid(1,True)}</div></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['logic','cooperative','reusable'],created_at='2026-12-09',languages=locales,i18n=i18n)
for l,v in i18n.items():
    for k,s in v.items():meta[k+'_'+l]=s
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
