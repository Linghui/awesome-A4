from pathlib import Path
from html import escape as escape_html
import re
def e(s):
 return re.sub(r'\(([0-9 +\=]+)\)',r'<bdi dir="ltr">(\1)</bdi>',escape_html(s))
import json
d=Path(__file__).resolve().parent
langs=['en','zh','es','fr','sw','pt','ar']
sizes=(1,2,3,4,5,7)
i18n={}
lines=[piece for locale in langs for piece in (locale,*json.loads((d/'translations'/f'{locale}.json').read_text()))]
assert len(lines)==18*len(langs)
for j in range(0,len(lines),18):
 l,*s=lines[j:j+18]
 assert l in langs and len(s)==17 and l not in i18n,(l,len(s))
 i18n[l]=dict(title=s[0],summary=s[1],instructions=s[2])
 t,m,r,l1,l2=(e(x) for x in s[3:8]);nl='rtl' if l=='ar' else 'ltr'
 rows=''.join(f'<tr><th scope="row">{x}</th><td>{n}</td><td><i></i></td><td><i></i></td></tr>' for x,n in zip('ABCDEF',sizes))
 head=''.join(f'<th scope="col">{e(x)}</th>' for x in s[4:8])
 html=f"""<!doctype html><html lang="{l}" dir="{nl}"><meta charset="utf-8"><title>{e(s[0])}</title><style>
 @page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;color:#111;font:11pt/1.38 'Noto Sans',sans-serif}}html[lang=zh] body{{font-family:'Noto Sans CJK SC',sans-serif}}html[lang=ar] body{{font-family:'Noto Sans Arabic',sans-serif;line-height:1.55}}main{{width:210mm;padding:15mm 14mm}}h1,p,h2{{margin:0}}h1{{font-size:22pt;line-height:1.28}}header p{{margin-top:1.7mm}}header{{border-bottom:.35mm solid;padding-bottom:3mm;margin-bottom:3mm}}table{{border-collapse:collapse;text-align:center;table-layout:fixed;width:100%;margin:3mm 0}}th,td{{border:.25mm solid #555;height:11mm}}i{{display:inline-block;width:8mm;height:8mm;border:.25mm solid #777;border-radius:100%;vertical-align:middle}}h2{{font-size:13pt}}section{{margin-top:3.1mm}}footer{{border-top:.3mm dashed #777;margin-top:8mm;padding-top:2mm;font-size:9.5pt}}footer strong{{font-size:11pt}}p{{overflow-wrap:break-word}}</style>
 <main><header><h1>{e(s[0])}</h1><p>{e(s[1])}</p><p>{e(s[2])}</p></header>
 <p>{t}</p><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>
 <section><h2>{e(s[8])}</h2><p>{e(s[9])}</p></section><section><h2>{e(s[10])}</h2><p>{e(s[11])}</p></section>
 <section><h2>{e(s[14])}</h2><p>{e(s[15])}</p></section>
 <footer><strong>{e(s[12])}</strong><p>{e(s[13])}</p><p>{e(s[16])}</p><p>AwesomeA4 · CC0 1.0</p></footer></main></html>"""
 dest=d/'editions'/l;dest.mkdir(parents=True,exist_ok=True);(dest/'source.html').write_text(html)
assert set(i18n)==set(langs)
obj=dict(id=d.name,category="02-games-and-cards",license="CC0-1.0",pages=1,orientation="portrait",print_mode="single-sided",ink_friendly=True,languages=langs,tags=["reusable","fair sharing","mental math"],created_at="2026-12-09",i18n=i18n)
for loc,info in i18n.items():obj.update({k+'_'+loc:v for k,v in info.items()})
obj['tools_needed']=[]
(d/'meta.json').write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n')
