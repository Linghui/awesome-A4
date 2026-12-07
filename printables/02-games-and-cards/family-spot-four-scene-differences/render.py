import json
from pathlib import Path
from html import escape as h
p=Path(__file__).resolve().parent
def scene(alternate):
    sun='<g><circle r="8"/><path d="M0-13v-3m0 29v3m-13-16h-3m29 0h3m-25-9-2-2m20 2 2-2m-20 20-2 2m20-2 2 2"/></g>'
    return {
      'frame':'<rect x="1" y="1" width="298" height="146" rx="3" stroke="#888" stroke-width=".9"/>',
      'ground':'<path d="M12 119c24-7 49-8 72-5m106-3c31-3 66-4 98 3M21 128l4-3m4 10 3-4m218 3 3-3m18-4 4-3"/>',
      'roof':'<path d="M83 79l49-41 59 31v12l-59-31-49 41z M89 86v28h89V75"/>',
      'door':'<path d="M119 114V92q0-9 9-9t9 9v22"/><path d="M131 100h2"/>',
      'lower-window':'<path d="M149 88h18v15h-18zm9 0v15m-9-7.5h18"/>',
      'tree':'<path d="M213 114q6-21 3-29l-12-9m10 15-15-1m19 1q9-6 13-13m-9 36q-3-16 6-25m-8 3-1-21 M197 86q-11 2-15-5-4-6 1-11-4-7 4-12 0-9 10-10 4-9 14-6 6-5 13 1 11-4 16 5 11 0 12 11 6 8 0 13 2 12-10 14-8 3-12-1"/>',
      'upper-leaves':'<path d="M203 66q-13 0-11-8 10-2 11 8Zm25-5q1-10 10-9 3 9-10 9Z"/>',
      'lower-leaf':'' if alternate else '<path d="M203 89q-12 8-13 0 5-6 13 0Z"/>',
      'cloud':'<path d="M35 52q-7-6 1-10 4-3 8 0 3-9 11-7 8 0 10 8 10 0 10 9z"/>',
      'flower':'<path d="M66 113v-9m0 6q-5-4-7-1m7 0q5-5 8-4"/><circle cx="66" cy="102" r="3"/>',
      'fence':'<path d="M22 111V91l4-4 4 4v20m9-2V90l4-4 4 4v18m9-1V89l4-4 4 4v6m-34 0 9-1m8 0 9-1m-26 8 9-1m8 0 9-1"/>',
      'sun':f'<g transform="translate({164 if alternate else 102} 24)">{sun}</g>',
      'attic':'<rect x="127" y="66" width="10" height="10"/>' if alternate else '<circle cx="132" cy="71" r="5.6"/>',
      'path':'<path d="M119 115q-3 14-28 28m47-28q5 13 30 28"/><ellipse cx="128" cy="119" rx="5" ry="1.6"/><ellipse cx="125" cy="126" rx="8" ry="2"/><ellipse cx="121" cy="133" rx="9" ry="2.2"/>',
      'fourth-stone':'<ellipse cx="117" cy="140" rx="10" ry="2.3"/>' if alternate else '',
    }
a,b=scene(False),scene(True)
assert a.keys()==b.keys()
assert {k for k in a if a[k]!=b[k]}=={'sun','attic','lower-leaf','fourth-stone'}
def art(data):
 return '<svg viewBox="0 0 300 148" role="presentation"><g fill="none" stroke="#222" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+''.join(f'<g data-feature="{k}">{v}</g>' for k,v in data.items())+'</g></svg>'
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;t={k:h(v) for k,v in json.loads(f.read_text()).items()}
 html=f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title>
<style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;color:#1c1c1c}}
main{{position:relative;width:210mm;height:296.7mm;padding:10.5mm 12mm;font:11pt/1.39 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}
p{{margin:0}}h1{{font-size:24pt;line-height:1.14;margin:1.4mm 0}}.tag{{font-size:8.6pt;color:#505050}}
.lead{{font-weight:700;margin:0 0 2mm}}.rules{{border-block-start:1px solid #666;padding-top:1.4mm;font-size:10.3pt}}.rules p+p{{margin-top:1mm}}
figure{{width:150mm;margin:3mm auto 0}}figcaption{{font-size:10pt;font-weight:700;margin:0 0 .8mm}}svg{{width:150mm;height:74mm;display:block}}
aside{{position:absolute;bottom:11mm;inset-inline:12mm;border-top:.4mm dashed #777;padding-top:2mm;font-size:9.2pt;min-height:32mm}}
aside .fold{{font-size:8pt;color:#555;margin-bottom:1.2mm}}.brand{{position:absolute;bottom:0;inset-inline-end:0;font-size:8pt;color:#555}}
[lang="zh"] h1,[lang="zh"] figcaption,[lang="zh"] b,[lang="zh"] .lead{{font-weight:400}}
</style><main><p class="tag">{t['materials']}</p><h1>{t['title']}</h1><p class="lead">{t['summary']}</p>
<section class="rules"><p>{t['r1']}</p><p>{t['r2']}</p></section>
<figure><figcaption>{t['first']}</figcaption>{art(a)}</figure><figure><figcaption>{t['second']}</figcaption>{art(b)}</figure>
<aside><p class="fold">{t['fold']}</p><p><b>{t['key']}</b></p><p>{t['answers']}</p><p class="brand"><bdi>AwesomeA4 · CC0 1.0</bdi></p></aside></main></html>'''
 dest=p/'editions'/l/'source.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html,encoding='utf-8')
