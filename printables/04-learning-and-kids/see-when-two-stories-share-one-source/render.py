from html import escape
from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;color:#171717;background:#fff}
main{width:210mm;max-width:100%;padding:12mm 16mm;font:10.6pt/1.43 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,h3,p,ol{margin:0}h1{font-size:24pt;line-height:1.18}h2{font-size:13pt}h3{font-size:11.2pt;line-height:1.3;margin-bottom:.7mm}
header{padding-bottom:2.4mm;border-bottom:.34mm solid #333}.sub{font-size:11.4pt;margin-top:1mm}.print{font-size:9.8pt;margin-top:1.9mm}
section{margin-top:4.4mm;break-inside:avoid}.grid{display:grid;gap:2.4mm;margin-top:1.3mm}
.sources{grid-template-columns:1fr 1fr}.reports{grid-template-columns:repeat(3,minmax(0,1fr))}
.source,.report{padding:2.2mm}.source{border:.33mm solid #333}.report{border:.28mm dashed #555}
code{font-family:'Noto Sans',sans-serif;font-size:inherit;font-weight:650}
ol{margin-top:1mm;padding-inline-start:6mm}li+li{margin-top:1.3mm}
.key{border-top:.32mm dashed #555;padding-top:1.8mm}.recap{border-inline-start:.42mm solid #555;padding-inline-start:2mm;margin-top:3mm}footer{font-size:8pt;margin-top:2.1mm}
html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] h3{font-weight:400}
html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
codes='XXY'
assert len(codes)==3 and len(set(codes))==2 and len(set('XXX'))==1
def show(s):
    return re.sub(r'\{([XY])\}',r'<bdi dir="ltr"><code>\1</code></bdi>',escape(s))
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    assert [re.findall(r'\{([XY])\}',a) for a in t['report_text']]==[[k] for k in codes]
    src=''.join(f'<article class="source" data-code="{i}"><h3>{show(a)}</h3><p>{show(b)}</p></article>' for i,a,b in zip('XY',t['sources'],t['source_text']))
    reports=''.join(f'<article class="report" data-code="{i}"><h3>{show(a)}</h3><p>{show(b)}</p></article>' for i,a,b in zip(codes,t['reports'],t['report_text']))
    tasks=''.join(f'<li>{show(z)}</li>' for z in t['tasks'])
    ans=''.join(f'<li>{show(z)}</li>' for z in t['answers'])
    t={k:show(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l; direction='rtl' if l=='ar' else 'ltr'
    page=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['how']}</h2><div class="grid sources">{src}</div><div class="grid reports">{reports}</div></section>
<section><h2>{t['try']}</h2><ol>{tasks}</ol></section>
<section class="key"><h2>{t['key']}</h2><ol>{ans}</ol></section>
<p class="recap">{t['recap']}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
