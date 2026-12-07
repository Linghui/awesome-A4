from pathlib import Path
from html import escape
from collections import Counter
import re,json
D=Path(__file__).resolve().parent
sample=(('A','B','C'),('A','C'))
exercise=(('A','B'),('B','D'))
def result(rows):
 c=Counter(x for row in rows for x in row)
 return sum(c.values()),len(c),tuple(sorted(k for k,n in c.items() if n>1))
assert result(sample)==(5,3,('A','C'))
assert result(exercise)==(4,3,('B',))
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#181818;font:11.45pt/1.42 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.3}h2{font-size:13.2pt;margin-bottom:.8mm}header{border-block-end:.4mm solid #333;padding-bottom:2.35mm;margin-bottom:3.15mm}.print{font-size:9pt;margin-top:.7mm}section{margin-bottom:3.6mm}table{width:100%;border-collapse:collapse;margin:1.8mm 0 2.1mm}th,td{border:.28mm solid #666;padding:1.7mm 2.6mm;text-align:start}th{font-size:10.6pt;width:32mm}.tags{display:flex;align-items:center;gap:3.2mm}.tag{border:.26mm solid #333;width:11mm;height:9mm;display:grid;place-items:center;font-size:13.2pt;font-weight:bold}.prompt+p{margin-top:1.4mm}.key{border-block-start:.42mm dashed #555;padding-top:1.8mm;font-size:10.4pt}.key h2{font-size:11.2pt}.key p+p{margin-top:1.1mm}footer{font-size:8.5pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  v=escape(d[k])
  return re.sub(r'(?<![A-Za-z])[ABCD](?![A-Za-z])',lambda x:f'<bdi dir="ltr">{x[0]}</bdi>',v) if l=='ar' else v
 def table(rows):
  result=''
  for key,row in zip(('first','second'),rows):
   chips=''.join(f'<bdi class="tag" dir="ltr">{k}</bdi>' for k in row)
   result+=f'<tr><th scope="row">{e(key)}</th><td><div class="tags">{chips}</div></td></tr>'
  return f'<table><thead><tr><th scope="col" colspan="2">{e("session")}</th></tr></thead><tbody>{result}</tbody></table>'
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('readhead')}</h2><p>{e('read')}</p></section><section><h2>{e('examplehead')}</h2>{table(sample)}<p>{e('example')}</p></section><section><h2>{e('tryhead')}</h2>{table(exercise)}<p class="prompt">{e('try')}</p><p>{e('swap')}</p></section><section class="key"><h2>{e('answerhead')}</h2><p>{e('a1')}</p><p>{e('a2')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
