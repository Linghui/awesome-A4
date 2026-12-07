from pathlib import Path
from html import escape
import json, math, re
DIR=Path(__file__).resolve().parent
COORD={i:(r,c) for i,(r,c) in enumerate(((r,c) for r in range(4) for c in range(r+1)),1)}
REV={rc:i for i,rc in COORD.items()}
DIRECTIONS=((0,1),(0,-1),(1,1),(1,0),(-1,-1),(-1,0))
LINES={}
JUMPS=set()
for i,(r,c) in COORD.items():
 for dr,dc in DIRECTIONS:
  v=REV.get((r+dr,c+dc)); w=REV.get((r+2*dr,c+2*dc))
  if v:
   LINES[tuple(sorted((i,v)))]=True
   if w:JUMPS.add((i,v,w))
assert len(LINES)==18 and len(JUMPS)==18
xy={i:(75+44*(c-r/2),10+44*r*math.sqrt(3)/2) for i,(r,c) in COORD.items()}
for i,j,k in JUMPS:
 assert all(math.isclose(2*y,x+z) for x,y,z in zip(xy[i],xy[j],xy[k]))
ANS={2:((7,4,2),(1,2,4),(6,3,1),(4,5,6),(10,6,3),(1,3,6),(8,9,10),(10,6,3)),
     4:((1,2,4),(6,3,1),(7,4,2),(1,2,4),(9,8,7),(7,4,2),(2,5,9),(10,9,8))}
for gap,moves in ANS.items():
 occupied=set(COORD)-{gap}
 for i,j,k in moves:
  assert (i,j,k) in JUMPS and i in occupied and j in occupied and k not in occupied
  occupied=occupied-{i,j}|{k}
 assert occupied==({3} if gap==2 else {8})
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:10pt/1.36 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.46}header{padding-bottom:1.7mm;border-bottom:.3mm solid #444}h1,h2,p,ol{margin:0}h1{font-size:20.5pt;line-height:1.24}h2{font-size:11pt}ol{padding-inline-start:4.5mm}.spec,footer{font-size:8.6pt}svg{display:block;max-width:100%;direction:ltr}.figure{display:grid;grid-template-columns:111mm 1fr;gap:4mm;margin:2mm 0;align-items:center}.figure aside{border:.25mm solid #444;padding:2mm}.figure aside svg{width:100%;height:19mm}.board{width:110mm;height:108mm}.play li{margin-bottom:.55mm}.strip{margin-top:1.7mm;border-top:.32mm dashed #444;padding-top:1.4mm}.tiles{height:30mm;width:97%}.answers{margin-top:1.25mm;font-size:9pt}.answers p{margin-bottom:.7mm}.sequence{white-space:nowrap}footer{margin-top:1mm}footer a{color:inherit}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}"""
for f in sorted((DIR/'translations').glob('*.json')):
 l=f.stem;t={k:escape(v) for k,v in json.loads(f.read_text()).items()}
 digits=lambda s:s.translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else s
 bidi=lambda s:f'<bdi dir="ltr">{digits(s)}</bdi>'
 iso=lambda s:re.sub(r'A4|[0-9]+',lambda m:m[0] if m[0]=='A4' else bidi(m[0]),s) if l=='ar' else s
 coords=lambda i:' '.join(f'{u:.2f}' for u in xy[i])
 lines=''.join(f'M{coords(i)}L{coords(j)}' for i,j in LINES)
 nodes=''.join(f'<circle cx="{x}" cy="{y:.2f}" r="7" fill="white" stroke="#222" stroke-width=".75"/><text x="{x}" y="{y+2.25:.2f}" text-anchor="middle" font-size="6.2">{digits(str(i))}</text>' for i,(x,y) in xy.items())
 labels=''.join(f'<text x="{x}" y="24" font-size="5.5" text-anchor="middle">{digits(str(i))}</text>' for i,x in [(7,11),(4,35),(2,59)])
 cue=f'<svg viewBox="0 0 70 27" xmlns="http://www.w3.org/2000/svg" aria-label="{t["demo"]}"><path d="M11 15H59" fill="none" stroke="#777" stroke-width=".5"/><path d="M11 7Q35 -3 59 7l-5 -.3m5 .3l-2 -3.4" fill="none" stroke="#222" stroke-width=".77"/><circle cx="11" cy="15" r="4" fill="#444"/><circle cx="35" cy="15" r="4" fill="#444"/><circle cx="59" cy="15" r="4" fill="white" stroke="#444" stroke-width=".7"/>{labels}</svg>'
 # One straight dashed cut above/under a row of nine individually cuttable squares.
 tiles=''.join(f'<rect x="{i*19.2+2}" y="3" width="17" height="17" fill="none" stroke="#333" stroke-width=".42" stroke-dasharray="1.6 .9"/><circle cx="{i*19.2+10.5}" cy="11.5" r="4.35" fill="none" stroke="#333" stroke-width="1.1"/>' for i in range(9))
 key=''.join(f'<p>{iso(t["gap"+str(gap)])} <span class="sequence">{bidi(" · ".join(f"{a}→{b}" for a,_,b in moves))}</span></p>' for gap,moves in ANS.items())
 o=DIR/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p>{t['summary']}</p><p class="spec">{iso(t['instructions'])}</p></header>
<div class="figure"><svg class="board" viewBox="0 0 150 134" xmlns="http://www.w3.org/2000/svg" aria-label="{t['board']}"><path d="{lines}" fill="none" stroke="#555" stroke-width=".62"/>{nodes}</svg>
<aside><h2>{t['demo']}</h2>{cue}<p>{iso(t['example'])}</p></aside></div>
<h2>{t['play']}</h2><ol class="play">{''.join('<li>'+iso(t[k])+'</li>' for k in ('setup','move','end','pair'))}</ol>
<h2 class="strip">{t['cut']}</h2><svg class="tiles" viewBox="0 0 176 23" xmlns="http://www.w3.org/2000/svg" aria-label="{t['cut']}">{tiles}</svg>
<div class="answers"><h2>{t['answers']}</h2>{key}</div>
<footer><bdi dir="ltr"><a href="https://cs.uwaterloo.ca/journals/JIS/VOL11/Bell/bell2.html">George I. Bell · 2008</a> · AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
