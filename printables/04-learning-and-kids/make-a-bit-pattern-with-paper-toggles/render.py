from pathlib import Path
from html import escape
from itertools import product
import json

D=Path(__file__).resolve().parent
VALUES=(8,4,2,1)
def total(state):return sum(v*s for v,s in zip(VALUES,state))
patterns={total(bits):bits for bits in product((0,1),repeat=4)}
assert len(patterns)==16 and set(patterns)==set(range(16))
assert patterns[10]==(1,0,1,0) and patterns[5]==(0,1,0,1) and patterns[14]==(1,1,1,0)
assert patterns[9]==(1,0,0,1) and patterns[6]==(0,1,1,0)
assert all(total(tuple((n >> i)&1 for i in (3,2,1,0)))==n for n in range(16))

def board(bits=None):
    slots=[]
    for i,v in enumerate(VALUES):
        if bits is None: shape='<span class="toggle blank"></span>'
        else: shape=f'<span class="toggle {"on" if bits[i] else "off"}"></span>'
        slots.append(f'<div class="value"><bdi>{v}</bdi>{shape}</div>')
    return '<div class="board" dir="ltr">' + ''.join(slots) + '</div>'

CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#222;font:11pt/1.35 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1.2mm}.print{font-size:9pt;margin-top:.8mm}.guide{border-top:1px solid;padding-top:2.1mm;margin-top:3mm}.example{padding:2.4mm 3mm;border:1px solid #555;margin:2.2mm 0 3mm;display:grid;grid-template-columns:1fr 50mm;align-items:center;gap:2mm}.board{display:grid;grid-template-columns:repeat(4,1fr);gap:1.1mm;direction:ltr}.value{display:flex;flex-direction:column;align-items:center;border:1px solid #888;padding:1.3mm 0;line-height:1.05;font-size:10pt;min-inline-size:0}.toggle{display:block;width:4.2mm;height:4.2mm;margin-top:1mm}.toggle.on,.toggle.off{border-radius:50%;border:1.3px solid #222}.toggle.on{background:#222}.toggle.blank{border:1px dashed #777}.practice{display:grid;grid-template-columns:1fr 1fr;gap:2mm;margin:2mm 0 3mm}.task{border:1px solid #aaa;padding:2mm 2.7mm}.task p{font-size:10pt;margin:0 0 1.4mm;display:flex;gap:1mm;align-items:baseline}.task bdi.parter{border:1px solid #888;padding:1mm;font-size:10pt;font-weight:680;border-radius:2px}.sum{display:flex;gap:1.2mm;justify-content:center;align-items:center;margin-top:1.5mm;font:10pt 'Noto Sans',sans-serif}.line{display:block;width:15mm;height:4mm;border-bottom:1px solid #444}.pair{display:grid;grid-template-columns:1fr 71mm;gap:3mm;align-items:center;padding:2mm 0;border-block:1px solid #888}.pair p,.pairmore,.answer p{font-size:10pt}.pairmore{margin-top:2mm}.answer{border:1.2px dashed;padding:2.2mm 3mm;margin-top:2.5mm}.answer h2{font-size:11.3pt;margin:0 0 .7mm}.solution{display:flex;justify-content:space-between;flex-wrap:wrap;gap:1mm 3mm;font:10pt 'Noto Sans',sans-serif;margin-bottom:1mm}h2{font-size:12pt}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    e=lambda k:escape(t[k]); dr='rtl' if l=='ar' else 'ltr'
    def quiz(letter,n,decode):
        result='<span class="line"></span>' if decode else f'<strong>{n}</strong>'
        label=e('read' if decode else 'write')
        return f'<div class="task"><p><bdi class="parter">{letter}</bdi> {label}</p>{board(patterns[n] if decode else None)}<div class="sum" dir="ltr"><bdi>=</bdi>{result}</div></div>'
    practice=''.join(quiz(letter,n,decode) for letter,n,decode in [('A',5,True),('B',14,True),('C',9,False),('D',6,False)])
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="guide">{e('guide')}</p><section class="example"><p>{e('worked')} <bdi dir="ltr">8 + 2 = 10</bdi></p>{board(patterns[10])}</section>
<h2>{e('prompts')}</h2><section class="practice">{practice}</section>
<section class="pair"><p>{e('pair1')}</p>{board()}</section><p class="pairmore">{e('pair2')}</p>
<section class="answer"><h2>{e('key')}</h2><div class="solution"><bdi dir="ltr">A: 4 + 1 = 5</bdi><bdi dir="ltr">B: 8 + 4 + 2 = 14</bdi><bdi dir="ltr">C: 8 + 1 = 9</bdi><bdi dir="ltr">D: 4 + 2 = 6</bdi></div><p>{e('keynote')}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
