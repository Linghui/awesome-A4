import json
from html import escape as h
from pathlib import Path
from geometry import make,labelled_cube,labelled_tetra
r=Path(__file__).resolve().parent
for f in sorted((r/'translations').glob('*.json')):
    l=f.stem
    t={k:h(v) for k,v in json.loads(f.read_text(encoding='utf-8')).items()}
    page=f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title>
<style>@page{{size:A4;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;color:#111}}main{{width:210mm;height:297mm;position:relative;font:10.5pt/1.35 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}header,section,footer{{position:absolute;inset-inline:12mm}}header{{top:10mm}}h1{{font-size:17pt;margin:0 0 1mm}}p{{margin:.5mm 0}}.geometry svg{{width:210mm;height:297mm;position:absolute;inset:0;pointer-events:none;direction:ltr}}.cube{{top:134mm}}.tetra{{top:235mm}}h2{{font-size:10.5pt;margin:0}}.verify{{top:253mm;border:1px solid #777;padding:2mm}}footer{{bottom:9mm;font-size:8pt}}</style>
<main><header><h1>{t['title']}</h1><p>{t['print']}</p><p>{t['fold']}</p></header>
<div class="geometry">{make(labelled_cube(),'C',(12,5,7))}{make(labelled_tetra(),'T',(6,3,3))}</div>
<section class="cube"><h2>{t['cube']} · <bdi>V=8 · E=12 · F=6</bdi></h2></section>
<section class="tetra"><h2>{t['tetra']} · <bdi>V=4 · E=6 · F=4</bdi></h2></section>
<section class="verify"><p>{t['count']}</p><bdi>V − E + F = 2</bdi></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
    out=r/'editions'/l/'source.html';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(page,encoding='utf-8')
