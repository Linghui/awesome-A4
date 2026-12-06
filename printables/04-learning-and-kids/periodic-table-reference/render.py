#!/usr/bin/env python3
"""Render 4-language (EN, FR, ES, ZH) Complete 118-Element Monochrome Ink-Saving Periodic Table."""
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

# (Z, symbol, row, col, cat, mass, en, zh, fr, es)
# cat: am=Alkali, ae=Alkaline Earth, tm=Transition, pm=Post-transition, md=Metalloid, nm=Nonmetal, hg=Halogen, ng=Noble Gas, la=Lanthanide, ac=Actinide
ELEMENTS = [
    (1,"H",1,1,"nm","1.008","Hydrogen","氢","Hydrogène","Hidrógeno"),
    (2,"He",1,18,"ng","4.003","Helium","氦","Hélium","Helio"),
    (3,"Li",2,1,"am","6.94","Lithium","锂","Lithium","Litio"),
    (4,"Be",2,2,"ae","9.012","Beryllium","铍","Béryllium","Berilio"),
    (5,"B",2,13,"md","10.81","Boron","硼","Bore","Boro"),
    (6,"C",2,14,"nm","12.01","Carbon","碳","Carbone","Carbono"),
    (7,"N",2,15,"nm","14.01","Nitrogen","氮","Azote","Nitrógeno"),
    (8,"O",2,16,"nm","16.00","Oxygen","氧","Oxygène","Oxígeno"),
    (9,"F",2,17,"hg","19.00","Fluorine","氟","Fluor","Flúor"),
    (10,"Ne",2,18,"ng","20.18","Neon","氖","Néon","Neón"),
    (11,"Na",3,1,"am","22.99","Sodium","钠","Sodium","Sodio"),
    (12,"Mg",3,2,"ae","24.31","Magnesium","镁","Magnésium","Magnesio"),
    (13,"Al",3,13,"pm","26.98","Aluminum","铝","Aluminium","Aluminio"),
    (14,"Si",3,14,"md","28.09","Silicon","硅","Silicium","Silicio"),
    (15,"P",3,15,"nm","30.97","Phosphorus","磷","Phosphore","Fósforo"),
    (16,"S",3,16,"nm","32.06","Sulfur","硫","Soufre","Azufre"),
    (17,"Cl",3,17,"hg","35.45","Chlorine","氯","Chlore","Cloro"),
    (18,"Ar",3,18,"ng","39.95","Argon","氩","Argon","Argón"),
    (19,"K",4,1,"am","39.10","Potassium","钾","Potassium","Potasio"),
    (20,"Ca",4,2,"ae","40.08","Calcium","钙","Calcium","Calcio"),
    (21,"Sc",4,3,"tm","44.96","Scandium","钪","Scandium","Escandio"),
    (22,"Ti",4,4,"tm","47.87","Titanium","钛","Titane","Titanio"),
    (23,"V",4,5,"tm","50.94","Vanadium","钒","Vanadium","Vanadio"),
    (24,"Cr",4,6,"tm","52.00","Chromium","铬","Chrome","Cromo"),
    (25,"Mn",4,7,"tm","54.94","Manganese","锰","Manganèse","Manganeso"),
    (26,"Fe",4,8,"tm","55.85","Iron","铁","Fer","Hierro"),
    (27,"Co",4,9,"tm","58.93","Cobalt","钴","Cobalt","Cobalto"),
    (28,"Ni",4,10,"tm","58.69","Nickel","镍","Nickel","Níquel"),
    (29,"Cu",4,11,"tm","63.55","Copper","铜","Cuivre","Cobre"),
    (30,"Zn",4,12,"tm","65.38","Zinc","锌","Zinc","Zinc"),
    (31,"Ga",4,13,"pm","69.72","Gallium","镓","Gallium","Galio"),
    (32,"Ge",4,14,"md","72.63","Germanium","锗","Germanium","Germanio"),
    (33,"As",4,15,"md","74.92","Arsenic","砷","Arsenic","Arsénico"),
    (34,"Se",4,16,"nm","78.97","Selenium","硒","Sélénium","Selenio"),
    (35,"Br",4,17,"hg","79.90","Bromine","溴","Brome","Bromo"),
    (36,"Kr",4,18,"ng","83.80","Krypton","氪","Krypton","Kriptón"),
    (37,"Rb",5,1,"am","85.47","Rubidium","铷","Rubidium","Rubidio"),
    (38,"Sr",5,2,"ae","87.62","Strontium","锶","Strontium","Estroncio"),
    (39,"Y",5,3,"tm","88.91","Yttrium","钇","Yttrium","Itrio"),
    (40,"Zr",5,4,"tm","91.22","Zirconium","锆","Zirconium","Circonio"),
    (41,"Nb",5,5,"tm","92.91","Niobium","铌","Niobium","Niobio"),
    (42,"Mo",5,6,"tm","95.95","Molybdenum","钼","Molybdène","Molibdeno"),
    (43,"Tc",5,7,"tm","(98)","Technetium","锝","Technétium","Tecnecio"),
    (44,"Ru",5,8,"tm","101.1","Ruthenium","钌","Ruthénium","Rutenio"),
    (45,"Rh",5,9,"tm","102.9","Rhodium","铑","Rhodium","Rodio"),
    (46,"Pd",5,10,"tm","106.4","Palladium","钯","Palladium","Paladio"),
    (47,"Ag",5,11,"tm","107.9","Silver","银","Argent","Plata"),
    (48,"Cd",5,12,"tm","112.4","Cadmium","镉","Cadmium","Cadmio"),
    (49,"In",5,13,"pm","114.8","Indium","铟","Indium","Indio"),
    (50,"Sn",5,14,"pm","118.7","Tin","锡","Étain","Estaño"),
    (51,"Sb",5,15,"md","121.8","Antimony","锑","Antimoine","Antimonio"),
    (52,"Te",5,16,"md","127.6","Tellurium","碲","Tellure","Telurio"),
    (53,"I",5,17,"hg","126.9","Iodine","碘","Iode","Yodo"),
    (54,"Xe",5,18,"ng","131.3","Xenon","氙","Xénon","Xenón"),
    (55,"Cs",6,1,"am","132.9","Cesium","铯","Césium","Cesio"),
    (56,"Ba",6,2,"ae","137.3","Barium","钡","Baryum","Bario"),
    # 57-71 Lanthanides placed in row 9, cols 4-18
    (72,"Hf",6,4,"tm","178.5","Hafnium","铪","Hafnium","Hafnio"),
    (73,"Ta",6,5,"tm","180.9","Tantalum","钽","Tantale","Tantalio"),
    (74,"W",6,6,"tm","183.8","Tungsten","钨","Tungstène","Wolframio"),
    (75,"Re",6,7,"tm","186.2","Rhenium","铼","Rhénium","Renio"),
    (76,"Os",6,8,"tm","190.2","Osmium","锇","Osmium","Osmio"),
    (77,"Ir",6,9,"tm","192.2","Iridium","铱","Iridium","Iridio"),
    (78,"Pt",6,10,"tm","195.1","Platinum","铂","Platine","Platino"),
    (79,"Au",6,11,"tm","197.0","Gold","金","Or","Oro"),
    (80,"Hg",6,12,"tm","200.6","Mercury","汞","Mercure","Mercurio"),
    (81,"Tl",6,13,"pm","204.4","Thallium","铊","Thallium","Talio"),
    (82,"Pb",6,14,"pm","207.2","Lead","铅","Plomb","Plomo"),
    (83,"Bi",6,15,"pm","209.0","Bismuth","铋","Bismuth","Bismuto"),
    (84,"Po",6,16,"md","(209)","Polonium","钋","Polonium","Polonio"),
    (85,"At",6,17,"hg","(210)","Astatine","砹","Astate","Astato"),
    (86,"Rn",6,18,"ng","(222)","Radon","氡","Radon","Radón"),
    (87,"Fr",7,1,"am","(223)","Francium","钫","Francium","Francio"),
    (88,"Ra",7,2,"ae","(226)","Radium","镭","Radium","Radio"),
    # 89-103 Actinides placed in row 10, cols 4-18
    (104,"Rf",7,4,"tm","(267)","Rutherfordium","𬬻","Rutherfordium","Rutherfordio"),
    (105,"Db",7,5,"tm","(268)","Dubnium","𬭊","Dubnium","Dubnio"),
    (106,"Sg",7,6,"tm","(269)","Seaborgium","𬭳","Seaborgium","Seaborgio"),
    (107,"Bh",7,7,"tm","(270)","Bohrium","𬭛","Bohrium","Bohrio"),
    (108,"Hs",7,8,"tm","(277)","Hassium","𬭶","Hassium","Hasio"),
    (109,"Mt",7,9,"tm","(278)","Meitnerium","鿏","Meitnérium","Meitnerio"),
    (110,"Ds",7,10,"tm","(281)","Darmstadtium","𫟼","Darmstadtium","Darmstatio"),
    (111,"Rg",7,11,"tm","(282)","Roentgenium","𬬭","Roentgenium","Roentgenio"),
    (112,"Cn",7,12,"tm","(285)","Copernicium","鿔","Copernicium","Copernicio"),
    (113,"Nh",7,13,"pm","(286)","Nihonium","鿭","Nihonium","Nihonio"),
    (114,"Fl",7,14,"pm","(289)","Flerovium","𫓧","Flérovium","Flerovio"),
    (115,"Mc",7,15,"pm","(290)","Moscovium","镆","Moscovium","Moscovio"),
    (116,"Lv",7,16,"pm","(293)","Livermorium","𫟷","Livermorium","Livermorio"),
    (117,"Ts",7,17,"hg","(294)","Tennessine","鿬","Tennesse","Teneso"),
    (118,"Og",7,18,"ng","(294)","Oganesson","鿫","Oganesson","Oganesón"),
    # Lanthanides (57-71)
    (57,"La",9,4,"la","138.9","Lanthanum","镧","Lanthane","Lantano"),
    (58,"Ce",9,5,"la","140.1","Cerium","铈","Cérium","Cerio"),
    (59,"Pr",9,6,"la","140.9","Praseodymium","镨","Praséodyme","Praseodimio"),
    (60,"Nd",9,7,"la","144.2","Neodymium","钕","Néodyme","Neodimio"),
    (61,"Pm",9,8,"la","(145)","Promethium","钷","Prométhium","Prometio"),
    (62,"Sm",9,9,"la","150.4","Samarium","钐","Samarium","Samario"),
    (63,"Eu",9,10,"la","152.0","Europium","铕","Europium","Europio"),
    (64,"Gd",9,11,"la","157.3","Gadolinium","钆","Gadolinium","Gadolinio"),
    (65,"Tb",9,12,"la","158.9","Terbium","铽","Terbium","Terbio"),
    (66,"Dy",9,13,"la","162.5","Dysprosium","镝","Dysprosium","Disprosio"),
    (67,"Ho",9,14,"la","164.9","Holmium","钬","Holmium","Holmio"),
    (68,"Er",9,15,"la","167.3","Erbium","铒","Erbium","Erbio"),
    (69,"Tm",9,16,"la","168.9","Thulium","铥","Thulium","Tulio"),
    (70,"Yb",9,17,"la","173.0","Ytterbium","镱","Ytterbium","Iterbio"),
    (71,"Lu",9,18,"la","175.0","Lutetium","镥","Lutécium","Lutecio"),
    # Actinides (89-103)
    (89,"Ac",10,4,"ac","(227)","Actinium","锕","Actinium","Actinio"),
    (90,"Th",10,5,"ac","232.0","Thorium","钍","Thorium","Torio"),
    (91,"Pa",10,6,"ac","231.0","Protactinium","镤","Protactinium","Protactinio"),
    (92,"U",10,7,"ac","238.0","Uranium","铀","Uranium","Uranio"),
    (93,"Np",10,8,"ac","(237)","Neptunium","镎","Neptunium","Neptunio"),
    (94,"Pu",10,9,"ac","(244)","Plutonium","钚","Plutonium","Plutonio"),
    (95,"Am",10,10,"ac","(243)","Americium","镅","Américium","Americio"),
    (96,"Cm",10,11,"ac","(247)","Curium","锔","Curium","Curio"),
    (97,"Bk",10,12,"ac","(247)","Berkelium","锫","Berkélium","Berkelio"),
    (98,"Cf",10,13,"ac","(251)","Californium","锎","Californium","Californio"),
    (99,"Es",10,14,"ac","(252)","Einsteinium","锿","Einsteinium","Einstenio"),
    (100,"Fm",10,15,"ac","(257)","Fermium","镄","Fermium","Fermio"),
    (101,"Md",10,16,"ac","(258)","Mendelevium","钔","Mendélévium","Mendelevio"),
    (102,"No",10,17,"ac","(259)","Nobelium","锘","Nobélium","Nobelio"),
    (103,"Lr",10,18,"ac","(266)","Lawrencium","铹","Lawrencium","Lawrencio"),
]

LANG_UI = {
    "en": {
        "name_idx": 6,
        "title": "PERIODIC TABLE OF THE ELEMENTS",
        "subtitle": "All 118 Elements · Monochrome Ink-Saving A4 Reference",
        "key_z": "Atomic #",
        "key_sym": "Symbol",
        "key_name": "Name",
        "key_mass": "Atomic Mass",
        "lanth": "57–71 Lanthanides",
        "actin": "89–103 Actinides",
        "cats": [
            ("am", "Alkali Metals"), ("ae", "Alkaline Earth"), ("tm", "Transition Metals"),
            ("pm", "Post-Transition"), ("md", "Metalloids"), ("nm", "Nonmetals"),
            ("hg", "Halogens"), ("ng", "Noble Gases"), ("la", "Lanthanides"), ("ac", "Actinides")
        ]
    },
    "zh": {
        "name_idx": 7,
        "title": "化学元素周期表（完整 118 种元素）",
        "subtitle": "黑白省墨极简学习版 · A4 横版一页速查",
        "key_z": "原子序数",
        "key_sym": "元素符号",
        "key_name": "中文名称",
        "key_mass": "相对原子质量",
        "lanth": "57–71 镧系元素",
        "actin": "89–103 锕系元素",
        "cats": [
            ("am", "碱金属"), ("ae", "碱土金属"), ("tm", "过渡金属"),
            ("pm", "贫金属"), ("md", "类金属"), ("nm", "非金属"),
            ("hg", "卤素"), ("ng", "稀有气体"), ("la", "镧系"), ("ac", "锕系")
        ]
    },
    "fr": {
        "name_idx": 8,
        "title": "TABLEAU PÉRIODIQUE DES ÉLÉMENTS",
        "subtitle": "118 Éléments · Édition A4 Noir & Blanc Économique",
        "key_z": "N° atomique",
        "key_sym": "Symbole",
        "key_name": "Nom",
        "key_mass": "Masse atomique",
        "lanth": "57–71 Lanthanides",
        "actin": "89–103 Actinides",
        "cats": [
            ("am", "Alcalins"), ("ae", "Alcalino-terreux"), ("tm", "Métaux de transition"),
            ("pm", "Métaux pauvres"), ("md", "Métalloïdes"), ("nm", "Non-métaux"),
            ("hg", "Halogènes"), ("ng", "Gaz nobles"), ("la", "Lanthanides"), ("ac", "Actinides")
        ]
    },
    "es": {
        "name_idx": 9,
        "title": "TABLA PERIÓDICA DE LOS ELEMENTOS",
        "subtitle": "Los 118 Elementos · Edición A4 Blanco y Negro Económica",
        "key_z": "N.º atómico",
        "key_sym": "Símbolo",
        "key_name": "Nombre",
        "key_mass": "Masa atómica",
        "lanth": "57–71 Lantánidos",
        "actin": "89–103 Actínidos",
        "cats": [
            ("am", "Alcalinos"), ("ae", "Alcalinotérreos"), ("tm", "Metales transición"),
            ("pm", "Otros metales"), ("md", "Metaloides"), ("nm", "No metales"),
            ("hg", "Halógenos"), ("ng", "Gases nobles"), ("la", "Lantánidos"), ("ac", "Actínidos")
        ]
    },
}


def render_lang(lang: str, ui: dict) -> str:
    n_idx = ui["name_idx"]
    cells = []
    # Group numbers header row (1..18)
    for g in range(1, 19):
        cells.append(f'<div class="grp" style="grid-row:1;grid-column:{g+1};">{g}</div>')
    # Period numbers (1..7)
    for p in range(1, 8):
        cells.append(f'<div class="per" style="grid-row:{p+1};grid-column:1;">{p}</div>')

    # Placeholder links for 57-71 and 89-103
    cells.append('<div class="el placeholder" style="grid-row:7;grid-column:4;"><div class="z">57–71</div><div class="sym">*</div></div>')
    cells.append('<div class="el placeholder" style="grid-row:8;grid-column:4;"><div class="z">89–103</div><div class="sym">**</div></div>')
    cells.append(f'<div class="f-label" style="grid-row:10;grid-column:1 / span 4;">* {html.escape(ui["lanth"])}</div>')
    cells.append(f'<div class="f-label" style="grid-row:11;grid-column:1 / span 4;">** {html.escape(ui["actin"])}</div>')

    for el in ELEMENTS:
        z, sym, r, c, cat, mass = el[0], el[1], el[2], el[3], el[4], el[5]
        name = ui.get("element_names", ())[z-1] if ui.get("element_names") else el[n_idx]
        grid_r = r + 1
        grid_c = c + 1
        cells.append(
            f'<div class="el cat-{cat}" style="grid-row:{grid_r};grid-column:{grid_c};">'
            f'<div class="el-top"><span class="z">{z}</span><span class="cmark">{cat.upper()}</span></div>'
            f'<div class="sym">{sym}</div>'
            f'<div class="nm">{html.escape(name)}</div>'
            f'<div class="ms">{mass}</div>'
            f'</div>'
        )

    # Legend box inside empty space (rows 2..4, cols 4..13)
    legend_items = "".join(
        f'<span class="leg-item"><span class="leg-sw cat-{code}">{code.upper()}</span> {html.escape(lbl)}</span>'
        for code, lbl in ui["cats"]
    )
    legend_block = f"""
    <div class="legend-area" style="grid-row:2 / span 3;grid-column:4 / span 10;">
      <div class="sample-box">
        <div class="sample-el">
          <div class="el-top"><span class="z">6</span><span class="cmark">NM</span></div>
          <div class="sym">C</div>
          <div class="nm">{html.escape(ui.get("sample_name", ELEMENTS[5][n_idx]))}</div>
          <div class="ms">12.01</div>
        </div>
        <div class="sample-notes">
          <div><b>6</b> — {html.escape(ui['key_z'])}</div>
          <div><b>C</b> — {html.escape(ui['key_sym'])}</div>
          <div><b>{html.escape(ui.get("sample_name", "Name"))}</b> — {html.escape(ui['key_name'])}</div>
          <div><b>12.01</b> — {html.escape(ui['key_mass'])}</div>
        </div>
      </div>
      <div class="leg-grid">{legend_items}</div>
    </div>
    """

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<title>{html.escape(ui['title'])} - awesome-A4</title>
<style>
  @page {{ size: 297mm 210mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 297mm;
    height: 210mm;
    background: #fff;
    color: #111;
    font-family: "Noto Sans CJK SC", "PingFang SC", "Noto Sans", "Helvetica Neue", Arial, sans-serif;
    overflow: hidden;
  }}
  .page {{
    width: 297mm;
    height: 210mm;
    padding: 7.5mm 8.5mm 6.5mm 8.5mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  header {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    border-bottom: 1.4pt solid #111;
    padding-bottom: 1.8mm;
    margin-bottom: 2.2mm;
  }}
  header h1 {{ font-size: 15pt; font-weight: 900; letter-spacing: 0.04em; }}
  header .sub {{ font-size: 8pt; color: #444; }}
  .ptable {{
    flex: 1;
    display: grid;
    grid-template-columns: 5mm repeat(18, 1fr);
    grid-template-rows: 4.5mm repeat(7, 1fr) 3mm repeat(2, 1fr);
    gap: 1.1mm;
  }}
  .grp, .per {{
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 6.5pt;
    font-weight: 800;
    color: #555;
  }}
  .f-label {{
    display: flex;
    align-items: center;
    justify-content: flex-end;
    padding-right: 2mm;
    font-size: 7pt;
    font-weight: 700;
    color: #222;
  }}
  .el {{
    border: 0.75pt solid #222;
    padding: 0.8mm 1mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background: #fff;
    overflow: hidden;
  }}
  .el.placeholder {{
    border-style: dashed;
    align-items: center;
    justify-content: center;
    background: #f7f7f7;
  }}
  .el-top {{ display: flex; justify-content: space-between; align-items: baseline; line-height: 1; }}
  .z {{ font-size: 5.8pt; font-weight: 800; }}
  .cmark {{ font-size: 4.3pt; color: #666; font-weight: 700; }}
  .sym {{ font-size: 10.5pt; font-weight: 900; text-align: center; line-height: 1.05; }}
  .nm {{ font-size: 4.9pt; text-align: center; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; color: #222; }}
  .ms {{ font-size: 4.6pt; text-align: center; color: #555; font-family: Menlo, Consolas, monospace; }}

  /* Ink-saving monochrome category styling */
  .cat-am {{ border-width: 1.2pt; background: #f2f2f2; }}
  .cat-ae {{ border-width: 1pt; background: #f8f8f8; }}
  .cat-tm {{ border: 0.7pt solid #333; }}
  .cat-pm {{ border: 0.7pt solid #444; border-bottom-width: 1.5pt; }}
  .cat-md {{ border: 0.9pt dashed #111; background: #f5f5f5; }}
  .cat-nm {{ border: 1.2pt solid #111; }}
  .cat-hg {{ border: 1.1pt double #111; background: #efefef; }}
  .cat-ng {{ border: 1.2pt solid #111; border-radius: 2mm; background: #f4f4f4; }}
  .cat-la {{ border: 0.75pt solid #222; border-top-width: 1.6pt; }}
  .cat-ac {{ border: 0.75pt dashed #222; border-top: 1.6pt solid #222; }}

  .legend-area {{
    display: flex;
    align-items: center;
    gap: 5mm;
    padding: 2mm 4mm;
  }}
  .sample-box {{
    display: flex;
    align-items: center;
    gap: 3mm;
    border: 0.8pt solid #bbb;
    padding: 2mm 3mm;
    background: #fafafa;
  }}
  .sample-el {{
    width: 18mm;
    height: 21mm;
    border: 1.3pt solid #111;
    padding: 1.2mm 1.5mm;
    background: #fff;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .sample-el .sym {{ font-size: 14pt; }}
  .sample-el .nm {{ font-size: 6pt; }}
  .sample-notes {{ font-size: 6.5pt; line-height: 1.65; color: #222; }}
  .leg-grid {{
    flex: 1;
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1.4mm 3mm;
    font-size: 6.8pt;
  }}
  .leg-item {{ display: flex; align-items: center; gap: 1.5mm; }}
  .leg-sw {{
    display: inline-block;
    width: 7.5mm;
    text-align: center;
    font-size: 5pt;
    font-weight: 800;
    padding: 0.5mm 0;
  }}
  footer {{
    margin-top: 1.8mm;
    border-top: 0.6pt solid #bbb;
    padding-top: 1.2mm;
    display: flex;
    justify-content: space-between;
    font-size: 6.6pt;
    color: #555;
  }}
</style>
</head>
<body>
<div class="page">
  <header>
    <h1>{html.escape(ui['title'])}</h1>
    <span class="sub">{html.escape(ui['subtitle'])}</span>
  </header>
  <div class="ptable">
    {"".join(cells)}
    {legend_block}
  </div>
  <footer>
    <span>awesome-A4 · {html.escape(ui.get("footer", "Free CC0 Chemistry Reference"))} ({lang.upper()}){"" if ui.get("footer") else " · Standard IUPAC Atomic Weights"}</span>
    <span>github.com/Linghui/awesome-A4</span>
  </footer>
</div>
</body>
</html>
"""


def main() -> None:
    trans_dir = HERE / "translations"
    trans_dir.mkdir(exist_ok=True)
    # Additional editions are sourced from independently maintained locale files.
    additional = {file.stem: json.loads(file.read_text(encoding="utf-8"))
                  for file in trans_dir.glob("*.json") if file.stem not in LANG_UI}
    for lang, ui in {**LANG_UI, **additional}.items():
        (trans_dir / f"{lang}.json").write_text(json.dumps(ui, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out_dir = EDITIONS / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        doc = render_lang(lang, ui)
        if lang == "ar":
            doc = doc.replace("<html lang=\"ar\">", "<html lang=\"ar\" dir=\"rtl\">", 1)
            doc = doc.replace("</head>", "<style>"+'body{direction:ltr;}body{font-family:"Noto Sans Arabic","Noto Naskh Arabic","DejaVu Sans",sans-serif;}[dir=rtl]{letter-spacing:normal}h1,.sub,.sample-notes,.leg-grid,.f-label{text-align:right;direction:rtl}.el .nm,.sample-el .nm{font-family:"DejaVu Sans",sans-serif;font-size:4.4pt;letter-spacing:0;line-height:1.45}.sample-notes b{unicode-bidi:isolate;direction:ltr}'+"</style></head>", 1)
            doc = doc.replace('Free CC0 Chemistry Reference', 'مرجع كيمياء مجّاني وفق CC0')
            doc = doc.replace('Standard IUPAC Atomic Weights', 'الأوزان الذرية المعيارية وفق IUPAC')
            doc = doc.replace('<b>Name</b>', '<b>الكربون</b>')
            doc = doc.replace('>Carbon</div>', '>الكربون</div>')
        (out_dir / "source.html").write_text(doc, encoding="utf-8")


if __name__ == "__main__":
    main()
