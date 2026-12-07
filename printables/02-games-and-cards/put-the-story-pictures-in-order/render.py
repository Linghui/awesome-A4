from pathlib import Path
from html import escape
import itertools, json
D=Path(__file__).resolve().parent
order=(5,1,4,0,2,3)  # count of blocks on mat in A, B, C, D, E, F
labels='ABCDEF'
def valid(p):
    return all(set(range(order[a])) < set(range(order[b])) and len(set(range(order[b]))-set(range(order[a])))==1
               for a,b in zip(p,p[1:]))
sols=[''.join(labels[i] for i in p) for p in itertools.permutations(range(6)) if valid(p)]
assert sols==['DBEFCA']
W=(64,48,36,23,27)
H=(9,10,10,14,15)
def piece(idx,x,y,scale=1):
    w,h=W[idx],H[idx]; box=f'<rect x="0" y="0" width="{w}" height="{h}" rx="{0 if idx==3 else 1}"/>'
    if idx==1:
        box+=''.join(f'<path d="M{i} 2l-5 6"/>' for i in (9,20,31,42))
    if idx==2:
        box+=''.join(f'<circle cx="{i}" cy="5" r="1.15" fill="#333"/>' for i in (7,18,29))
    if idx==4:box='<path d="M0 15L13.5 0L27 15Z"/>'
    return f'<g transform="translate({x},{y}) scale({scale})">{box}</g>'
def picture(n):
    stack=''; y=69
    for i in range(n):
        y-=H[i];stack+=piece(i,42-W[i]/2,y)
    tray=''.join(piece(i,(97,130,118,101,147)[i],(48,48,59,59,57)[i],.42) for i in range(n,5))
    return f'<svg viewBox="0 0 170 78" aria-hidden="true"><g fill="none" stroke="#292929" stroke-width="1.35" stroke-linejoin="round"><path d="M5 70H79"/><path d="M88 41V70H165V41"/>{stack}{tray}</g></svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#202020;font:10.8pt/1.34 "Noto Sans","Noto Sans CJK SC",sans-serif}main{padding:11mm 11mm 9mm;width:210mm}p,h1,h2{margin:0}h1{font-size:22pt;line-height:1.27}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:2.5mm}.print{font-size:9pt;margin-top:.7mm}.step{margin:1.2mm 0}.cards{display:grid;grid-template-columns:1fr 1fr;gap:2mm 2.7mm;margin:2.5mm 0}.card{border:.26mm solid #555;padding:1.6mm 2.3mm;break-inside:avoid}.id{font-weight:bold;font-size:10pt;display:block}.card svg{width:100%;height:36mm;display:block}.cap{font-size:10pt;margin-top:1mm}.reply{border-block:.26mm solid #666;margin-top:2.5mm;padding:2mm 0;display:flex;align-items:center;gap:4mm}.slots{display:inline-flex;gap:1.15mm}.slots i{display:inline-block;border:.24mm solid #777;width:9mm;height:7mm}.answer{margin-top:3mm;border-top:.4mm dashed #555;padding-top:1.8mm;font-size:9.6pt}.answer bdi{font-weight:700;letter-spacing:.18em}footer{margin-top:2mm;font-size:8.3pt}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}html[lang=ar] h1{line-height:1.4}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}'''
for f in sorted((D/'translations').glob('*.json')):
    locale=f.stem; d=json.loads(f.read_text()); e=lambda k:escape(d[k])
    cards=''.join(f'<div class="card"><bdi class="id">{labels[i]}</bdi>{picture(n)}<p class="cap">{escape(d["pictures"][i])}</p></div>' for i,n in enumerate(order))
    out=D/'editions'/locale;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{locale}" dir="{'rtl' if locale=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print">{e('instructions')} · {e('quick')}</p></header><p class="step">{e('step1')}</p><p class="step">{e('step2')}</p><section class="cards">{cards}</section><p class="reply">{e('letters')} <span class="slots" aria-hidden="true">{'<i></i>'*6}</span></p><section class="answer"><p>{e('answer')}</p><p><bdi dir="ltr">{' · '.join(sols[0])}</bdi></p><p>{e('why')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
