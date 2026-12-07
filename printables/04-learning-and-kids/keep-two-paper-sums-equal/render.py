from html import escape
from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
rounds=(((4,2),(3,3),2),((4,1),(2,3),1))
assert all(sum(a)==sum(b) and 0<r<=sum(a) and sum(a)-r==sum(b)-r==4 and sum(a)-r<sum(b) for a,b,r in rounds)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#171717}
main{width:210mm;max-width:100%;padding:11mm 13mm;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,h3,p{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:14pt}h3{font-size:11pt}
header{border-bottom:.33mm solid #444;padding-bottom:2.3mm}.sub{font-size:12pt;margin-top:1mm}.print{font-size:10pt;margin:2mm 0 0}
section{margin-top:4.3mm;break-inside:avoid}.mat{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.5mm;margin:1.9mm 0 1.3mm}
.side{border:.32mm solid #333;border-radius:1mm;min-height:31mm;padding:2.1mm;text-align:center}
.sets{display:flex;gap:2.2mm;justify-content:center;margin:1.2mm 0}.group{display:flex;gap:1mm;border:.18mm dashed #555;padding:.9mm}
.token{display:block;width:8.3mm;height:8.3mm;border:.32mm solid #222;border-radius:100%}.math{white-space:nowrap;font-family:'Noto Sans',sans-serif}
.task+.task{margin-top:1.5mm}.key{border-top:.31mm dashed #555;padding-top:1.8mm}.key p{margin-top:1.1mm}
.reason{border-inline-start:.45mm solid #555;padding-inline-start:2mm}.reason p{margin-top:.5mm}
footer{margin-top:2mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] h3{font-weight:400}
html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def bdi(s):
    return f'<bdi class="math" dir="ltr">{escape(s)}</bdi>'
def with_math(s):
    out=[]; start=0
    for m in re.finditer(r'\{([^{}]+)\}|(?<![A-Za-z])[AB](?![A-Za-z04])',s):
        out.extend((escape(s[start:m.start()]),bdi(m[1] if m[1] else m[0])))
        start=m.end()
    return ''.join(out)+escape(s[start:])
def block(name,pair):
    pict=''.join('<span class="group">'+ '<i class="token"></i>'*n + '</span>' for n in pair)
    exp=' + '.join(map(str,pair))
    return f'<div class="side"><h3>{with_math(name)}</h3><div class="sets" aria-hidden="true">{pict}</div>{bdi(exp)}</div>'
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    assert all(z in t['answer1'] for z in ('{4 + 2 = 3 + 3}','{4 = 4}','{4 < 6}'))
    assert all(z in t['answer2'] for z in ('{4 + 1 = 2 + 3}','{4 = 4}'))
    mats=[''.join(block(s,vals) for s,vals in zip(t['sides'],(a,b))) for a,b,_ in rounds]
    t={k:with_math(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l; direction='rtl' if l=='ar' else 'ltr'
    html=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['round1']}</h2><div class="mat">{mats[0]}</div><p class="task">{t['task1']}</p><p class="task">{t['compare']}</p></section>
<section><h2>{t['round2']}</h2><div class="mat">{mats[1]}</div><p>{t['task2']}</p></section>
<section class="key"><h2>{t['key']}</h2><p>{t['answer1']}</p><p>{t['answer2']}</p></section>
<section class="reason"><h2>{t['why']}</h2><p>{t['reason']}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(html,encoding='utf-8')
