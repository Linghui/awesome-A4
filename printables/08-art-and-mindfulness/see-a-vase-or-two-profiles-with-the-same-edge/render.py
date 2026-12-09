from pathlib import Path
from html import escape as e
import json
d=Path(__file__).resolve().parent
langs=['en','zh','es','fr','sw','pt','ar'];lines=[piece for locale in langs for piece in (locale,*json.loads((d/'translations'/f'{locale}.json').read_text()))];assert len(lines)==11*len(langs)
i18n={}
# A new, independently drawn profile polygon; not a tracing.
curve=[(26,7),(33,13),(39,22),(40,29),(37,34),(39,37),(47,45),(46,48),(39,50),(39,54),(42,56),(39,59),(42,62),(38,66),(39,70),(33,75),(28,81),(29,87),(26,93)]
mirror=[(112-x,y) for x,y in curve]
assert len(curve)==len(mirror) and all(x<56 for x,y in curve)
def poly(seq):return ' '.join(f'{x},{y}' for x,y in seq)
def drawing(letter):
 sid='ink'+letter
 shapes=[[(1,7),*curve,(1,93)],[(111,7),*mirror,(111,93)]] if letter=='A' else [curve+mirror[::-1]]
 fills=''.join(f'<polygon points="{poly(z)}" fill="url(#{sid})"/>' for z in shapes)
 outlines=''.join(f'<polyline points="{poly(z)}" fill="none" stroke="#111" stroke-width=".85" stroke-linecap="round" stroke-linejoin="round"/>' for z in (curve,mirror))
 return f'<figure><svg aria-hidden="true" viewBox="0 0 112 100" xmlns="http://www.w3.org/2000/svg"><defs><pattern id="{sid}" width="3.5" height="3.5" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><path d="M0 0V3.5" stroke="#111" stroke-width=".55"/></pattern></defs>{fills}{outlines}<rect x="1" y="7" width="110" height="86" fill="none" stroke="#555" stroke-width=".5"/></svg><figcaption>{letter}</figcaption></figure>'
for k in range(0,len(lines),11):
 l,*s=lines[k:k+11];i18n[l]=dict(title=s[0],summary=s[1],instructions=s[2]);dr='rtl' if l=='ar' else 'ltr'
 page=f"""<!doctype html><html lang="{l}" dir="{dr}"><meta charset="utf-8"><title>{e(s[0])}</title><style>
 @page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;color:#111;font:11.2pt/1.42 'Noto Sans',sans-serif}}html[lang=zh] body{{font-family:'Noto Sans CJK SC',sans-serif}}html[lang=ar] body{{font-family:'Noto Sans Arabic',sans-serif;line-height:1.57}}main{{width:210mm;padding:16mm 14mm}}html[lang=ar] main{{padding-top:19mm}}h1,h2,p,figure{{margin:0}}h1{{font-size:22pt;line-height:1.28}}h2{{font-size:13pt}}header p{{margin-top:1.7mm}}header{{border-bottom:.3mm solid;padding-bottom:3mm;margin-bottom:3mm}}.figs{{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin:3mm 0 4mm}}figure{{text-align:center}}figure svg{{display:block;width:100%;height:58mm}}figcaption{{font-weight:700}}section{{margin-top:3.5mm}}footer{{border-top:.26mm dashed #777;margin-top:5mm;padding-top:2mm}}.credit{{font-size:9pt;margin-top:2mm}}</style>
 <main><header><h1>{e(s[0])}</h1><p>{e(s[1])}</p><p>{e(s[2])}</p></header><p>{e(s[3])}</p><div class="figs">{drawing('A')}{drawing('B')}</div>
 <section><h2>{e(s[4])}</h2><p>{e(s[5])}</p></section>
 <footer><h2>{e(s[6])}</h2><p>{e(s[7])}</p><section><h2>{e(s[8])}</h2><p>{e(s[9])}</p></section><p class="credit"><bdi>Edgar Rubin (1915) · AwesomeA4 · CC0 1.0</bdi></p></footer></main></html>"""
 dest=d/'editions'/l;dest.mkdir(parents=True,exist_ok=True);(dest/'source.html').write_text(page)
assert set(i18n)==set(langs)
m=dict(id=d.name,category="08-art-and-mindfulness",license="CC0-1.0",pages=1,orientation="portrait",print_mode="single-sided",ink_friendly=True,languages=langs,tags=['visual perception','reusable','art'],created_at='2026-12-09',i18n=i18n)
for l,t in i18n.items():m.update({k+'_'+l:v for k,v in t.items()})
m['tools_needed']=[]
(d/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
