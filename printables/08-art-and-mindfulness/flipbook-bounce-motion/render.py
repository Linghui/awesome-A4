import json
from html import escape as esc
from pathlib import Path
root=Path(__file__).resolve().parent
positions=(26,34,50,74,91,69,53,45)
assert positions.index(max(positions))==4
assert 91+7==98
assert abs(positions[3]-positions[2])>abs(positions[1]-positions[0])
assert abs(positions[5]-positions[4])>abs(positions[7]-positions[6])
CSS="""
@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;color:#171717;background:#fff;font:10.5pt/1.32 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
main{width:210mm;height:297mm;padding:12mm 13mm}
h1{font-size:22pt;line-height:1.2;margin:0 0 2mm}p{margin:0 0 2mm}
.tools{color:#444;font-size:9.5pt}
ol{padding-inline-start:5mm;margin:2.5mm 0 3mm}li{margin-bottom:.9mm}
.check{border:.25mm solid #555;padding:2mm 3mm;margin:2mm 0 4mm}
.check b{font-size:10pt}.check p:last-child{margin:0}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-block-start:.25mm dashed #444;border-inline-start:.25mm dashed #444}
.card{position:relative;height:41mm;border-block-end:.25mm dashed #444;border-inline-end:.25mm dashed #444;padding:2mm}
.card b{position:absolute;inset-block-start:2mm;inset-inline-start:3mm;font-size:11pt}
.card svg{display:block;width:61mm;height:34mm;margin:auto}
footer{color:#444;font-size:8pt;margin-top:3mm}
"""
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text(encoding='utf-8'));e=lambda k:esc(t[k]);d='rtl' if l=='ar' else 'ltr'
    cards=[]
    for n,y in enumerate(positions,1):
        label=str(n).translate(str.maketrans("0123456789","٠١٢٣٤٥٦٧٨٩")) if l=="ar" else str(n)
        cards.append(f'<div class="card"><b><bdi>{label}</bdi></b><svg aria-hidden="true" viewBox="0 0 160 108"><path d="M17 98H143" stroke="#222" stroke-width="1.5"/><circle cx="80" cy="{y}" r="7" fill="none" stroke="#181818" stroke-width="2"/></svg></div>')
    steps=''.join('<li>'+esc(s)+'</li>' for s in t['steps'])
    p=root/'editions'/l/'source.html'
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(f'<!doctype html><html lang="{l}" dir="{d}"><meta charset="utf-8"><title>{e("title")}</title><style>{CSS}</style><main><h1>{e("title")}</h1><p>{e("summary")}</p><p class="tools">{e("instructions")}</p><ol>{steps}</ol><section class="check"><p><b>{e("questions")}</b> {e("prompt")}</p><p><b>{e("answers")}</b> {e("answer")}</p></section><section class="cards" aria-label="{e("frames")}">{"".join(cards)}</section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n',encoding='utf-8')
