"""Render a one-page timetable puzzle in each supported locale."""
from html import escape
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
LANGS = ('en','zh','fr','es','sw','pt','ar')
N = 6
solutions = []
for a, b, c in product(range(N), repeat=3):
    if b not in (2,3) or c == 0 or a >= c:
        continue
    spans = [{a,a+1},{b},{c-1},{c,c+1}]
    if set.union(*spans) == set(range(N)) and sum(map(len,spans)) == N:
        board = ['']*N
        for i, cells in enumerate(spans):
            for cell in cells:
                board[cell] = i
        solutions.append(board)
assert solutions == [[0,0,1,2,3,3]], solutions
CSS = '''
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;color:#191919;background:#fff}
main{width:210mm;padding:12mm 14mm;font:13pt/1.4 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}
h1,h2,p{margin:0}
h1{font-size:25pt;line-height:1.16;margin:3mm 0}
h2{font-size:14pt;margin-bottom:2mm}
small{font-size:9.5pt}
header{border-bottom:.3mm solid;padding-bottom:4mm}
section{margin-top:5mm}
ul{margin:0;padding-inline-start:6mm}
li{margin:0.8mm 0}
table{width:100%;border-collapse:collapse;margin-top:1.5mm}
th,td{border:.24mm solid #555;padding:1mm 2.5mm;text-align:start}
th{font-weight:600;font-size:11pt}
td{height:11mm}
th:first-child{width:37%}
.key{border:.28mm dashed #555;padding:3mm 4mm;font-size:10.5pt}
.key h2{font-size:12pt}
.key p+p{margin-top:1mm}
footer{margin-top:4mm;font-size:9pt}
'''
def time(slot):
    m=slot*15
    return f'{9+m//60:02}:{m%60:02}'
def interval(start,end):
    return f'<bdi dir="ltr">{time(start)}–{time(end)}</bdi>'
for lang in LANGS:
    t = {k:escape(v) for k,v in json.loads((ROOT/'translations'/f'{lang}.json').read_text()).items()}
    labels=[t[k] for k in ('drawing','reading','setup','folding')]
    t.update(lang=lang, direction='rtl' if lang=='ar' else 'ltr', css=CSS,
             rows=''.join(f'<tr><td>{interval(i,i+1)}</td><td></td></tr>' for i in range(N)),
             answer=' · '.join(f'{interval(i,j)} {labels[solutions[0][i]]}' for i,j in [(0,2),(2,3),(3,4),(4,6)]))
    p=ROOT/'editions'/lang/'source.html';p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text('''<!doctype html><html lang="{lang}" dir="{direction}"><meta charset="utf-8">
<title>{title}</title><style>{css}</style><main>
<header><small>AwesomeA4 · {print}</small><h1>{title}</h1><p>{summary}</p></header>
<section><h2>{clues}</h2><ul><li>{rule1}</li><li>{rule2}</li><li>{rule3}</li><li>{rule4}</li></ul></section>
<section><h2>{fill}</h2><table><thead><tr><th scope="col">{time}</th><th scope="col">{activity}</th></tr></thead><tbody>{rows}</tbody></table></section>
<section class="key"><h2>{key}</h2><p>{answer}</p><p>{proof}</p></section>
<footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer>
</main></html>'''.format(**t),encoding='utf-8')
