from pathlib import Path
from html import escape
from math import lcm
import json
D=Path(__file__).resolve().parent
TICKS=tuple(range(13))
TWO=set(range(0,13,2))
THREE=set(range(0,13,3))
MEET=sorted(TWO&THREE)
assert TWO=={0,2,4,6,8,10,12} and THREE=={0,3,6,9,12}
assert MEET==[0,6,12] and min(x for x in MEET if x)>0 and MEET[1]==lcm(2,3)==6
assert [b-a for a,b in zip(TICKS,TICKS[1:])]==[1]*12
art={'two':'<circle cx="9" cy="9" r="5.7"/>','three':'<path d="M9 2.8L15.2 14H2.8Z"/>'}
def icon(k):return f'<svg viewBox="0 0 18 18" aria-hidden="true"><g fill="none" stroke="#222" stroke-width="1.52" stroke-linejoin="round">{art[k]}</g></svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#222;font:11pt/1.36 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p,table{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:1mm}.guide{border-block:1px solid #666;padding:2.4mm 0;margin:3mm 0;font-size:10.5pt}.guide p+p{margin-top:1.3mm}.track{width:100%;border-collapse:collapse;text-align:center;direction:ltr;table-layout:fixed;margin-top:2.5mm}.track tr:first-child th{border-top:1px solid #777;padding:1.1mm .25mm;font:700 10pt Arial,sans-serif}.track th,.track td{border:1px solid #999}.track th:first-child{width:24mm;padding:.8mm 1mm;font-size:9pt}.track td{height:15.8mm}.track svg{width:8.6mm;height:auto;display:block;margin:auto}.ask{display:grid;grid-template-columns:1fr 1fr;gap:1.7mm 2.5mm;margin:2.7mm 0 1.5mm}.ask p{border:1px solid #999;padding:1.5mm 2mm;font-size:10pt}.ask p:last-child{grid-column:1 / -1}.swap{font-size:9.5pt}.answer{border:1.2px dashed;padding:2.3mm 3mm;margin-top:2.7mm}.answer h2{font-size:11.4pt;margin-bottom:.6mm}.answer p{font-size:9.5pt;margin-top:.55mm}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] th{font-weight:400}html[dir=rtl] main{padding-top:11.5mm}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(t[k])
    def row(k,active):
        markers=''.join(f'<td>{icon(k) if n in active else ""}</td>' for n in TICKS)
        return f'<tr><th scope="row"><bdi dir="auto">{e(k)}</bdi></th>{markers}</tr>'
    labels=''.join(f'<th scope="col"><bdi>{n}</bdi></th>' for n in TICKS)
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<section class="guide"><p>{e('intro')}</p><p>{e('trace')}</p></section>
<table class="track" dir="ltr"><thead><tr><th aria-hidden="true"></th>{labels}</tr></thead><tbody>{row('two',TWO)}{row('three',THREE)}</tbody></table>
<section class="ask"><p><bdi>1.</bdi> {e('q1')}</p><p><bdi>2.</bdi> {e('q2')}</p><p><bdi>3.</bdi> {e('q3')}</p></section>
<p class="swap">{e('swap')}</p><section class="answer"><h2>{e('key')}</h2><p><bdi>1.</bdi> {e('a1')}</p><p><bdi>2.</bdi> {e('a2')}</p><p><bdi>3.</bdi> {e('a3')}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
