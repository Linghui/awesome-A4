from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
cases=(23,47,60)
def scale(q):
    matches=[i for i in range(10) if (q+9*i)%10==0]
    assert matches==[q%10] and (q+9*9)<=150
    def marks(values,y0,y1,yt):
        return ''.join(f'<path d="M{8+v*1.1:.1f} {y0}V{y1}"/><text x="{8+v*1.1:.1f}" y="{yt}">{i}</text>' for i,v in enumerate(values))
    return f'<svg viewBox="0 0 181 26" dir="ltr" direction="ltr" xmlns="http://www.w3.org/2000/svg"><g fill="#191919" stroke="#222" stroke-width=".38" font-family="sans-serif" font-size="3.35" text-anchor="middle">{marks(range(0,151,10),7,12.95,5)}{marks(range(q,q+90,9),13.05,19,23.5)}</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#1c1c1c;background:#fff;font:11.8pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.23}h2{font-size:14pt;margin:3mm 0 1mm}header{border-bottom:.35mm solid #333;padding-bottom:2mm}header p{margin-top:1.3mm}.small,footer{font-size:9.3pt}.frame{border:.26mm solid #555;padding:1mm 2mm;margin:3mm 0}.row{display:grid;grid-template-columns:6mm 1fr;align-items:center;gap:1mm}.row+.row{border-top:.22mm solid #888}.row svg{width:100%;height:27mm;display:block;direction:ltr}.row text{stroke:none}.row bdi{font-weight:700}.key{border-top:.35mm dashed #444;margin:4mm 0 2mm;padding-top:2mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.55}'''
for f in sorted((D/'translations').glob('*.json')):
    l=f.stem; v=json.loads(f.read_text())
    assert len(v)==7
    def e(i):
        s=escape(v[i])
        return re.sub(r'(?<![a-zA-Z])[ABC] = [0-9]+\.[0-9]+|[A-C]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    models=''.join(f'<div class="row"><bdi dir="ltr">{k}</bdi>{scale(q)}</div>' for k,q in zip('ABC',cases))
    o=D/'editions'/l; o.mkdir(parents=True,exist_ok=True)
    (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="frame">{models}</div><p>{e(5)}</p><p class="key">{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
