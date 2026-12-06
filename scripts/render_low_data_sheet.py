"""Generate vector-only A4 editions for the first five intake works."""
from html import escape as h
from pathlib import Path
import json

root = Path.cwd()
layout = json.loads((root / 'meta.json').read_text())['layout']
styles = '''
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;background:white;color:#161616}
main{width:210mm;height:297mm;padding:10mm 12mm;font-family:"Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif;font-size:11.5pt;line-height:1.35;position:relative}
h1{font-weight:normal;font-size:23pt;line-height:1.12;margin:0 0 2.5mm}
p{margin:0 0 3mm}
.small{font-size:9pt;color:#333;margin-bottom:4mm}
svg{display:block;max-width:100%;margin:1mm auto 3mm}
table{width:100%;border-collapse:collapse;table-layout:fixed}
th,td{border:1px solid #555;text-align:center;padding:1.25mm;font-weight:400}
.seed th,.seed td{height:29mm;text-align:start}
.story{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.story section{height:92mm;border:1px solid;padding:3mm}
h2{font-weight:normal;font-size:12pt;margin:0 0 2mm}
.borrow{display:grid;grid-template-columns:1fr 1fr;gap:2mm}
.borrow section{min-height:52mm;border:1px dashed #444;padding:2mm}
.borrow table{font-size:8.4pt}
.borrow td{height:5.6mm}
.borrow th{padding:1mm .4mm;overflow-wrap:anywhere}
footer{position:absolute;bottom:9mm;inset-inline:12mm;font-size:8.5pt;border-top:1px solid #777;padding-top:2mm}
'''


def table(head, rows, extra=''):
    return f'<table class="{extra}"><thead><tr>' + ''.join(f'<th scope="col">{h(x)}</th>' for x in head) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{h(str(x))}</td>' for x in row) + '</tr>' for row in rows) + '</tbody></table>'


def bridge(label, folded):
    folds = '<path d="M.3 14H170.3M.3 54H170.3" stroke-dasharray="2 1"/>' if folded else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="170.6mm" height="68.6mm" viewBox="0 0 170.6 68.6" aria-hidden="true"><g fill="none" stroke="#222" stroke-width=".3"><rect x=".3" y=".3" width="170" height="68"/>{folds}</g><text x="85.3" y="36" fill="#333" font-size="4" direction="ltr" text-anchor="middle">{h(label)}</text></svg>'


def soundmap():
    return '<svg xmlns="http://www.w3.org/2000/svg" width="91mm" height="82mm" viewBox="0 0 91 82" aria-hidden="true"><g stroke="#333" stroke-width=".32" fill="none"><circle cx="45.5" cy="41" r="38"/><circle cx="45.5" cy="41" r="24" stroke-dasharray="1 2"/><circle cx="45.5" cy="41" r="11" stroke-dasharray="1 2"/></g><circle cx="45.5" cy="41" r="1.7" fill="#222"/></svg>'


for tr in sorted((root / 'translations').glob('*.json')):
    lang = tr.stem
    t = json.loads(tr.read_text())
    rtl = lang == 'ar'
    label, aux = t['heading'], t['labels']
    if layout == 'bridge':
        a,b = ('أ','ب') if rtl else ('A','B')
        figures = bridge(a,False) + bridge(b,True) + table([label, f'{a} · {aux}', f'{b} · {aux}'], [(i,'','') for i in range(1,4)])
    elif layout == 'seed':
        figures = table([label,aux],[(i,'') for i in range(1,8)],'seed')
    elif layout == 'listen':
        figures = ''.join(f'<section><h2>{h(x)}</h2>{soundmap()}</section>' for x in (label,aux))
    elif layout == 'story':
        figures = '<div class="story">' + ''.join(f'<section><h2>{i}. {h(x)}</h2></section>' for i,x in enumerate(label.split('|'),1)) + '</div>'
    elif layout == 'borrow':
        card = f'<section><h2>{h(label)}: __________________</h2>{table(aux.split("|"),[("","","","")]*4)}</section>'
        figures = '<div class="borrow">' + card*6 + '</div>'
    else:
        raise ValueError(f'Unknown layout {layout}')
    page_dir = root / 'editions' / lang
    page_dir.mkdir(parents=True, exist_ok=True)
    (page_dir/'source.html').write_text(f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8">
<title>{h(t['title'])}</title><style>{styles}</style>
<main><h1>{h(t['title'])}</h1><p>{h(t['body'])}</p>
<p class="small">{h(t['print'])}</p>{figures}
<footer><bdi>awesome-A4 · CC0 1.0</bdi></footer></main>
</html>
""",encoding='utf-8')
