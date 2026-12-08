from pathlib import Path
from itertools import combinations
p=Path(__file__).parent
def distances(k, xs): return [abs(k-i) for i in xs]
def winners(xs,f):
    v={k:f(distances(k,xs)) for k in range(1,8)}
    return [k for k in v if v[k]==min(v.values())]
assert (winners([1,2,7],sum), winners([1,2,7],max))==([2],[4])
assert (winners([1,6,7],sum), winners([1,6,7],max))==([6],[4])
assert all(len(winners(xs,sum))==1 for xs in combinations(range(1,8),3))
def trail(starts):
    z=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 532 102" dir="ltr" aria-hidden="true"><path d="M41 46h450" stroke="#252525" stroke-width="2.4"/>']
    for i in range(1,8):
        x=41+75*(i-1)
        z.append(f'<circle cx="{x}" cy="46" r="19" fill="white" stroke="#222" stroke-width="2"/><text x="{x}" y="53" text-anchor="middle" font-size="20" fill="#171717">{i}</text>')
        if i in starts:
            z.append(f'<g transform="translate({x} 84)" fill="none" stroke="#222" stroke-width="2"><circle cy="-10" r="4"/><path d="M-8 5a8 8 0 0 1 16 0z"/></g>')
    return ''.join(z)+'</svg>'
css='''@page{size:A4;margin:16mm}body{margin:0;color:#151515;font:13pt/1.45 "Noto Sans",sans-serif}h1{font-size:25pt;line-height:1.15;margin:0 0 4mm;font-weight:500}h2{font-size:14pt;margin:0 0 1mm}p{margin:0 0 4mm}.small{font-size:11pt}.trial{border:1px solid #aaa;border-radius:2mm;padding:3mm 4mm;margin:4mm 0}.trial p{margin:0}svg{display:block;width:100%}footer{border-top:1px dashed #8c8c8c;margin-top:6mm;padding-top:4mm}footer p{margin:0 0 2mm}'''

import json
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; v=json.loads(f.read_text())
 title,sub,intro,r1,s1,play,r2,s2,key,ans,again=v
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 dr='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}html[lang=zh-Hans] :is(h1,h2,strong){{font-weight:400}}</style><h1>{title}</h1><p class="small">{sub}</p><p>{intro}</p><div class="trial"><h2>{r1}</h2>{trail([1,2,7])}<p>{s1}</p></div><p>{play}</p><div class="trial"><h2>{r2}</h2>{trail([1,6,7])}<p>{s2}</p></div><footer><p><strong>{key}</strong> {ans}</p><p class="small">{again}</p></footer></html>''')
