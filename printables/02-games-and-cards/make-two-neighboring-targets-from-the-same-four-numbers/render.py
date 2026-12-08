from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
puzzles=[
 ((1,3,4,6),((14,'1 + 3 + 4 + 6'),(15,'1 - 4 + 3 * 6'))),
 ((2,4,5,9),((20,'2 + 4 + 5 + 9'),(21,'(2 + 4) * 5 - 9'))),
 ((1,3,7,8),((29,'(1 * 3) * 7 + 8'),(30,'1 + 3 * 7 + 8')))]
for pool,pair in puzzles:
 assert pair[1][0]-pair[0][0]==1
 for target,eq in pair:
  assert re.fullmatch(r'[0-9 +*()\-]+',eq)
  assert sorted(map(int,re.findall(r'\d+',eq)))==sorted(pool) and eval(eq,{"__builtins__":{}},{})==target
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:3mm}header p,p+p{margin-top:2mm}.small,footer{font-size:9.4pt}.cards{margin:5mm 0;display:grid;gap:3.2mm}.row{display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:4mm;border:.35mm solid #444;border-radius:2mm;padding:3mm 4mm;break-inside:avoid}.pool{display:flex;gap:2.1mm;justify-content:center}.pool span{padding:1.8mm 0;min-width:11mm;border:.35mm solid #444;border-radius:1.5mm;text-align:center;font-size:14pt}.result{padding-inline-start:4mm;border-inline-start:.35mm dashed #777;display:flex;align-items:center;justify-content:center;gap:2mm;font-size:14pt}.result span{border-bottom:.35mm solid #777;padding:1mm 3mm}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2mm}.sols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.8mm 2.7mm;text-align:center;margin:2mm 0 4mm;font-size:10.6pt}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.51}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=[escape(t) for t in json.loads(f.read_text())];assert len(v)==7
 heads={'en':['Use each once','Targets'],'zh':['每个数用一次','目标'],'es':['Usa cada uno una vez','Objetivos'],'fr':['Une fois chacun','Cibles'],'sw':['Tumia kila moja mara moja','Malengo'],'pt':['Use cada número uma vez','Alvos'],'ar':['استخدما كلّ عدد مرّة','الهدفان']}
 cards='<div class="row" style="min-height:0;border:none;padding-block:0;text-align:center;font-weight:600"><span>'+heads[l][0]+'</span><span>'+heads[l][1]+'</span></div>';sol=''
 for pool,pair in puzzles:
  cards+='<div class="row"><div class="pool" dir="ltr">'+''.join(f'<span>{k}</span>' for k in pool)+'</div><div class="result" dir="ltr">'+''.join(f'<span>{k}</span>' for k,_ in pair)+'</div></div>'
  for k,q in pair:sol+=f'<bdi dir="ltr">{q.replace("-","−").replace("*","×")} = {k}</bdi>'
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{v[0]}</title><style>{css}</style><main><header><h1>{v[0]}</h1><p>{v[1]}</p><p class="small">{v[2].replace('A4','<bdi>A4</bdi>')}</p></header><p>{v[3]}</p><div class="cards" dir="ltr">{cards}</div><p>{v[4]}</p><p class="key">{v[5]}</p><div class="sols" dir="ltr">{sol}</div><p>{v[6]}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
