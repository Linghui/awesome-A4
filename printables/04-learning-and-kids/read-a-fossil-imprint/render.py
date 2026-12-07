import json
from pathlib import Path
from html import escape as h
p=Path(__file__).resolve().parent
# Independent original diagrams, without geographic or species identifications.
shapes=[
 '<path d="M13 52 Q12 32 42 17 Q70 5 108 7 Q103 34 81 51 Q49 74 19 55 Z"/><path d="M7 60 Q45 36 96 14 M30 45q1-9-1-16 m13 10q3-11 1-18 m14 10q3-10 3-16 M41 40q8 8 19 11 m-7-19q11 8 21 9 m-6-17q9 5 18 5"/><path d="M4 9h5m98 52h7" stroke="#aaa"/>',
 '<defs><path id="foot" d="M0 11q-2-4 2-7l-2-8q1-2 3 0l2 4 1-8q2-3 4 0v8l4-4q2-2 3 0l-3 8q2 3 1 7q-7 6-15 0z"/></defs><use href="#foot" x="14" y="52" transform="rotate(-18 21 52)"/><use href="#foot" x="39" y="31" transform="rotate(-19 46 31)"/><use href="#foot" x="64" y="38" transform="rotate(-18 71 38)"/><use href="#foot" x="89" y="15" transform="rotate(-19 96 15)"/>',
 '<path d="M21 50 Q44 12 81 23 Q95 27 98 36"/><path d="M11 16l4-2m86 39h4" stroke="#aaa"/>',
]
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;t={k:h(v) for k,v in json.loads(f.read_text(encoding='utf-8')).items()}
 case=''.join(f'<section><svg viewBox="0 0 120 72" aria-hidden="true"><g fill="none" stroke="#292929" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round">{s}</g></svg><div><h2>{t[k]}</h2><p class="line">{t["see"]}</p><p class="line">{t["choice"]}</p></div></section>' for s,k in zip(shapes,'abc',strict=True))
 html=f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title>
<style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;color:#181818}}
main{{position:relative;width:210mm;height:296.5mm;padding:10mm 12mm;font:11pt/1.42 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}
h1{{font-size:23pt;margin:1mm 0}}h2{{font-size:11pt;margin:0 0 2mm}}p{{margin:1.3mm 0}}.tag{{font-size:8pt;color:#555}}
.key{{border:1px solid #555;padding:2mm 2.6mm;margin:3mm 0}}
.key b{{display:inline-block;margin-inline-end:5mm;font-size:10pt}}
section{{display:grid;grid-template-columns:53mm 1fr;align-items:center;gap:4mm;min-height:43mm;padding-block:3mm;border-bottom:1px solid #888}}
svg{{width:53mm;height:33mm;display:block;border:1px solid #aaa}}
.line{{border-bottom:1px solid #999;min-height:7mm;color:#555;font-size:9pt}}
aside{{margin-top:5mm;border:1px solid #777;padding:2.5mm;font-size:10pt}}footer{{position:absolute;bottom:10mm;inset-inline:12mm;font-size:8pt}}
</style><main><p class="tag"><bdi>AwesomeA4</bdi> · {t['materials']}</p><h1>{t['title']}</h1><p><b>{t['summary']}</b></p><p>{t['context']}</p><p>{t['task']}</p><div class="key"><b>{t['o1']}</b><b>{t['o2']}</b><b>{t['o3']}</b></div>
{case}<aside><b>{t['check']}</b><p>{t['answer']}</p></aside><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 dest=p/'editions'/l/'source.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html,encoding='utf-8')
