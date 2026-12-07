import json,re
from html import escape
from pathlib import Path
p=Path(__file__).resolve().parent
def h(s):return re.sub(r'\[([^]]+)\]',r'<bdi dir="ltr">\1</bdi>',escape(s))
def x(k):return 90+13*k
def line(example=False):
 start,steps=-3,5
 assert start+steps==2 and -2+6==4 and 3-7==-4
 assert x(1)-x(0)==13 and x(-1)-x(-2)==13
 rect='<rect x=".5" y=".5" width="179" height="51" rx="1"/>'
 folds=''.join(f'<path d="M{a} 1v7m0 36v7" stroke-dasharray="1.6 1"/>' for a in (44.5,135.5))
 ticks=''.join(f'<path d="M{x(i)} {24 if i else 22}v{5 if i else 9}"/>' for i in range(-6,7))
 nums=''.join(f'<text x="{x(i)}" y="39">{i if i>=0 else "−"+str(-i)}</text>' for i in range(-6,7))
 jumps=''.join(f'<path d="M{x(j)+1} 21 Q{x(j)+6.5} 9 {x(j+1)-1} 21m-3 -2 3 2 -1 -3"/>' for j in range(start,start+steps))
 return f'<svg class="axis" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 52" direction="ltr" aria-hidden="true"><g stroke="#222" stroke-width=".45" fill="none">{jumps if example else rect+folds}<path d="M8 27h164m-3-2 3 2-3 2M11 25l-3 2 3 2"/>{ticks}</g><g font-size="4.2" fill="#111" text-anchor="middle" direction="ltr">{nums}</g></svg>'
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;t={k:h(v) for k,v in json.loads(f.read_text()).items()}
 html=f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title>
<style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;color:#111}}main{{position:relative;width:210mm;height:297mm;padding:11mm 14mm;font:11pt/1.41 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}
h1{{margin:0 0 2mm;font-size:23pt;line-height:1.19}}h2{{font-size:13pt;margin:4.4mm 0 1.7mm}}p{{margin:0 0 1.8mm}}.small{{font-size:9.3pt}}.axis{{display:block;width:100%;height:47mm;direction:ltr}}
.task{{display:grid;grid-template-columns:1fr 29mm;align-items:end;gap:4mm;border-block-end:.25mm solid #bbb;padding-block:2.6mm}}.write{{border-block-end:.3mm solid #222;margin-block-end:1mm}}.answer{{margin-block-start:4mm;border:.3mm dotted #555;padding:2.5mm}}.answer p{{margin-block-end:0}}footer{{position:absolute;inset-inline:14mm;bottom:11mm;border-block-start:.2mm solid #999;padding-block-start:1mm;font-size:8pt}}
</style><main><h1>{t['title']}</h1><p>{t['summary']}</p><p class="small">{t['instructions']}</p><p>{t['intro']}</p>
<h2>{t['pocket']}</h2><p class="small">{t['fold']}</p>{line()}
<h2>{t['example']}</h2><p>{t['steps']}</p>{line(True)}
<h2>{t['try']}</h2><p class="small">{t['hint']}</p><div class="task"><span>1. {t['one']}</span><span class="write"></span></div><div class="task"><span>2. {t['two']}</span><span class="write"></span></div>
<div class="answer"><strong>{t['answers']}</strong><p>{t['solutions']}</p></div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""
 dest=p/'editions'/l/'source.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html,encoding='utf-8')
