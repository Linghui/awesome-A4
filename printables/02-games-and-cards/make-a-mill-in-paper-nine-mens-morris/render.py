from pathlib import Path
from html import escape
from itertools import combinations
import json,re
D=Path(__file__).resolve().parent
rings=[[(c+x*r,c+y*r) for x,y in ((-1,-1),(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0))] for c in (51,) for r in (44,31,17)]
edges={frozenset((r[i],r[(i+1)%8])) for r in rings for i in range(8)}
edges|={frozenset((rings[j][i],rings[j+1][i])) for j in (0,1) for i in (1,3,5,7)}
mills={frozenset((r[i],r[(i+1)%8],r[(i+2)%8])) for r in rings for i in (0,2,4,6)}
mills|={frozenset(r[i] for r in rings) for i in (1,3,5,7)}
def supports(own):return {m for m in mills if m<=own}
def targets(other):
 s=supports(other); protected=set().union(*s)
 return other-protected or other
def slide(a,b,own,other):
 return a in own and b not in own|other and frozenset((a,b)) in edges
def lost(own,other):
 return len(own)<3 or not any(slide(a,b,own,other) for a in own for b in set().union(*edges))
def choose_end(own,other,slides):
 return 'loss' if lost(own,other) else ('draw' if slides>=40 else 'continue')
A,B,C=rings[0][:3]
assert len(set().union(*edges))==24 and len(edges)==32 and len(mills)==16
assert not supports({A,C}) and supports({A,B,C})=={frozenset((A,B,C))}
protected=set(rings[0][2:5]); outside=rings[1][0]
assert targets(protected|{outside})=={outside} and targets(protected)==protected
assert not slide(A,rings[1][0],{A},set())
assert slide(A,B,{A},set())
assert choose_end({A,B},{C},40)=='loss' and choose_end({A,B,C},set(),40)=='draw'
def art():
 s=[]
 for ab in sorted([sorted(e) for e in edges]):
  (a,b),(c,d)=ab
  s.append(f'<path d="M{a} {b}L{c} {d}" stroke="#555" stroke-width=".51"/>')
 for x,y in sorted(set().union(*edges)):
  s.append(f'<circle cx="{x}" cy="{y}" r="1.55" fill="#222"/>')
 s.extend(['<rect x="112" y="22" width="53" height="38" rx="2" fill="none" stroke="#666" stroke-width=".38"/>','<path d="M118 36h41" fill="none" stroke="#555" stroke-width=".66"/>','<circle cx="120" cy="36" r="3.15" fill="white" stroke="#222" stroke-width=".85"/>','<circle cx="158" cy="36" r="3.15" fill="white" stroke="#222" stroke-width=".85"/>','<circle cx="139" cy="36" r="3.15" fill="white" stroke="#222" stroke-width=".64" stroke-dasharray="1.1 .7"/>','<path d="M139 53v-11m-2 2 2-2 2 2" fill="none" stroke="#222" stroke-width=".77" stroke-linejoin="round"/>'])
 return '<svg xmlns="http://www.w3.org/2000/svg" direction="ltr" viewBox="0 2 172 100" aria-hidden="true">'+''.join(s)+'</svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:11.5pt/1.38 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:3mm}header p,p+p{margin-top:2.5mm}footer,.small{font-size:9.4pt}svg{display:block;direction:ltr;width:100%;height:103mm;margin:3mm 0}.key{border-top:.35mm dashed #555;padding-top:2.5mm;margin-top:3mm}footer{margin-top:3mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.48}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header>{art()}<p>{e(2)}</p><p>{e(3)}</p><p>{e(4)}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
