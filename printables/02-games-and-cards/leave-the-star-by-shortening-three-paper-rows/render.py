from pathlib import Path
from html import escape
from functools import cache
import json,re
D=Path(__file__).resolve().parent
def moves(s):
    for r,n in enumerate(s):
        for c in range(1,n+1):
            if (r,c)!=(0,1):
                yield (r,c),tuple(x if i<r else min(x,c-1) for i,x in enumerate(s))
@cache
def win(s):
    return any(not win(t) for _,t in moves(s))
assert [a for a,t in moves((4,4,4)) if not win(t)]==[(1,3)]
assert dict(moves((4,4,4)))[(1,3)]==(4,2,2)
def picture():
    els=[]
    def label(x,y,s,z=4):els.append(f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="middle">{s}</text>')
    for c in range(1,5):label(14+14*(c-.5),8,c)
    for r,k in enumerate('ABC'):
        y=11+16*r
        label(8,y+10,k);label(88,y+10,k)
        for c in range(4):
            x=14+14*c
            els.append(f'<rect x="{x}" y="{y}" width="14" height="16" fill="none" stroke="#222" stroke-width=".45"/>')
            if (r,c)==(0,0):label(x+7,y+10,'★',6)
        for i in range(5):
            x=98+15*i
            els.append(f'<circle cx="{x}" cy="{y+8}" r="5.8" fill="none" stroke="#333" stroke-width=".4"/>')
            label(x,y+9.4,i)
    return '<svg viewBox="0 0 169 62" dir="ltr" direction="ltr" xmlns="http://www.w3.org/2000/svg"><g font-family="DejaVu Sans, sans-serif">'+''.join(els)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;background:white;font:12pt/1.45 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:4mm}h1{font-size:25pt;line-height:1.24}p+p,h1+p{margin-top:1.8mm}.small,footer{font-size:9.3pt}svg{display:block;width:100%;height:68mm;direction:ltr;margin:3mm 0}.worked{border:.3mm dashed #555;padding:2.5mm;margin-top:3mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.54}'''
for f in sorted((D/'translations').glob('*.json')):
    l=f.stem;v=json.loads(f.read_text());assert len(v)==7
    def e(i):
        s=escape(v[i])
        return re.sub(r'A4|[ABC][0-9]?|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{picture()}<p>{e(4)}</p><p class="worked">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · Chomp · CC0 1.0</bdi></footer></main></html>\n''')
