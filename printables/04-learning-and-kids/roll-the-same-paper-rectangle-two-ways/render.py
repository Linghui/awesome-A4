from pathlib import Path
from html import escape as html_escape
import json,re,math
d=Path(__file__).resolve().parent
langs=['en','zh','es','fr','sw','pt','ar']; lines=[piece for locale in langs for piece in (locale,*json.loads((d/'translations'/f'{locale}.json').read_text()))]
assert len(lines)==15*len(langs)
assert math.isclose(math.pi*(24/(2*math.pi))**2*12,2*math.pi*(12/(2*math.pi))**2*24)
i18n={}
def e(t):return re.sub(r'12 × 24', '<bdi dir="ltr">12 × 24</bdi>',html_escape(t))
def tube(w,h):
 x=50-w/2;X=x+w;y=51-h;Y=y+h;g=w/10
 return f'<svg aria-hidden="true" viewBox="0 0 100 62" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="currentColor" stroke-width="1.5"><ellipse cx="50" cy="{y}" rx="{w/2}" ry="{g}"/><path d="M{x} {y}V{Y} A{w/2} {g} 0 0 0 {X} {Y}V{y}"/><path stroke-dasharray="2.5 2.5" d="M{x} {Y} A{w/2} {g} 0 0 1 {X} {Y}"/></g></svg>'
rect='<svg class="net" aria-hidden="true" viewBox="0 0 180 85" xmlns="http://www.w3.org/2000/svg"><rect x="32" y="18" width="112" height="56" fill="none" stroke="currentColor" stroke-width="1.5"/><g fill="currentColor" font-size="11" text-anchor="middle" font-family="sans-serif"><text x="88" y="13">24</text><text x="20" y="50">12</text></g></svg>'
for k in range(0,len(lines),15):
 l,*s=lines[k:k+15]
 i18n[l]=dict(title=s[0],summary=s[1],instructions=s[2])
 dr='rtl' if l=='ar' else 'ltr'
 page=f"""<!doctype html><html lang="{l}" dir="{dr}"><meta charset="utf-8"><title>{e(s[0])}</title><style>
 @page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;color:#111;font:11pt/1.4 'Noto Sans',sans-serif}}html[lang=zh] body{{font-family:'Noto Sans CJK SC',sans-serif}}html[lang=ar] body{{font-family:'Noto Sans Arabic',sans-serif;line-height:1.56}}main{{width:210mm;padding:15mm 14mm}}html[lang=ar] main{{padding-top:18mm}}h1,p,h2{{margin:0}}h1{{font-size:22pt;line-height:1.25}}header p{{margin-top:1.6mm}}header{{border-bottom:.3mm solid;padding-bottom:3mm;margin-bottom:3mm}}h2{{font-size:13pt}}aside{{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:4mm}}article{{border:.25mm solid #555;padding:3mm}}svg.net{{display:block;width:60mm;height:28mm;margin:2mm auto 0}}article svg{{display:block;width:40mm;height:27mm;margin:0 auto 2mm}}section{{margin-top:4mm}}footer{{border-top:.26mm dashed #777;margin-top:7mm;padding-top:2.5mm}}.credit{{font-size:9pt;margin-top:2mm}}</style>
 <main><header><h1>{e(s[0])}</h1><p>{e(s[1])}</p><p>{e(s[2])}</p></header>
 <p>{e(s[3])}</p>{rect}<aside><article>{tube(72,24)}<h2>{e(s[4])}</h2><p>{e(s[5])}</p></article><article>{tube(36,48)}<h2>{e(s[6])}</h2><p>{e(s[7])}</p></article></aside>
 <section><h2>{e(s[8])}</h2><p>{e(s[9])}</p></section><section><h2>{e(s[12])}</h2><p>{e(s[13])}</p></section><footer><h2>{e(s[10])}</h2><p>{e(s[11])}</p><p class="credit">AwesomeA4 · CC0 1.0</p></footer></main></html>"""
 dest=d/'editions'/l;dest.mkdir(parents=True,exist_ok=True);(dest/'source.html').write_text(page)
assert set(i18n)==set(langs)
m=dict(id=d.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',ink_friendly=True,languages=langs,tags=['paper craft','geometry','reusable'],created_at='2026-12-09',i18n=i18n)
for l,t in i18n.items(): m.update({k+'_'+l:v for k,v in t.items()})
m['tools_needed']=[]
(d/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
