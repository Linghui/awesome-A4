#!/usr/bin/env python3
from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
C={p.stem:json.loads(p.read_text()) for p in sorted((R/'translations').glob('*.json'))}
for lang,strings in C.items():
    e=R/'editions'/lang
    e.mkdir(parents=True,exist_ok=True)
    title,summary,kit,safe,s1,s2,s3,date,obj,time,length,tip,sketch,base,arrow,sample,values,question,answer,prompt,note=map(escape,strings)
    form=''.join('<tr><th scope="row">'+label+'</th><td></td><td></td></tr>' for label in 'ABC')
    doc=f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><head><meta charset="utf-8"><title>{title}</title>
<style>
@page{{size:A4;margin:0}} *{{box-sizing:border-box}}
body{{margin:0;color:#141414;background:white;font:10.5pt/1.24 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}
:lang(zh){{font-family:"Noto Sans CJK SC","Noto Sans",sans-serif}}
:lang(ar){{font-family:"Noto Naskh Arabic","Noto Sans Arabic","DejaVu Sans",sans-serif}}
main{{padding:11mm 12mm 0;width:210mm}} h1{{font-size:23pt;line-height:1.08;margin:0 0 1.5mm}}
p{{margin:1.2mm 0}} .kit{{font-size:9.8pt}} .safe{{font-weight:bold;border-block-end:.25mm solid #222;padding-bottom:1.5mm}}
ol{{margin:2mm 0;padding-inline-start:5mm}} li{{margin-bottom:.8mm}}
.fields{{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:2mm 0}}
.field{{padding-bottom:1.4mm;border-block-end:.2mm solid #777}}
.data{{display:grid;grid-template-columns:67mm 1fr;gap:4mm;align-items:start;margin:2mm 0}}
table{{width:100%;border-collapse:collapse;text-align:center;font-size:9.8pt}}
th,td{{padding:.8mm;border:.18mm solid #777}}tbody tr{{height:11mm}}
figure{{margin:0}}figcaption{{font-weight:bold;margin-bottom:1mm}}
.pad{{height:108mm;position:relative;border:.24mm solid #555}}
.mark{{position:absolute;top:50%;left:45%;width:2.5mm;height:2.5mm;border:.35mm solid #111;border-radius:50%;transform:translate(-50%,-50%)}}
.base{{position:absolute;top:54%;left:45%;transform:translateX(-50%);font-size:8.5pt}}
.legend{{font-size:8.5pt;margin-top:1mm}}.example{{border-block-start:.3mm solid #333;padding-top:1mm}}
.response{{height:8mm;margin:0 0 2mm;border-block-end:.2mm solid #777}}.answer{{font-size:9pt}} footer{{font-size:8pt;margin-top:2mm;border-block-start:.18mm solid #555;padding-block-start:1mm}}
</style></head><body><main>
<h1>{title}</h1><p>{summary}</p><p class="kit">{kit}</p><p class="safe">{safe}</p>
<ol><li>{s1}</li><li>{s2}</li><li>{s3}</li></ol>
<div class="fields"><div class="field">{date}</div><div class="field">{obj}</div></div>
<div class="data"><table aria-label="{time}, {length}"><thead><tr><th>{tip}</th><th>{time}</th><th>{length}</th></tr></thead><tbody>{form}</tbody></table>
<figure><figcaption>{sketch}</figcaption><div class="pad"><span class="mark"></span><span class="base">{base}</span></div><div class="legend">{arrow}: __________________________________</div></figure></div>
<p>{prompt}</p><div class="response" aria-hidden="true"></div><p class="example"><strong>{sample}</strong> · {values}</p><p>{question}</p><p class="answer">{answer}</p><footer>{note}<br>AwesomeA4 · CC0 1.0</footer>
</main></body></html>'''
    (e/'source.html').write_text(doc)
