from html import escape
from pathlib import Path
import json,re
from collections import Counter
D=Path(__file__).resolve().parent
CARDS={'A':('triangle',1),'B':('square',2),'C':('square',1),'D':('triangle',2)}
def features(card):return card[0]=='triangle',card[1]==2
pairs={features(card):name for name,card in CARDS.items()}
assert pairs=={(True,False):'A',(False,True):'B',(False,False):'C',(True,True):'D'}
assert all(Counter(features(v)[i] for v in CARDS.values())=={True:2,False:2} for i in (0,1))
assert len({features(v)[::-1] for v in CARDS.values()})==4
assert len({(v[1]>0,features(v)[1]) for v in CARDS.values()})==2  # Uninformative question wastes a branch.
def icon(shape,dots):
    outline='<path d="M50 9L90 78H10Z"/>' if shape=='triangle' else '<rect x="16" y="11" width="68" height="68" />'
    p=(50,) if dots==1 else (40,60)
    marks=''.join(f'<circle cx="{x}" cy="56" r="4.2" fill="#222"/>' for x in p)
    return f'<svg viewBox="0 0 100 88" aria-hidden="true"><g fill="none" stroke="#222" stroke-width="2.35" stroke-linejoin="round">{outline}</g>{marks}</svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#222;font:11pt/1.38 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p,figure,table{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:.9mm}.how{border-block:1px solid #777;padding:2.3mm 0;margin:3mm 0 2mm;font-size:10.5pt}.cards{display:grid;grid-template-columns:repeat(2,1fr);gap:2.5mm;margin:3mm auto;max-width:123mm}.card{border:1px solid #777;border-radius:2mm;padding:1.4mm 2mm;display:grid;position:relative;place-items:center}.card svg{width:39mm;display:block}.card bdi{position:absolute;inset-inline-start:2mm;inset-block-start:2mm;font-size:10pt;font-weight:680}.prompt{font-size:12pt;margin:2.3mm 0 1.2mm}.pair{display:grid;grid-template-columns:1fr 1fr;gap:3mm}.pair p{border:1px solid #777;padding:1.4mm 2mm;font-size:11pt}.reminders p{font-size:9.8pt;margin:1.25mm 0}.answer{padding:2mm 3mm;border:1.25px dashed;margin-top:2.5mm}.answer h2{font-size:11pt;margin-bottom:.8mm}.answer table{border-collapse:collapse;text-align:center;width:100%;font-size:9.5pt}.answer th,.answer td{border:1px solid #999;padding:.55mm .7mm;line-height:1.2}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] th{font-weight:400}html[dir=rtl] main{padding-top:11.5mm}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text())
    e=lambda k:escape(t[k])
    fmt=lambda k:re.sub(r'(?<![A-Za-z0-9])[ABCD](?![A-Za-z0-9])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',e(k))
    out=D/'editions'/l;out.mkdir(parents=True,exist_ok=True);dr='rtl' if l=='ar' else 'ltr'
    cards=''.join(f'<figure class="card"><bdi>{name}</bdi>{icon(*item)}</figure>' for name,item in CARDS.items())
    rows=''.join(f'''<tr><td>{e('yes' if a else 'no')}</td><td>{e('yes' if b else 'no')}</td><td><bdi>{name}</bdi></td></tr>''' for (a,b),name in pairs.items())
    (out/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="how">{e('how')}</p><section class="cards">{cards}</section>
<h2 class="prompt">{e('questions')}</h2><div class="pair"><p><bdi>1.</bdi> {e('q1')}</p><p><bdi>2.</bdi> {e('q2')}</p></div>
<div class="reminders"><p>{fmt('sample')}</p><p>{e('waste')}</p><p>{e('swap')}</p></div>
<section class="answer"><h2>{e('key')}</h2><table><thead><tr><th scope="col"><bdi>1.</bdi> {e('q1')}</th><th scope="col"><bdi>2.</bdi> {e('q2')}</th><th scope="col">{e('result')}</th></tr></thead><tbody>{rows}</tbody></table></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer>
</main></body></html>""",encoding='utf-8')
