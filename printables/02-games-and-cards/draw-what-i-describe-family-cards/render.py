import json
from pathlib import Path
from html import escape as h
p=Path(__file__).resolve().parent
patterns=[
 [(0,0,'circle'),(1,2,'triangle'),(2,1,'square')],
 [(0,2,'square'),(1,0,'circle'),(2,2,'triangle')],
 [(0,1,'triangle'),(1,1,'square'),(2,0,'circle')],
 [(0,2,'triangle'),(1,0,'square'),(2,1,'circle')],
]
demo=[(0,1,'circle'),(1,2,'square'),(2,0,'triangle')]
geos={'circle':'<circle r="7"/>','square':'<rect x="-7" y="-7" width="14" height="14" rx="0.4"/>','triangle':'<path d="M0 -8 L8 7 H-8 Z"/>'}
for pat in patterns+[demo]:
 assert len(set((r,c) for r,c,_ in pat))==3 and set(s for _,_,s in pat)==set(geos)
assert len(set(tuple(pat) for pat in patterns+[demo]))==5
def board(items=()):
 marks=''.join(f'<g transform="translate({15+30*c} {15+30*r})">{geos[k]}</g>' for r,c,k in items)
 return ('<svg viewBox="0 0 90 90" role="presentation"><rect x="0.65" y="0.65" width="88.7" height="88.7" fill="none" stroke-width="1.25"/><path d="M30 0v90m30-90v90M0 30h90m-90 30h90" fill="none" stroke="#737373" stroke-width="0.85"/><g stroke-width="1.65" fill="none" stroke-linejoin="round">'+marks+'</g></svg>')
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;t={k:h(v) for k,v in json.loads(f.read_text()).items()}
 cards=''.join(f'<section class="card"><bdi>{i}</bdi>{board(pat)}</section>' for i,pat in enumerate(patterns,1))
 rows=''.join(f'<span>{t[k]}</span>' for k in ('top','middle','bottom'))
 cols=''.join(f'<span>{t[k]}</span>' for k in ('left','center','right'))
 key=''.join(f'<svg viewBox="-11 -11 22 22" role="presentation"><g fill="none" stroke-width="1.4">{geo}</g></svg>' for geo in geos.values())
 html=f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title>
<style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;color:#1e1e1e}}
main{{position:relative;width:210mm;height:296.6mm;padding:11mm 13mm;font:11pt/1.43 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}
p{{margin:0}}.tag{{font-size:8.6pt;color:#4d4d4d}}h1{{font-size:24pt;line-height:1.2;margin:2mm 0 1mm}}
.lead{{font-size:11pt;font-weight:700;margin-bottom:3mm}}
.rules{{border-block-start:1px solid #606060;padding:2.2mm 0 0;font-size:10.5pt}}.rules p{{margin:.85mm 0}}h2{{font-size:12pt;line-height:1.3;margin:0 0 1.8mm}}
.secret{{margin-top:4mm}}.cards{{display:grid;grid-template-columns:repeat(4,1fr);border:.75px dashed #717171}}
.card{{display:grid;place-items:center;padding:1.5mm 1.6mm 2.3mm;gap:.9mm}}.card+.card{{border-inline-start:.75px dashed #717171}}.card bdi{{font-size:9pt;font-weight:700}}svg{{stroke:#242424;display:block}}.card svg{{width:34mm;height:34mm}}
.work{{margin-top:5mm;display:grid;grid-template-columns:0.83fr 1.17fr;gap:5mm;border-bottom:1px solid #888;padding-bottom:4mm}}
.example{{padding-inline-end:4mm;border-inline-end:1px solid #aaa}}.example svg{{width:31mm;height:31mm;margin-bottom:1.8mm}}.example p{{font-size:9.5pt}}
.draw h2{{margin-bottom:2.4mm}}.labeled{{width:100%;display:grid;direction:ltr;justify-content:center;grid-template-columns:18mm 53mm;align-items:stretch;gap:1mm 2mm}}.labeled svg{{width:53mm;height:53mm;grid-column:2;grid-row:2}}
.columns,.rows{{font-size:8pt;line-height:1.1;text-align:center}}.columns{{grid-area:1/2;display:grid;grid-template-columns:repeat(3,1fr);align-items:end}}.rows{{grid-area:2/1;display:grid;grid-template-rows:repeat(3,1fr);align-items:center}}
.check{{margin-top:2.5mm;display:flex;align-items:center;justify-content:space-between;gap:1mm;font-size:9.5pt}}.boxes{{display:flex;gap:2mm}}.boxes i{{display:block;width:3.4mm;height:3.4mm;border:1px solid #3b3b3b}}
.access{{margin-top:3.5mm;border:1px solid #7a7a7a;padding:2.5mm 3mm;font-size:9.5pt}}.access h2{{font-size:10.5pt;margin:0 0 .7mm}}.key{{display:flex;align-items:center;gap:2mm;margin-top:1.5mm;font-weight:700;font-size:8.8pt}}.key svg{{width:7mm;height:7mm}}footer{{position:absolute;inset-inline:13mm;bottom:10mm;font-size:8pt;color:#505050}}
</style><main><p class="tag">{t['materials']}</p><h1>{t['title']}</h1><p class="lead">{t['summary']}</p>
<section class="rules"><p>{t['r1']}</p><p>{t['r2']}</p><p>{t['r3']}</p></section>
<section class="secret"><h2>{t['secret']}</h2><div class="cards">{cards}</div></section>
<section class="work"><section class="example"><h2>{t['example']}</h2>{board(demo)}<p>{t['explain']}</p></section>
<section class="draw"><h2>{t['draw']}</h2><div class="labeled"><div class="columns">{cols}</div><div class="rows">{rows}</div>{board()}</div><div class="check"><b>{t['check']}</b><div class="boxes" aria-hidden="true"><i></i><i></i><i></i></div></div></section></section>
<aside class="access"><h2>{t['access']}</h2><p>{t['alternate']}</p><div class="key"><span>{t['shapes']}</span>{key}</div></aside>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 dest=p/'editions'/l/'source.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html,encoding='utf-8')
