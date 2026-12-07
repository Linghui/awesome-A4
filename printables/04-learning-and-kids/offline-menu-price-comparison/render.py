#!/usr/bin/env python3
"""Generate editable, standalone A4 HTML sheets from language JSON."""
import html,json
from pathlib import Path
R=Path(__file__).resolve().parent
EXAMPLES=[(2,10),(3,18)]
DEALS=[('A',3,12),('B',4,12),('C',6,30)]
TARGET=12
assert all(t%n==0 for n,t in EXAMPLES)
assert all(t%n==0 and TARGET%n==0 for _,n,t in DEALS)
UNIT={x:t//n for x,n,t in DEALS}
COST={x:TARGET*u for x,u in UNIT.items()}
assert [(x,u) for x,u in UNIT.items() if u==min(UNIT.values())]==[('B',3)]
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#171717;font:11pt/1.34 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;height:297mm;padding:10mm 11mm;margin:auto}h1{margin:0;font-size:27pt;line-height:1.09}h2{margin:0 0 1mm;font-size:14pt}p{margin:0}.summary{margin:1mm 0 4mm;font-size:12pt}.rule{padding:2mm 0;border-block:1px solid #565656}.exs,.problem,.key{margin-top:4mm}.examples{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm}.example{border:1px solid #4b4b4b;padding:2.6mm;display:grid;justify-items:center;text-align:center}.math,.keygrid bdi{unicode-bidi:bidi-override;direction:ltr}.math{font-size:17pt;font-weight:bold;white-space:nowrap;font-variant-numeric:tabular-nums}table{width:100%;border-collapse:collapse;table-layout:fixed;color:#161616}th,td{border:1px solid #565656;padding:2.6mm 2mm;text-align:center;font-size:11pt}td{height:15mm;font-size:16pt}th:last-child{width:34%}.write{display:block;width:32mm;margin:1.5mm auto 0;border-bottom:1px solid #777;height:3.3mm}.choice{font-weight:bold;margin-top:2.5mm}.choice .write{display:inline-block;width:22mm;margin-inline-start:3mm}.verify{margin-top:3mm}.verifygrid{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm;margin-top:1.6mm}.verifygrid div{text-align:center;padding:1.3mm;border:1px solid #777}.key{border:1px dashed #565656;padding:2.5mm;font-size:10pt}.key h2{font-size:11pt}.keygrid{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5mm;margin:1.5mm 0 1.8mm}.keygrid div{padding:1mm;border-block:1px solid #999;text-align:center;font-size:11pt;font-weight:bold}footer{margin-top:2.3mm;font-size:9.5pt}footer b{white-space:nowrap}html[dir=rtl] body{font-family:"DejaVu Sans","Noto Sans Arabic",sans-serif}html[dir=rtl] h1{line-height:1.28}'''
def esc(v):return html.escape(v,quote=True)
for path in sorted((R/'translations').glob('*.json')):
 l=path.stem; ar=l=='ar'; lang={'pt':'pt-BR','zh':'zh-Hans'}.get(l,l); d=json.loads(path.read_text())
 en=lambda k:esc(d[k])
 number=lambda n:str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if ar else str(n)
 examples=''.join(f'<div class="example"><div class="math" dir="ltr">{number(t)} ÷ {number(n)} = {number(t//n)}</div><span>{en(f"ex{i}")}</span></div>' for i,(n,t) in enumerate(EXAMPLES,1))
 rows=''.join(f'<tr><td><bdi>{c}</bdi></td><td>{number(n)}</td><td>{number(t)}</td><td><span class="write"></span></td></tr>' for c,n,t in DEALS)
 ver=''.join(f'<div><bdi>{c}</bdi><span class="write"></span></div>' for c,_,_ in DEALS)
 keys=''.join(f'<div><bdi dir="ltr">{c}: {number(UNIT[c])} / {number(COST[c])}</bdi></div>' for c,_,_ in DEALS)
 heading=f'{en("per")} / {en("total12")}'
 folder=R/'editions'/l;folder.mkdir(parents=True,exist_ok=True)
 (folder/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{'rtl' if ar else 'ltr'}"><meta charset="utf-8"><title>{en('title')}</title><style>{CSS}</style><main><h1>{en('title')}</h1><p class="summary">{en('summary')}</p><section class="rule"><h2>{en('guide')}</h2><p>{en('rules')}</p></section><section class="exs"><h2>{en('examples')}</h2><div class="examples">{examples}</div></section><section class="problem"><h2>{en('puzzle')}</h2><table><thead><tr><th scope="col">{en('deal')}</th><th scope="col">{en('bowls')}</th><th scope="col">{en('total')}</th><th scope="col">{en('per')}</th></tr></thead><tbody>{rows}</tbody></table><p class="choice">{en('ask')}<span class="write"></span></p><p class="verify">{en('verify')}</p><div class="verifygrid">{ver}</div></section><section class="key"><h2>{en('answer')}</h2><p>{heading}</p><div class="keygrid">{keys}</div><p>{en('rationale')}</p></section><footer>{en('footer')} · <b dir="ltr">A4 · CC0 1.0</b></footer></main></html>\n''')
