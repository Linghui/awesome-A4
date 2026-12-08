from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#181818;font:11.7pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.23}header p{margin-top:1.3mm}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:4mm}.small,footer{font-size:9pt}.discs{display:flex;justify-content:center;gap:10mm;margin:4mm 0}.discs span{display:block;width:16mm;height:16mm;border:.3mm dashed #555;border-radius:50%}.choices{border-collapse:collapse;width:100%;margin:3mm 0 4mm}.choices th,.choices td{text-align:center;padding:3.5mm 2mm;border:.28mm solid #555}.choices th{width:8mm}.choices td{width:31%;font-weight:normal}.key{border-top:.3mm dashed #555;padding-top:3mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.54}'''
for f in sorted((D/'translations').glob('*.json')):
    l=f.stem;v=json.loads(f.read_text());assert len(v)==10
    def e(i):
        s=escape(v[i]);return re.sub(r'A4|[AB]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    choices='<table class="choices"><tbody>'+''.join(f'<tr><th scope="row"><bdi>{k}</bdi></th>'+''.join(f'<td>{e(j)}</td>' for j in (5,6,7))+'</tr>' for k in ('A','B'))+'</tbody></table>'
    o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p><div class="discs" aria-hidden="true"><span></span><span></span><span></span><span></span></div><p>{e(4)}</p><p>{e(9)}</p>{choices}<p class="key">{e(8)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
