from pathlib import Path
from html import escape
import json,re,itertools
D=Path(__file__).resolve().parent
P={i:(30+43*((i-1)%3),23+43*((i-1)//3)) for i in range(1,10)}
E={(i,j) for i,j in itertools.combinations(P,2) if max(abs(a-b) for a,b in zip(P[i],P[j]))==43}
L=[{1,2,3},{4,5,6},{7,8,9},{1,4,7},{2,5,8},{3,6,9},{1,5,9},{3,5,7}]
def wins(piece):return any(line<=piece for line in L)
def slide(states,turn,src,dest):
 a,b=states
 assert src in states[turn] and dest not in a|b and tuple(sorted((src,dest))) in E
 states[turn].remove(src);states[turn].add(dest)
assert len(E)==20
s=[set(),set()]
for i,n in enumerate((1,3,5,6,8,7)):
 assert n not in s[0]|s[1] and not any(map(wins,s))
 s[i%2].add(n)
assert not any(map(wins,s))
slide(s,0,8,9);assert wins(s[0]) and not wins(s[1])
# Legal move exists at every non-winning six-piece position. Test all labelled states.
for a_tuple in itertools.combinations(P,3):
 a=set(a_tuple)
 for b_tuple in itertools.combinations(set(P)-a,3):
  b=set(b_tuple); empty=set(P)-a-b
  if wins(a) or wins(b):continue
  for side in (a,b):
   assert any(tuple(sorted((i,j))) in E for i in side for j in empty)
# Reachable looping fixture: no early wins, draw after 12 individual slides.
s=[{1,2,4},{3,6,7}]
loop=((1,5),(7,8),(5,1),(8,7))
for i,(src,dest) in enumerate(loop*3):
 slide(s,i%2,src,dest);assert not any(map(wins,s))
assert s==[{1,2,4},{3,6,7}]
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#191919;font:10.5pt/1.39 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.52}header{padding-bottom:2mm;border-bottom:.32mm solid #444}h1,h2,p,ol{margin:0}h1{font-size:21pt;line-height:1.25}h2{font-size:11.5pt}ol{padding-inline-start:5mm;margin:1.8mm 0 0}li{margin-bottom:.6mm}svg{display:block;margin:auto;max-width:100%;direction:ltr}.board{width:118mm;height:106mm}.tokens{width:179mm;height:32mm}.spec,footer,.extra{font-size:9pt}.cut{margin-top:1mm;padding-top:1.1mm;border-top:.28mm dashed #555}.example{margin:1.7mm 0;padding:1.25mm 2mm;border:.25mm solid #666}footer{margin-top:1mm}footer a{color:inherit}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;t={k:escape(v) for k,v in json.loads(f.read_text()).items()}
 digits=lambda st:st.translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else st
 iso=lambda s:re.sub(r'A4|X|O|[0-9]+(?:\s*→\s*[0-9]+)?',lambda m:f'<bdi dir="ltr">{digits(m[0]) if m[0][0].isdigit() else m[0]}</bdi>',s) if l=='ar' else s
 paths=''.join(f'M{P[i][0]} {P[i][1]}L{P[j][0]} {P[j][1]}' for i,j in sorted(E))
 nodes=''.join(f'<circle cx="{x}" cy="{y}" r="5.3" fill="white" stroke="#222" stroke-width=".85"/><text x="{x}" y="{y+1.6}" text-anchor="middle" font-size="4.4">{digits(str(i))}</text>' for i,(x,y) in P.items())
 cells=''.join(f'<rect x="{i*27+5}" y="4" width="23" height="23" fill="none" stroke="#333" stroke-width=".48" stroke-dasharray="1.6 .9"/><text x="{i*27+16.5}" y="20.8" text-anchor="middle" font-family="sans-serif" font-size="16">{"X" if i<3 else "O"}</text>' for i in range(6))
 out=D/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p>{t['summary']}</p><p class="spec">{iso(t['instructions'])}</p></header>
<svg class="board" viewBox="0 8 146 117" xmlns="http://www.w3.org/2000/svg" aria-label="{t['board']}"><path d="{paths}" fill="none" stroke="#555" stroke-width=".65"/>{nodes}</svg>
<h2>{t['play']}</h2><ol>{''.join(f"<li>{iso(t[k])}</li>" for k in ('setup','place','move','win','limit'))}</ol>
<p class="example">{iso(t['example'])}</p>
<h2 class="cut">{t['cut']}</h2>
<svg class="tokens" viewBox="0 0 166 31" xmlns="http://www.w3.org/2000/svg" aria-label="{t['pieces']}">{cells}</svg>
<p class="extra">{t['credit']}</p><footer><bdi dir="ltr"><a href="https://repository.si.edu/handle/10088/91716">Culin 1907</a> · <a href="https://doi.org/10.1515/rmm-2017-0016">Larsson &amp; Rocha 2017</a> · AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
