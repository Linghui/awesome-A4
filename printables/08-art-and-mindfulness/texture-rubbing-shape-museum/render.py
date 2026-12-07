#!/usr/bin/env python3
"""Render one compact, offline original layout in each complete locale."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
LANG = ("en", "zh", "fr", "es", "sw", "pt", "ar")
PATTERNS = (
    "M4 3V17M8 3V17M18 3V17M28 3V17M33 3V17",
    "M3 16L14 5M12 16L23 5M21 16L32 5",
    "M2 15L6 6L10 15H13L17 6L21 15H24L28 6L32 15",
)
CSS = """@page{size:A4;margin:0}
*{box-sizing:border-box}html,body{margin:0;background:white;color:#111}
body{font:10.4pt/1.47 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
main{position:relative;width:210mm;height:296mm;padding:12mm 13mm}
header{border-bottom:.3mm solid;padding-bottom:2.3mm;margin-bottom:3mm}
h1{font-size:23pt;line-height:1.21;margin:0 0 2mm}p{margin:0}
.kit{font-size:9pt;margin-top:1.2mm}
ol{padding-inline-start:6mm;margin:0 0 4mm}li{padding-inline-start:1mm;margin:0 0 1.6mm}
.rubbings{display:grid;gap:3mm}
figure{display:grid;grid-template-columns:3.7fr 1fr;height:46mm;margin:0;border:.23mm solid #555;border-radius:2mm;break-inside:avoid}
.rub{padding:2mm 3mm;font-size:9pt}
.caption{border-inline-start:.2mm dashed #777;padding:2mm 2.5mm;font-size:8.6pt}
.write{height:9mm;border-bottom:.18mm solid #777}
h2{font-size:13pt;line-height:1.28;margin:4.5mm 0 1.7mm}
.compare{display:grid;gap:1.4mm}
article{display:grid;grid-template-columns:18mm 1fr;gap:3mm;align-items:center;min-height:11mm}
article svg{display:block;width:14mm;height:8mm;margin:auto}
article strong{font-size:9pt;margin-inline-end:1.1mm}
article .write{height:6mm}
footer{position:absolute;bottom:11mm;inset-inline:13mm;border-top:.2mm solid #aaa;padding-top:1.8mm;font-size:8pt}"""

def render(lang, t):
    e = escape
    rtl = lang == "ar"
    steps = "".join(f"<li>{e(x)}</li>" for x in t["steps"])
    digits = ("١", "٢", "٣") if rtl else ("1", "2", "3")
    figures = "".join(
        f'<figure><div class="rub"><bdi>{i} · </bdi>{e(t["frame"])}</div>'
        f'<figcaption class="caption">{e(t["object"])}<div class="write"></div><div class="write"></div></figcaption></figure>'
        for i in digits
    )
    compare = "".join(
        f'<article><svg viewBox="0 0 36 20" aria-hidden="true"><path d="{path}" fill="none" stroke="#333" stroke-width="1.05" stroke-linejoin="round"/></svg><div><strong>{e(name)}</strong> {e(q)}<div class="write"></div></div></article>'
        for name, q, path in zip(t["labels"], t["questions"], PATTERNS)
    )
    return f"""<!doctype html>
<html lang="{'pt-BR' if lang == 'pt' else lang}" dir="{'rtl' if rtl else 'ltr'}">
<meta charset="utf-8"><title>{e(t['title'])}</title><style>{CSS}</style>
<main><header><h1>{e(t['title'])}</h1><p>{e(t['summary'])}</p>
<p class="kit">{e(t['tools'])} {e(t['print'])}</p></header>
<ol>{steps}</ol><div class="rubbings">{figures}</div>
<h2>{e(t['compare'])}</h2><div class="compare">{compare}</div>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main>
</html>
"""

def main():
    texts = {l: json.loads((HERE / "translations" / f"{l}.json").read_text(encoding="utf-8")) for l in LANG}
    assert all(set(t) == set(texts["en"]) and len(t["steps"]) == 2 and len(t["questions"]) == len(t["labels"]) == 3 for t in texts.values())
    i18n = {l: dict(title=t["title"], summary=t["summary"], instructions=" ".join([t["tools"], t["print"], *t["steps"]])) for l,t in texts.items()}
    m = dict(id=HERE.name, category="08-art-and-mindfulness", license="CC0-1.0",
             pages=1, orientation="portrait", print_mode="single-sided", tools_needed=["pencil"],
             ink_friendly=True, tags=["drawing", "texture", "observation", "art"], languages=list(LANG),
             created_at="2026-12-07", i18n=i18n)
    for l in ("en", "zh"):
        for k, v in i18n[l].items():
            m[f"{k}_{l}"] = v
    (HERE / "meta.json").write_text(json.dumps(m, ensure_ascii=False, separators=(",",":"))+"\n", encoding="utf-8")
    for l, t in texts.items():
        o = HERE / "editions" / l / "source.html"
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(render(l,t), encoding="utf-8")

if __name__ == "__main__":
    main()
