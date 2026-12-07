"""Generate offline, one-page A4 pictograph lessons with identical data."""
import json
from html import escape
from pathlib import Path
ROOT=Path(__file__).resolve().parent
COUNTS={'circle':6,'triangle':5,'square':3}
DECOR={'balloon':(1,1),'pinwheel':(3,0),'ribbon':(0,0)}
def chart(full,half):
    assert half in (0,1)
    return full*2+half
assert list(COUNTS.values())==[6,5,3] and sum(COUNTS.values())==14
assert [chart(*v) for v in DECOR.values()]==[3,6,0] and chart(*DECOR['pinwheel'])-chart(*DECOR['balloon'])==3
def tally(n):
    marks=[]
    for block in range(n//5+1):
        cnt=min(5,n-block*5)
        if cnt==0:
            continue
        x=2+22*block
        marks += [f'M{x+i*4} 4v12' for i in range(min(cnt,4))]
        if cnt==5:
            marks += [f'M{x-1} 14l14 -8']
    return f'<svg class="tally" width="47" height="21" viewBox="0 0 47 21" aria-hidden="true"><path d="{" ".join(marks)}"/></svg>'
def diamond(half=False):
    d='M11 2 2 11 11 20Z' if half else 'M11 2 2 11 11 20 20 11Z'
    return f'<svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="{d}"/></svg>'
def pictures(full,half):
    return diamond()*full+diamond(True)*half if full or half else '—'
CSS="""
@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#171717}
main{width:210mm;height:297mm;padding:12mm 13mm;font:11pt/1.35 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}
h1{font-size:23pt;line-height:1.18;margin:0 0 2mm}
h2{font-size:14pt;line-height:1.22;margin:0 0 1.5mm}p{margin:0 0 2mm}
.eyebrow,.credit,.print{font-size:8.8pt;color:#444}
.eyebrow{margin-bottom:1.5mm;font-weight:650}
header{padding-bottom:3mm;border-bottom:0.32mm solid #333}
section{margin-top:5mm}
.key{display:flex;flex-wrap:wrap;gap:2mm 5mm;border:0.25mm solid #777;padding:2mm 3mm;margin:2.6mm 0}
.key span,.symbols{display:flex;align-items:center;gap:2mm;min-width:0}
svg{stroke:#222;fill:none;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;flex:none}.tally{stroke-width:2}
table{border-collapse:collapse;width:100%;table-layout:fixed;margin-block:1.8mm}
:is(td,th){border:0.24mm solid #888;padding:2mm 3mm;vertical-align:middle;text-align:start}
th{font-size:10.2pt;font-weight:650}tr{height:10.5mm}.response{margin-top:2.1mm}
.answers{border-top:0.25mm dashed #555;padding-top:3mm;font-size:9.5pt}
.answers h2{font-size:11pt}.answers p{margin-bottom:1.5mm}.credit{margin-top:2mm}
@media print{*{print-color-adjust:exact}}
"""
for f in sorted((ROOT/'translations').glob('*.json')):
    lang=f.stem
    t={k:escape(v) for k,v in json.loads(f.read_text()).items()}
    td1=''.join(f'<tr><th scope="row">{t[k]}</th><td>{tally(n)}</td><td></td></tr>' for k,n in COUNTS.items())
    td2=''.join(f'<tr><th scope="row">{t[k]}</th><td><span class="symbols">{pictures(*parts)}</span></td><td></td></tr>' for k,parts in DECOR.items())
    # For the inverse chart, headings describe the printed symbols and the number learners should write.
    labels={'en':('Decoration','Picture chart','Write the count'),'zh':('装饰品','图形统计图','填写数量'),'fr':('Décoration','Graphique','Écris le nombre'),'es':('Adorno','Pictograma','Escribe el número'),'sw':('Pambo','Chati ya picha','Andika idadi'),'pt':('Enfeite','Pictograma','Escreva o número'),'ar':('الزينة','المخطط بالصور','اكتب العدد')}[lang]
    thead2=''.join(f'<th scope="col">{escape(i)}</th>' for i in labels)
    body=f"""<header><p class="eyebrow">AwesomeA4 · CC0</p><h1>{t['title']}</h1><p>{t['summary']}</p><p class="print">{t['print']}</p></header>
<section><h2>{t['h1']}</h2><p>{t['explain']}</p>
<div class="key"><span>{diamond()}{t['full']}</span><span>{diamond(True)}{t['half']}</span></div>
<table><colgroup><col style="width:29%"><col style="width:30%"><col></colgroup><thead><tr><th scope="col">{t['design']}</th><th scope="col">{t['marks']}</th><th scope="col">{t['pictures']}</th></tr></thead><tbody>{td1}</tbody></table>
<p class="response">{t['question']}</p></section>
<section><h2>{t['h2']}</h2><p>{t['second']}</p>
<table><colgroup><col style="width:35%"><col style="width:34%"><col></colgroup><thead><tr>{thead2}</tr></thead><tbody>{td2}</tbody></table>
<p class="response">{t['inverse']}</p></section>
<section class="answers"><h2>{t['answers']}</h2><p>{t['check_a']}</p><p>{t['check_b']}</p></section>"""
    target=ROOT/'editions'/lang/'source.html'
    target.parent.mkdir(exist_ok=True,parents=True)
    target.write_text(f'<!doctype html><html lang="{lang}" dir="{"rtl" if lang=="ar" else "ltr"}"><meta charset="utf-8"><title>{t["title"]}</title><style>{CSS}</style><main>{body}</main></html>\n',encoding='utf-8')
