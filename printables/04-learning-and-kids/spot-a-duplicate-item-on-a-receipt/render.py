from html import escape
from pathlib import Path
from collections import Counter
import json,re
root=Path(__file__).resolve().parent
receipt=(('A',0),('B',1),('C',2),('D',1))
amounts=(6,3,2)
observed=Counter(i for _,i in receipt)
assert tuple(sorted(observed.items()))==((0,1),(1,2),(2,1))
assert [label for label,i in receipt if i==1]==['B','D']
total=sum(amounts[i] for _,i in receipt)
assert total==14 and sum(amounts)==total-amounts[1]==11
css="""@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#171717}
main{width:210mm;max-width:100%;padding:11mm 12mm;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}
header{border-bottom:.35mm solid #333;padding-bottom:2.5mm}.sub{font-size:12pt;margin-top:1mm}.print{font-size:10pt;margin-top:2mm}
section{margin-top:4.1mm;break-inside:avoid}.docs{display:grid;grid-template-columns:5fr 7fr;gap:4mm;align-items:start}
.doc{border:.3mm solid #444;padding:2.4mm;border-radius:1mm}.doc h2{font-size:11.5pt;margin-bottom:1.8mm}
ul{list-style:none;padding:0;margin:0}li+li{margin-top:2mm}.check{width:3.2mm;height:3.2mm;border:.25mm solid #333;display:inline-block;margin-inline-end:1.3mm}
table{width:100%;border-collapse:collapse;font-size:10.5pt}td,th{padding:1mm .85mm;text-align:start;border-bottom:.17mm solid #888}tfoot th,tfoot td{border-bottom:0;font-weight:650}
label,bdi{font-family:inherit}.nums{white-space:nowrap;font-family:'Noto Sans',sans-serif}
ol{padding-inline-start:6mm;margin:1mm 0 0}.try li{padding-bottom:1.7mm;border-bottom:.18mm solid #aaa}
.ask{border:.25mm solid #666;padding:2.4mm}.key{border-top:.3mm dashed #555;padding-top:2mm}
footer{font-size:8pt;margin-top:2mm}
html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] th{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def number(val):
    return f'<bdi class="nums" dir="ltr">{escape(str(val))}</bdi>'
def with_numbers(s):
    return re.sub(r'\{([^{}]+)\}', lambda m:number(m[1]), escape(s))
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text());ttl=[escape(i) for i in t['items']]
    assert all(k in t['answer'][1] for k in ('{14 - 3 = 11}','{6 + 3 + 2 = 11}'))
    planned=''.join(f'<li><span class="check" aria-hidden="true"></span>{i}</li>' for i in ttl)
    cols=''.join(f'<th scope="col">{escape(i)}</th>' for i in t['columns'])
    rows=''.join(f'<tr><th scope="row">{number(a)}</th><td>{ttl[i]}</td><td>{number(amounts[i])}</td></tr>' for a,i in receipt)
    qs=''.join(f'<li>{escape(q)}</li>' for q in t['questions'])
    answers=''.join(f'<li>{with_numbers(a)}</li>' for a in t['answer'])
    t={k:escape(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l;direction='rtl' if l=='ar' else 'ltr'
    s=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section class="docs"><div class="doc"><h2>{t['list_title']}</h2><ul>{planned}</ul></div><div class="doc"><h2 id="receipt">{t['receipt_title']}</h2><table aria-labelledby="receipt"><thead><tr>{cols}</tr></thead><tbody>{rows}</tbody><tfoot><tr><th scope="row" colspan="2">{t['total']}</th><td>{number(total)}</td></tr></tfoot></table></div></section>
<section class="try"><h2>{t['try']}</h2><ol>{qs}</ol></section>
<section class="ask"><h2>{t['ask']}</h2><p>{t['example']}</p></section>
<section class="key"><h2>{t['key']}</h2><ol>{answers}</ol></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(s,encoding='utf-8')
