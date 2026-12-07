from html import escape
from pathlib import Path
from collections import deque
import json,re
root=Path(__file__).resolve().parent
nodes={'A':(18,46),'B':(116,15),'C':(76,69),'D':(139,48),'E':(138,87),'F':(210,47)}
edges=('AB','BF','AC','CD','DF','CE','EF')
def paths(closed):
    queue=deque([('A',)]); found=[]
    while queue:
        p=queue.popleft()
        if found and len(p)>len(found[0]): break
        if p[-1]=='F': found.append(p); continue
        for link in edges:
            if link==closed or p[-1] not in link: continue
            other=link.replace(p[-1],'')
            if other not in p:queue.append(p+(other,))
    return {''.join(p) for p in found}
assert paths(None)=={'ABF'}
assert paths('AB')=={'ACDF','ACEF'}
assert paths('CD')=={'ABF'}
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#161616}
main{width:210mm;max-width:100%;padding:11mm 13mm;font:11pt/1.43 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p,ol{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}
header{padding-bottom:2mm;border-bottom:.35mm solid #333}.sub{font-size:12pt;margin-top:1mm}.print{font-size:10pt;margin-top:2mm}
section{margin-top:4.2mm;break-inside:avoid}
.map{border:.25mm solid #555;padding:2mm;display:flex;justify-content:center}.map svg{display:block;width:140mm;height:63mm;max-width:100%;direction:ltr}.map text{font:700 8.3px 'Noto Sans',sans-serif;text-anchor:middle;fill:#171717}
ol{margin-top:1mm;padding-inline-start:6mm}li+li{margin-top:1.4mm}.key{border-top:.3mm dashed #555;padding-top:1.8mm}
aside{margin-top:2.5mm}.route{font-family:'Noto Sans',sans-serif;white-space:nowrap}footer{margin-top:2.5mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def map_svg():
    lines=''.join(f'<line data-link="{a}{b}" x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}"/>' for a,b in edges)
    circles=''.join(f'<circle cx="{x}" cy="{y}" r="8"/> 'for x,y in nodes.values())
    labels=''.join(f'<text x="{x}" y="{y+2.9}" direction="ltr">{a}</text>' for a,(x,y) in nodes.items())
    return f'<svg viewBox="0 0 229 103" dir="ltr" aria-hidden="true"><g fill="none" stroke="#222" stroke-width="1.9">{lines}</g><g fill="white" stroke="#222" stroke-width="1.8">{circles}</g>{labels}</svg>'
def with_routes(s):
    out=[];at=0
    for m in re.finditer(r'\{([A-F](?:–[A-F])*)\}',s):
        out.extend((escape(s[at:m.start()]),f'<bdi class="route" dir="ltr">{escape(m[1])}</bdi>'))
        at=m.end()
    return ''.join(out)+escape(s[at:])
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    assert '{A–B–F}' in t['answers'][0] and '{A–B–F}' in t['answers'][2] and all(z in t['answers'][1] for z in ('{A–C–D–F}','{A–C–E–F}'))
    q=''.join(f'<li>{with_routes(z)}</li>' for z in t['tasks'])
    a=''.join(f'<li>{with_routes(z)}</li>' for z in t['answers'])
    t={k:with_routes(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l;direction='rtl' if l=='ar' else 'ltr'
    page=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['how']}</h2><p>{t['rules']}</p></section>
<section class="map">{map_svg()}</section>
<section><h2>{t['try']}</h2><ol>{q}</ol></section>
<section class="key"><h2>{t['key']}</h2><ol>{a}</ol></section>
<aside>{t['again']}</aside><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
