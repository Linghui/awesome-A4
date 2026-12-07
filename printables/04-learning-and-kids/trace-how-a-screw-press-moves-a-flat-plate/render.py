from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
FEATURES={1:(99,22),2:(89,64),3:(89,118)}
LEADERS={1:'M94 23l-17 9',2:'M84 64l-20 1',3:'M84 118H74'}
assert tuple(FEATURES)==tuple(LEADERS)==(1,2,3)
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.45 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.52}p,h1,ol{margin:0}h1{font-size:23pt;line-height:1.24}.sub{font-size:12.5pt}.spec,footer{font-size:9pt}header{border-bottom:.37mm solid #333;margin-bottom:2.8mm;padding-bottom:2.3mm}.diagram{display:grid;grid-template-columns:1.05fr 1fr;gap:4mm;align-items:center;border:.25mm solid #555;padding:2mm;margin:3mm 0}.diagram svg{display:block;width:100%;height:101mm}.node{display:flex;align-items:start;gap:2mm;border-bottom:.22mm solid #777;padding:2mm 0}.node:last-child{border:0}.node b{border-radius:50%;border:.23mm solid #333;text-align:center;min-width:6mm;height:6mm;line-height:5.5mm}.play{margin:2.7mm 0}.q{padding-inline-start:5.3mm}.q li+li{margin-top:1mm}.fold{border-top:.33mm dashed #444;text-align:center;font-size:9pt;margin-top:5mm;padding:1.4mm 0}.key{margin-top:1.7mm}.caution{font-size:10pt;margin-top:2mm}footer{margin-top:3mm}html[lang=zh] h1{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 n=lambda i:str(i).translate(str.maketrans('123','١٢٣')) if l=='ar' else str(i)
 numbers=''.join(f'<path d="{LEADERS[i]}" fill="none" stroke="#555" stroke-width=".65"/><circle cx="{x}" cy="{y}" r="5.05" fill="white" stroke="#222" stroke-width=".95"/><text x="{x}" y="{y+.3}" dominant-baseline="central" text-anchor="middle">{n(i)}</text>' for i,(x,y) in FEATURES.items())
 threads=''.join(f'M46 {y}l13 -5 ' for y in range(68,98,5))
 svg=f'''<svg viewBox="0 0 117 157" xmlns="http://www.w3.org/2000/svg" role="presentation" direction="ltr"><defs><marker id="tip" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L8 4L0 8Z" fill="#222"/></marker><marker id="vtip" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="3.1" markerHeight="3.1" orient="auto-start-reverse"><path d="M0 0L8 4L0 8Z" fill="#222"/></marker></defs>
 <g fill="none" stroke="#444" stroke-width="1.1" stroke-linejoin="round">
 <path d="M12 45H92V57H12ZM16 57V142H24V57M80 57V142H88V57M10 145H95V151H10Z"/>
 <path d="M45 60v36h15V60M45 60h-5V55h25v5h-5M51 37v8m5-8v8M29 33h51v4H29zM49 96v7m7-7v7M45 103h15v6H45z"/>
 <path d="{threads}" stroke-width=".8"/>
 <path d="M29 109h45v10H29ZM30 138H73"/>
 </g>
 <g fill="none" stroke="#222" stroke-width="1.65" marker-end="url(#tip)"><path d="M32 25C32 16 72 16 75 25"/><path d="M72 139V124" marker-start="url(#vtip)" marker-end="url(#vtip)"/></g>
 <g fill="#171717" font-family="Noto Sans Arabic,Noto Sans,sans-serif" font-size="5.3">{numbers}</g></svg>'''
 fields=''.join(f'<div class="node"><b>{n(i)}</b><p>{t[k]}</p></div>' for i,k in enumerate(('one','two','three'),1))
 qa=''.join(f'<li>{t[f"q{i}"]}</li>' for i in range(1,4))
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="spec">{t['instructions']}</p></header>
<p>{t['read']}</p><div class="diagram">{svg}<div>{fields}</div></div><p class="play">{t['play']}</p><ol class="q">{qa}</ol>
<p class="fold">{t['fold']}</p><p class="key">{t['key']}</p><p class="caution">{t['caution']}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
