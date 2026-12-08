from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
moves=((0,-1),(1,0),(0,1),(-1,0))
def play(facing,turns):
 x=y=2; path=['C3']
 for t in turns:
  facing=(facing+t)%4;dx,dy=moves[facing];x+=dx;y+=dy
  assert 0<=x<5 and 0<=y<5
  path.append(chr(65+x)+str(1+y))
 return path
assert play(0,(1,-1))==['C3','D3','D2']
assert play(2,(1,-1))==['C3','B3','B4']
assert all(play(start,(a,b)) for start in range(4) for a in (-1,1) for b in (-1,1))
def art():
 s=['<defs><marker id="arrow" markerWidth="5" markerHeight="5" refX="4.5" refY="2.5" orient="auto-start-reverse"><path d="M.2 .25 L4.6 2.5 .2 4.75" fill="none" stroke="#242424" stroke-width=".66"/></marker></defs>']
 x0,y0,k=20,11,16
 for i in range(6):
  xx=x0+k*i;yy=y0+k*i
  s.append(f'<path d="M{xx} {y0}v80M{x0} {yy}h80" fill="none" stroke="#555" stroke-width=".43"/>')
  if i<5:s.extend((f'<text x="{xx+8}" y="7">{chr(65+i)}</text>',f'<text x="14" y="{yy+10}">{i+1}</text>'))
 s.extend(['<circle cx="60" cy="51" r="4.7" fill="none" stroke="#222" stroke-width="1.0"/><circle cx="60" cy="51" r="1.3" fill="#222"/>',
 '<path d="m76 29 1.5 4 4.3 .2-3.2 2.7 1.2 4.1-3.8-2.25-3.8 2.25 1.2-4.1-3.2-2.7 4.3-.2z" fill="none" stroke="#222" stroke-width=".69"/>',
 '<path d="M44 61a5.9 5.9 0 1 0 5 9.4 5.5 5.5 0 0 1-5-9.4Z" fill="none" stroke="#222" stroke-width=".7"/>',
 '<g fill="none" stroke="#222" stroke-width=".7" marker-end="url(#arrow)"><path d="M139 42v-20"/><path d="M139 56v20"/><path d="M132 49h-19"/><path d="M146 49h19"/></g>',
 '<text x="139" y="17">N</text><text x="139" y="84">S</text><text x="108" y="51">W</text><text x="169" y="51">E</text>'])
 return '<svg xmlns="http://www.w3.org/2000/svg" direction="ltr" viewBox="0 0 174 94" aria-hidden="true"><g font-size="4.9" text-anchor="middle" font-family="Noto Sans,sans-serif" fill="#252525">'+''.join(s)+'</g></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.6pt/1.40 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:25pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.5mm}svg{width:100%;height:99mm;display:block;direction:ltr;margin:3mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.48}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem; v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[A-E][1-5]|[NESW]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header>{art()}<p>{e(2)}</p><p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
