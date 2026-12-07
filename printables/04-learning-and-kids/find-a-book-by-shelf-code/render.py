from html import escape as e
from pathlib import Path
import re,json
root=Path(__file__).resolve().parent
rows=(('A',('A05','A12','A23')),('N',('N07','N20')),('S',('S03','N14','S19')))
codes=[b for _,c in rows for b in c]
bad=[(s,c) for s,books in rows for c in books if not c.startswith(s)]
assert len(codes)==len(set(codes))==8 and bad==[('S','N14')]
for _,bs in rows:assert [int(c[1:]) for c in bs]==sorted(int(c[1:]) for c in bs)
assert sorted(rows[1][1]+(bad[0][1],),key=lambda c:int(c[1:]))==['N07','N14','N20']
css="""@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#181818}
main{width:210mm;max-width:100%;padding:11mm 12mm;font:11pt/1.4 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p,ol{margin:0}h1{font-size:24pt;line-height:1.22}h2{font-size:13pt;margin-bottom:1.4mm}
header{border-bottom:.35mm solid #222;padding-bottom:2.5mm}.sub{font-size:12pt;margin-top:1mm}.print{font-size:9.75pt;margin-top:2.5mm}
section{margin-top:4.4mm;break-inside:avoid}.example{margin-top:1.2mm;font-size:10.25pt}
bdi{font-family:'Noto Sans',sans-serif}h2 bdi{margin-inline-end:1.5mm}
.shelf{margin-top:2.5mm}.shelf h2{font-size:11pt;margin-bottom:.75mm}
.books{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.5mm}
.book{min-height:14mm;border:.25mm solid #555;border-bottom:.55mm solid #222;padding:1.4mm 2mm;font-size:10pt}
.book bdi{display:block;font-weight:700}
ol{padding-inline-start:6mm}li{padding-inline-start:1mm;margin-bottom:1mm}.try li{border-bottom:.18mm solid #aaa;padding-bottom:3mm}
.key{border-top:.3mm dashed #555;padding-top:1.8mm;font-size:10pt}
footer{margin-top:3mm;font-size:8pt}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def code(c):
 return f'<bdi dir="ltr">{e(c)}</bdi>'
def write(s):
 return re.sub(r'\{([A-Z][0-9]*)\}',lambda m:code(m[1]),e(s))
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem; t=json.loads(f.read_text())
 assert len(t['books'])==len(codes)==8
 titles=dict(zip(codes,t['books']))
 assert titles['A12'] in t['answers'][0]
 ss=[]
 for i,(s,ls) in enumerate(rows):
    bs=''.join(f'<div class="book">{code(x)}<div>{e(titles[x])}</div></div>' for x in ls)
    ss.append(f'<section class="shelf"><h2>{code(s)} {e(t["shelves"][i])}</h2><div class="books">{bs}</div></section>')
 q=''.join(f'<li>{write(z)}</li>' for z in t['questions'])
 a=''.join(f'<li>{write(z)}</li>' for z in t['answers'])
 for tag in ('example','questions','answers'):
    for line in ([t[tag]] if isinstance(t[tag],str) else t[tag]):
        assert set(re.findall(r'\{([A-Z][0-9]*)\}',line))<=set(codes+['A','N','S'])
 lang='pt-BR' if l=='pt' else l
 html=f"""<!doctype html><html lang="{lang}" dir="{'rtl' if l=='ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t['title'])}</title><style>{css}</style></head>
<body><main><header><h1>{e(t['title'])}</h1><p class="sub">{e(t['summary'])}</p></header><p class="print">{e(t['instructions'])}</p>
<section><h2>{e(t['how'])}</h2><p>{e(t['rules'])}</p><p class="example">{write(t['example'])}</p></section>{''.join(ss)}
<section class="try"><h2>{e(t['try'])}</h2><ol>{q}</ol></section>
<section class="key"><h2>{e(t['key'])}</h2><ol>{a}</ol></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(html,encoding='utf-8')
