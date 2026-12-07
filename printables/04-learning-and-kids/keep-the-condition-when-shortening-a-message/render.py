from html import escape
from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
boards=((True,True,True,True,True,False),(True,True,True,True,True,True))
long_rule=lambda state: 'A' if not all(state) else 'B'
short_rules=(lambda state:'B' if all(state) else 'A',lambda state:'A')
assert [long_rule(b) for b in boards]==['A','B']
assert [[fn(b) for b in boards] for fn in short_rules]==[['A','B'],['A','A']]
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#171717}
main{width:210mm;max-width:100%;padding:12mm 16mm;font:10.7pt/1.43 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p,ol,figure{margin:0}h1{font-size:23pt;line-height:1.21}h2{font-size:13pt}
header{padding-bottom:2.4mm;border-bottom:.34mm solid #333}.sub{font-size:11.45pt;margin-top:1mm}.print{font-size:9.8pt;margin-top:1.8mm}
section{margin-top:4.2mm;break-inside:avoid}.long{border:.31mm solid #555;padding:2.5mm}.long p{margin-top:.8mm}
.edits{list-style:none;padding:0;margin-top:1mm;display:grid;grid-template-columns:1fr 1fr;gap:2.2mm}
.edits li{border:.24mm solid #555;padding:2mm;margin:0}
.boards{display:grid;grid-template-columns:1fr 1fr;gap:2.2mm;margin-top:1mm}
figure{border:.26mm solid #777;text-align:center;padding:1.5mm 1mm}
figure svg{display:block;height:22mm;width:36mm;margin:0 auto .7mm}
figcaption{font-size:10.4pt}bdi{font-family:'Noto Sans',sans-serif;font-weight:650}
ol{margin-top:1mm;padding-inline-start:6mm}li+li{margin-top:1.28mm}
.key{border-top:.31mm dashed #555;padding-top:1.8mm}.key p{margin-top:.8mm}
.recap{margin-top:2.8mm;padding-inline-start:2mm;border-inline-start:.42mm solid #555}footer{margin-top:2mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def diagram(state):
    g='<rect x="3" y="3" width="96" height="56"/><path d="M35 3v56M67 3v56M3 31h96"/>'
    crosses=''.join(f'<path class="filled" d="M{x-5} {y-5}l10 10m-10 0 10-10"/>' for n,yes in enumerate(state) if yes for x,y in [(19+n%3*32,17+n//3*28)])
    return f'<svg viewBox="0 0 102 62" aria-hidden="true"><g fill="none" stroke="#222" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{g}{crosses}</g></svg>'
def show(s):
    return re.sub(r'\{([AB])\}',r'<bdi dir="ltr">\1</bdi>',escape(s))
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    assert re.findall(r'\{([AB])\}',t['note'])==['A','B']
    assert [re.findall(r'\{([AB])\}',z) for z in t['edits']]==[['A','B'],['A']]
    ed=''.join(f'<li>{show(z)}</li>' for z in t['edits'])
    fig=''.join(f'<figure>{diagram(s)}<figcaption><bdi>{i}</bdi> · {show(z)}</figcaption></figure>' for i,(s,z) in enumerate(zip(boards,t['states']),1))
    oy=''.join(f'<li>{show(z)}</li>' for z in t['tests'])
    t={k:show(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l;direction='rtl' if l=='ar' else 'ltr'
    page=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section class="long"><h2>{t['long']}</h2><p>{t['note']}</p></section>
<section><h2>{t['short']}</h2><ul class="edits">{ed}</ul></section>
<section><h2>{t['boards']}</h2><div class="boards">{fig}</div></section>
<section><h2>{t['compare']}</h2><ol>{oy}</ol></section>
<section class="key"><h2>{t['key']}</h2><p>{t['answer']}</p></section>
<p class="recap">{t['recap']}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
