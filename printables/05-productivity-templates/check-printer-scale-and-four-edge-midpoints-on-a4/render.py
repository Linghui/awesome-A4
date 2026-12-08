from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
W,H=210,297
dist=(4,7,10,13,16)
def sheet():
    p=[]
    def line(a,b):p.append(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#111" stroke-width=".32"/>')
    def label(x,y,s):p.append(f'<text x="{x}" y="{y}" font-size="3.4" text-anchor="middle">{s}</text>')
    for i,d in enumerate(dist):
        x=W/2+(i-2)*12;y=H/2+(i-2)*12
        line((x-4,d),(x+4,d));label(x,22,d)
        line((x-4,H-d),(x+4,H-d));label(x,H-20,d)
        line((d,y-4),(d,y+4));label(22,y+.9,d)
        line((W-d,y-4),(W-d,y+4));label(W-22,y+.9,d)
    line((55,116),(155,116));line((105,124),(105,224))
    for x in (55,155):line((x,113),(x,119))
    for y in (124,224):line((102,y),(108,y))
    label(105,111,'100 mm');label(117,177,'100 mm')
    assert 155-55==224-124==100
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 297" direction="ltr"><g font-family="DejaVu Sans, sans-serif">'+''.join(p)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#171717;font:11.4pt/1.41 "Noto Sans",sans-serif}main{position:relative;width:210mm;height:297mm}svg{position:absolute;inset:0;width:210mm;height:297mm;direction:ltr}.top,.bottom{position:absolute;inset-inline:13mm}.top{top:27mm}.bottom{top:234mm}h1,p{margin:0}h1{font-size:21pt;line-height:1.18}.small,footer{font-size:9.1pt}p+p,h1+p{margin-top:1.5mm}footer{margin-top:1.5mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==6
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[0-9]+%?',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main>{sheet()}<div class="top"><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p><p>{e(3)}</p><p>{e(4)}</p></div><div class="bottom"><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></div></main></html>\n''')
