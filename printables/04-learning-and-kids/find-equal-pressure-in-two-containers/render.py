from pathlib import Path
p=Path(__file__).parent
data={'A':(30,78),'B':(64,112),'C':(64,88),'D':(30,102)}
assert [v-u for u,v in data.values()]==[48,48,24,72]
svg='''<svg viewBox="0 0 450 166" xmlns="http://www.w3.org/2000/svg" role="img" dir="ltr">
<path d="M43 30H105L132 132H13Z M239 64H412L426 148H219Z" fill="#f8f8f8" stroke="none"/>
<path d="M48 15L13 132H132L101 15 M253 20L219 148H426L404 20" fill="none" stroke="#252525" stroke-width="2.2"/>
<path d="M43 30H105 M241.3 64H411.6" stroke="#292929" stroke-width="2.2"/>
<path d="M145 30v72m-4 -72h8m-8 24h8m-8 24h8m-8 24h8 M438 64v48m-4 -48h8m-8 24h8m-8 24h8" stroke="#333" stroke-width="1.3" fill="none"/>
<path d="M85 78h56M85 102h56M338 88h96M338 112h96" stroke="#444" stroke-dasharray="2 4"/>
<g fill="white" stroke="#232323" stroke-width="1.15"><circle cx="70" cy="78" r="11"/><circle cx="70" cy="102" r="11"/><circle cx="325" cy="88" r="11"/><circle cx="325" cy="112" r="11"/></g>
<g text-anchor="middle" font-size="13" fill="#171717"><text x="70" y="83">A</text><text x="70" y="107">D</text><text x="325" y="93">C</text><text x="325" y="117">B</text></g></svg>'''
css='''@page{size:A4;margin:16mm}body{margin:0;color:#181818;font:13pt/1.43 "Noto Sans",sans-serif}h1{font-size:25pt;font-weight:500;margin:0 0 3mm}h2{font-size:13.4pt;margin:0}p{margin:0 0 4mm}.small{font-size:11pt}.picture{border:1px solid #888;padding:4mm;margin:4mm 0}.picture svg{display:block;width:100%}.picture p{margin:1mm 0}.prompts{margin:3mm 0; padding-inline-start:8mm}li{margin:1.5mm 0}footer{border-top:1px dashed #777;margin-top:7mm;padding-top:4mm}'''

import json
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; v=json.loads(f.read_text())
 title,sub,intro,note,headline,q1,q2,q3,key,ans,credit=v
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 dr='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}html[lang=zh-Hans] :is(h1,h2,strong){{font-weight:400}}</style><h1>{title}</h1><p class="small">{sub}</p><p>{intro}</p><div class="picture">{svg}<p class="small">{note}</p></div><h2>{headline}</h2><ol class="prompts"><li>{q1}</li><li>{q2}</li><li>{q3}</li></ol><footer><p><strong>{key}</strong> {ans}</p><p class="small">{credit}</p></footer></html>''')
