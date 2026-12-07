from pathlib import Path
from html import escape as h
import json
R=Path(__file__).resolve().parent
GUIDES="""<svg class="guides" viewBox="0 0 210 297" aria-hidden="true">
<path d="M52.5 9V223M157.5 9V223 M12 99H198M12 217H198 M53 12H157 M64.5 12L52.5 99M145.5 12L157.5 99"/>
<path class="solid" d="M32 37h13m0 0-3-3m3 3-3 3 M178 37h-13m0 0 3-3m-3 3 3 3 M115 212v-7m0 0-3 3m3-3 3 3 M115 103v7m0 0-3-3m3 3 3-3"/>
</svg>"""
figs=[
 '<rect x="8" y="2" width="26" height="36"/><path class="d" d="M14.5 2v36m13-36v36"/><path d="M3 20h10m0 0-2-2m2 2-2 2M39 20H29m0 0 2-2m-2 2 2 2"/>',
 '<path d="M14.5 2h13v36h-13z"/><path class="d" d="M14.5 3.5h13m-11.5 0-1.5 10.5M26 3.5l1.5 10.5"/><path d="M11 6l6 2m0 0-1.5-2.6m1.5 2.6-2.7 1M31 6l-6 2m0 0 1.5-2.6m-1.5 2.6 2.7 1"/>',
 '<path d="M14.5 14L16 3.5h10L27.5 14v24h-13z"/><path class="d" d="M14.5 28h13"/><path d="M21 36c10-1 12-13 9-15m0 0-.3 3m.3-3 2.5 1"/>',
 '<path d="M14.5 14h13v14h-13zM14.5 18.5h13"/><path class="d" d="M14.5 14 16 24.5h10l1.5-10.5"/><path d="M21 15.5v6m0 0-2-2m2 2 2-2"/>',
]
ICONS=''.join(f'<figure><svg viewBox="0 0 42 40" aria-hidden="true">{s}</svg><figcaption>{n}</figcaption></figure>' for n,s in enumerate(figs,1))
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#151515;background:#fff;font:10.5pt/1.29 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}main{position:relative;width:210mm;height:297mm;overflow:hidden}.guides{position:absolute;inset:0;width:210mm;height:297mm;fill:none;stroke:#555;stroke-width:.26;stroke-dasharray:2 1.3}.guides .solid{stroke-dasharray:none;stroke-width:.44}.instructions{position:absolute;inset-inline:65mm;width:80mm}.top{top:19mm}.body{top:113mm}.head{margin:0 0 1.5mm;font-size:19pt;line-height:1.12}.tag{font-size:9.1pt;margin:0 0 2.25mm}.setup{margin:0 0 3.3mm;font-size:9.4pt}.step{margin:0 0 3mm}.step bdi{display:inline-flex;justify-content:center;align-items:center;width:4.7mm;height:4.7mm;border:.25mm solid;line-height:1;border-radius:50%;margin-inline-end:1.1mm;font-size:9pt}.tip{font-size:9.5pt;margin:3mm 0 0}.figs{position:absolute;top:226mm;inset-inline:11mm;display:flex;gap:4mm}.figs figure{margin:0;flex:1;text-align:center}.figs svg{width:100%;height:38mm;stroke:#1a1a1a;stroke-width:.55;fill:none;stroke-linecap:round;stroke-linejoin:round}.figs .d{stroke-dasharray:1.8 1.25}.figs figcaption{font-size:9pt}footer{position:absolute;bottom:10mm;inset-inline:11mm;font-size:8pt;color:#444}:lang(ar){line-height:1.37}"""
def content(lang,t):
 def step(i):return f'<p class="step"><bdi>{i}</bdi>{h(t[f"s{i}"])}</p>'
 return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><title>{h(t['title'])}</title><style>{CSS}</style><main>{GUIDES}
 <div class="instructions top"><h1 class="head">{h(t['title'])}</h1><p class="tag">{h(t['summary'])}</p><p class="setup">{h(t['instructions'])}</p>{step(1)}{step(2)}</div>
 <div class="instructions body">{step(3)}{step(4)}<p class="tip">{h(t['tip'])}</p></div>
 <div class="figs">{ICONS}</div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""
for f in sorted((R/'translations').glob('*.json')):
 d=R/'editions'/f.stem;d.mkdir(parents=True,exist_ok=True)
 (d/'source.html').write_text(content(f.stem,json.loads(f.read_text())),encoding='utf-8')
