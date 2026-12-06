#!/usr/bin/env python3
import html, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from cloud_weekly_generator import maze_to_svg, sudoku_to_html

data = json.loads((HERE / "puzzle_data.json").read_text(encoding="utf-8"))
editions_dir = HERE / "editions"

for tf in sorted((HERE / "translations").glob("*.json")):
    lang = tf.stem
    t = json.loads(tf.read_text(encoding="utf-8"))
    out_dir = editions_dir / lang
    out_dir.mkdir(parents=True, exist_ok=True)

    p1_s1 = sudoku_to_html(data["s1_puz"])
    p1_s2 = sudoku_to_html(data["s2_puz"])
    p1_maze = maze_to_svg(data["maze_grid"], data["maze_path"], show_solution=False)

    p2_s1 = sudoku_to_html(data["s1_sol"], small=True)
    p2_s2 = sudoku_to_html(data["s2_sol"], small=True)
    p2_maze = maze_to_svg(data["maze_grid"], data["maze_path"], show_solution=True)

    doc = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<title>{html.escape(t['title'])} - {data['issue_code']}</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: "Noto Sans CJK SC","PingFang SC","Noto Sans",Arial,sans-serif; color: #111; background: #fff; }}
  .page {{ width: 210mm; height: 297mm; padding: 12mm 13mm 11mm 13mm; display: flex; flex-direction: column; justify-content: space-between; page-break-after: always; overflow: hidden; }}
  .page:last-child {{ page-break-after: auto; }}
  header {{ border-bottom: 1.5pt solid #111; padding-bottom: 3mm; display: flex; justify-content: space-between; align-items: flex-end; }}
  h1 {{ font-size: 16pt; font-weight: 800; }}
  .sub {{ font-size: 8.5pt; color: #444; margin-top: 1mm; }}
  .tag {{ border: 1pt solid #111; padding: 1mm 2.5mm; font-size: 8pt; font-weight: 700; }}
  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10mm; margin-top: 4mm; }}
  h2 {{ font-size: 10.5pt; font-weight: 700; margin-bottom: 2.5mm; }}
  table.sudoku {{ border-collapse: collapse; width: 100%; table-layout: fixed; border: 1.8pt solid #111; }}
  table.sudoku td {{ border: 0.5pt solid #777; text-align: center; vertical-align: middle; height: 9.2mm; font-size: 11.5pt; font-weight: 700; }}
  table.sudoku.small td {{ height: 8.2mm; font-size: 10pt; }}
  table.sudoku td.br {{ border-right: 1.6pt solid #111; }}
  table.sudoku td.bb {{ border-bottom: 1.6pt solid #111; }}
  .rules {{ font-size: 8pt; color: #333; background: #f5f5f5; border-left: 2pt solid #111; padding: 2mm 3mm; margin-top: 3mm; }}
  .maze-box {{ margin-top: 4mm; border: 1pt solid #bbb; padding: 3.5mm 5mm; }}
  footer {{ border-top: 0.7pt solid #bbb; padding-top: 2mm; font-size: 7.5pt; color: #555; display: flex; justify-content: space-between; }}
</style>
</head>
<body>
  <section class="page">
    <div>
      <header>
        <div><h1>{html.escape(t['title'])}</h1><div class="sub">{html.escape(t['subtitle'])}</div></div>
        <div class="tag">{html.escape(t['edition_tag'])} · {data['issue_code']}</div>
      </header>
      <div class="grid-2">
        <div><h2>{html.escape(t['easy'])}</h2>{p1_s1}</div>
        <div><h2>{html.escape(t['medium'])}</h2>{p1_s2}</div>
      </div>
      <div class="rules">{html.escape(t['rules'])}</div>
      <div class="maze-box">
        <h2>{html.escape(t['maze'])}</h2>
        {p1_maze}
      </div>
    </div>
    <footer><span>awesome-A4 · {t.get("footer", "Free CC0 Printable")} ({lang.upper()})</span><span>github.com/Linghui/awesome-A4 · {t.get("page", "Page")} 1/2</span></footer>
  </section>
  <section class="page">
    <div>
      <header>
        <div><h1>{html.escape(t['title'])} — {html.escape(t['answers'])}</h1><div class="sub">{data['issue_code']} · Seed #{data['seed']}</div></div>
        <div class="tag">{lang.upper()} · {t.get("key", "KEY")}</div>
      </header>
      <div class="grid-2">
        <div><h2>{html.escape(t['easy'])}</h2>{p2_s1}</div>
        <div><h2>{html.escape(t['medium'])}</h2>{p2_s2}</div>
      </div>
      <div class="maze-box">
        <h2>{html.escape(t['maze'])} ({html.escape(t['answers'])})</h2>
        {p2_maze}
      </div>
    </div>
    <footer><span>awesome-A4 · {t.get("footer", "Free CC0 Printable")} ({lang.upper()})</span><span>github.com/Linghui/awesome-A4 · {t.get("page", "Page")} 2/2</span></footer>
  </section>
</body>
</html>
"""
    if lang == "ar":
        doc = doc.replace("<html lang=\"ar\">", "<html lang=\"ar\" dir=\"rtl\">", 1)
        doc = doc.replace("</head>", "<style>"+'body{direction:ltr;}body{font-family:"Noto Sans Arabic","Noto Naskh Arabic","DejaVu Sans",sans-serif;}[dir=rtl]{letter-spacing:normal}h1,h2,.sub,.rules,.tag{text-align:right;direction:rtl}.tag{letter-spacing:0}'+"</style></head>", 1)
        doc = doc.replace('Free CC0 Printable', 'مادة للطباعة مجاناً وفق CC0')
        doc = doc.replace('Page 1/2', 'الصفحة 1 من 2')
        doc = doc.replace('Page 2/2', 'الصفحة 2 من 2')
        doc = doc.replace('Seed #', 'رمز التوليد ')
        doc = doc.replace('AR · KEY', 'الإجابات')
    (out_dir / "source.html").write_text(doc, encoding="utf-8")
