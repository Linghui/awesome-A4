#!/usr/bin/env python3
"""Localized README templates and 7-language generator for awesome-A4."""
from typing import Dict, List

README_FILES = [
    ("en", "README.md", "English"),
    ("zh", "README.zh.md", "中文"),
    ("fr", "README.fr.md", "Français"),
    ("sw", "README.sw.md", "Kiswahili"),
    ("es", "README.es.md", "Español"),
    ("pt", "README.pt.md", "Português"),
    ("ar", "README.ar.md", "العربية"),
]

CAT_I18N = {
    "01-paper-crafts": {
        "en": ("Paper Crafts & Origami", "Print-and-fold paper airplanes with exact crease lines, tangrams, origami & DIY papercraft."),
        "zh": ("纸艺与折纸", "带精确折痕线的纸飞机、七巧板、经典折纸、立体纸模与动手小手工。"),
        "fr": ("Origami & Loisirs Papier", "Avions en papier avec lignes de pliage exactes, tangrams, origami et bricolage A4."),
        "sw": ("Ufundi wa Karatasi na Origami", "Ndege za karatasi zenye mistari sahihi ya kukunja, tangram na origami rahisi."),
        "es": ("Papiroflexia y Manualidades", "Aviones de papel con líneas exactas de plegado, tangrams, origami y manualidades A4."),
        "pt": ("Dobraduras e Origami", "Aviões de papel com marcas exatas de dobra, tangrams, origami e artesanato A4."),
        "ar": ("الأشغال الورقية والأوريغامي", "طائرات ورقية بخطوط طي دقيقة، تانغرام، أوريغامي وأشغال يدوية بورقة A4 واحدة."),
    },
    "02-games-and-cards": {
        "en": ("Games, Puzzles & Cards", "Trivia card decks, two-player pen-and-paper games, coordinate duels, Sudoku & mazes."),
        "zh": ("桌游与卡牌", "问答游戏卡、双人纸笔对战游戏、坐标海岛战、数独与迷宫等逻辑谜题。"),
        "fr": ("Jeux, Cartes & Énigmes", "Cartes quiz, jeux papier-crayon à deux joueurs, bataille de coordonnées, sudokus et labyrinthes."),
        "sw": ("Michezo, Kadi na Mafumbo", "Kadi za maswali, michezo ya kalamu na karatasi ya wachezaji wawili, Sudoku na mafumbo."),
        "es": ("Juegos, Cartas y Acertijos", "Tarjetas de preguntas, juegos de papel y lápiz para dos, sudokus, laberintos y lógica."),
        "pt": ("Jogos, Cartas e Desafios", "Cartas de perguntas, jogos de papel e caneta para 2 jogadores, sudoku e labirintos."),
        "ar": ("الألعاب والبطاقات والألغاز", "بطاقات أسئلة، ألعاب الورقة والقلم للاعبين، سودوكو، متاهات وألغاز منطقية."),
    },
    "03-public-domain-books": {
        "en": ("Public Domain Pocket Books", "One-sheet 8-page folded pocket zines of timeless public-domain fables, proverbs & classics."),
        "zh": ("公版口袋书（Zine）", "一张 A4 纸剪一刀折成 8 页的迷你经典读物，收录公版寓言、世界谚语、诗词与短篇。"),
        "fr": ("Livres de Poche Libres", "Petits livres de 8 pages pliés à partir d'une seule feuille A4 : fables, proverbes et classiques libres."),
        "sw": ("Vitabu Vidogo vya Mfukoni", "Vitabu vidogo vya kurasa 8 kutoka karatasi 1 ya A4: hadithi, methali na fasihi huru."),
        "es": ("Libros de Bolsillo Libres", "Libritos de 8 páginas doblados con 1 sola hoja A4: fábulas, proverbios y clásicos libres."),
        "pt": ("Livros de Bolso Gratuitos", "Livrinhos de 8 páginas dobrados com 1 folha A4: fábulas, provérbios e clássicos gratuitos."),
        "ar": ("كتب الجيب المفتوحة (8 صفحات)", "كتيبات جيب من 8 صفحات تُطوى من ورقة A4 واحدة: حكايات وأمثال عالمية مفتوحة."),
    },
    "04-learning-and-kids": {
        "en": ("Learning, Science & Kids", "Hands-on counting kits, arithmetic practice, science labs, nature diaries & periodic tables."),
        "zh": ("教育启蒙与科学", "视觉识数卡、阶梯数学练习、科学小实验、自然观察日记与元素周期表。"),
        "fr": ("Apprentissage, Sciences & Enfants", "Cartes de calcul, exercices de maths, expériences scientifiques et tableau périodique."),
        "sw": ("Elimu, Sayansi na Watoto", "Kadi za kuhesabu, mazoezi ya hesabu, majaribio ya sayansi na jedwali la elementi."),
        "es": ("Educación, Ciencia y Niños", "Tarjetas de conteo, prácticas de matemáticas, ciencia divertida y tabla periódica."),
        "pt": ("Educação, Ciência e Crianças", "Cartões de contagem, matemática prática, ciências e tabela periódica."),
        "ar": ("التعليم والعلوم والأطفال", "بطاقات العد، تمارين الحساب، تجارب علمية، يوميات الطبيعة والجدول الدوري."),
    },
    "05-productivity-templates": {
        "en": ("Productivity & Paper Templates", "Cornell notes, 5mm dot grids, monthly calendars, habit trackers & library borrow cards."),
        "zh": ("效率纸张与手账", "康奈尔笔记、5mm 点阵纸、一页横版月历、习惯打卡与图书借阅卡。"),
        "fr": ("Modèles & Feuilles Pratiques", "Notes Cornell, papier à points 5 mm, calendriers mensuels et fiches de prêt."),
        "sw": ("Karatasi za Masomo na Mipango", "Karatasi za Cornell, nukta za 5mm, kalenda za mwezi na kadi za kuazima vitabu."),
        "es": ("Plantillas y Hojas Útiles", "Notas Cornell, papel de puntos 5 mm, calendarios mensuales y tarjetas de préstamo."),
        "pt": ("Modelos e Folhas Práticas", "Notas Cornell, papel pontilhado 5 mm, calendários mensais e cartões de empréstimo."),
        "ar": ("قوالب التخطيط وأوراق الملاحظات", "أوراق كورنيل، ورق منقط 5 مم، تقويم شهري وبطاقات استعارة."),
    },
    "06-life-and-emergency": {
        "en": ("Health, Life & Emergency Guides", "WHO-aligned handwashing, safe drinking water, homemade ORS, first aid & practical guides."),
        "zh": ("健康、生活与应急指南", "WHO 清洁饮水与洗手海报、自制防脱水 ORS、基础急救与生活速查表。"),
        "fr": ("Santé, Vie Pratique & Urgences", "Lavage des mains, eau potable, SRO maison (OMS), premiers secours et fiches pratiques."),
        "sw": ("Afya, Maisha na Dharura", "Kunawa mikono, maji salama, ORS ya nyumbani (WHO), huduma ya kwanza na miongozo."),
        "es": ("Salud, Vida Diaria y Emergencias", "Lavado de manos, agua segura, suero oral casero (OMS) y guías esenciales."),
        "pt": ("Saúde, Vida Prática e Emergências", "Lavagem das mãos, água potável, soro caseiro (OMS) e guias práticos."),
        "ar": ("الصحة والحياة اليومية والطوارئ", "غسل اليدين، المياه الآمنة، محلول الإماهة المنزلي (WHO) وأدلة الحياة."),
    },
    "07-math-code-makers": {
        "en": ("Math, Code & Maker Tools", "True-scale 1:1 rulers, protractors, 3D polyhedron nets & STEM maker sheets."),
        "zh": ("理科、编程与创客工具", "1:1 精确打印直尺、量角器、3D 立体几何展开图与创客速查表。"),
        "fr": ("Maths, Code & Outils 1:1", "Règles et rapporteurs 1:1, patrons géométriques 3D et fiches techniques."),
        "sw": ("Hisabati, Vifaa na Teknolojia", "Rula za kipimo halisi 1:1, kipima pembe na maumbo ya 3D ya kukata."),
        "es": ("Matemáticas, Código y Herramientas", "Reglas y transportadores 1:1, plantillas 3D de poliedros y guías STEM."),
        "pt": ("Matemática, Código e Ferramentas", "Réguas e transferidores 1:1, moldes 3D de poliedros e guias STEM."),
        "ar": ("الرياضيات والبرمجة وأدوات القياس", "مساطر ومنقلات بمقياس 1:1 حقيقي، وشبكات مجسمات هندسية ثلاثية الأبعاد."),
    },
    "08-art-and-mindfulness": {
        "en": ("Art, Coloring & Mindfulness", "Geometric mandalas, mindful coloring pages, story windows & world proverb bookmarks."),
        "zh": ("艺术、涂色与减压", "几何曼陀罗减压涂色、四格故事窗、世界谚语书签与公版线稿。"),
        "fr": ("Art, Coloriage & Sérénité", "Mandalas géométriques à colorier, histoires illustrées et marque-pages de proverbes."),
        "sw": ("Sanaa, Rangi na Utulivu", "Michoro ya mandala ya kupaka rangi, hadithi za picha na alama za vitabu."),
        "es": ("Arte, Colorear y Calma", "Mandalas geométricos, ventanas de cuentos y marcapáginas con proverbios."),
        "pt": ("Arte, Colorir e Bem-Estar", "Mandalas geométricas, janelas de histórias e marcadores com provérbios."),
        "ar": ("الفن والتلوين والاسترخاء", "رسومات ماندالا هندسية للتلوين، نوافذ القصص وفواصل كتب بأمثال عالمية."),
    },
}

UI = {
    "en": {
        "tagline": "Free, Open-Source, Multilingual, Ultra-Lightweight A4 Printables for Everyone on Earth",
        "web_btn": "🌐 Interactive Web Gallery & Search",
        "plain_btn": "⚡ Low-Data Plain Catalogue",
        "roadmap_btn": "📋 Content Backlog",
        "contrib_btn": "🤝 PR Rules & Contributing",
        "mission_h": "🌍 Why awesome-A4?",
        "mission_p": "Share knowledge and joy, one A4 sheet at a time. A single printed sheet costs pennies, needs **no electricity, no smartphone, and no internet**, and can be passed from hand to hand in classrooms, villages, libraries, and homes worldwide.",
        "bullets": [
            "**🗣️ Full 7-Language Coverage**: Every printable supports **English, 中文, Français, Kiswahili, Español, Português, and العربية** (enforced by automated parity checks).",
            "**⚡ Compressed for Expensive Mobile Data**: Losslessly compressed vector PDFs (`pypdf` + `qpdf`), compact grayscale previews, and a zero-JS plain HTML catalogue (`docs/browse/`).",
            "**🖤 Monochrome & Ink-Saving**: Designed for cheap black-and-white printers—crisp vector lines, zero heavy ink blocks.",
            "**☁️ 24/7 Cloud-Autonomous Growth**: GitHub Actions cloud workflows continuously rotate across all 8 categories, validate A4 sizes, compress files, and check PRs automatically.",
            "**🕊️ Free Forever (CC0)**: Dedicated to the Public Domain—print, translate, and share without restriction.",
        ],
        "cat_h": "📚 8 Core Categories",
        "col_cat": "Category", "col_titles": "Titles", "col_pdfs": "PDFs", "col_desc": "Focus",
        "col_prev": "Preview", "col_item": "Printable", "col_spec": "Spec", "col_dl": "Download Compact A4 PDF",
        "pages_unit": "p A4", "portrait": "Portrait", "landscape": "Landscape",
        "tools_lbl": "Tools", "license_lbl": "License",
        "tips_h": "🖨️ Universal Printing Tips",
        "tips": [
            "**100% Actual Size**: Choose *Actual Size / 100% Scale* for paper airplanes, 1:1 rulers/protractors, and 1-sheet 8-page pocket books.",
            "**US Letter Paper**: Except for 1:1 rulers, US Letter users can select *Fit to Page*.",
            "**Ultra-Low Cost**: Standard 70g–80g monochrome copy paper works great for every sheet.",
        ],
        "cloud_h": "☁️ Cloud Automation & PR Rules",
        "cloud_p": "Contributions and new languages are warmly welcomed! **PR Guardian** automatically checks A4 sizing, 7-language parity, open license (`CC0`/`CC-BY`/Public Domain), security, and low-bandwidth file sizes, and safely auto-merges verified static/translation PRs. See [CONTRIBUTING.md](CONTRIBUTING.md).",
        "tools_map": {"none": "None", "scissors": "Scissors", "pen": "Pen", "colored-pencils": "Pencils", "ruler": "Ruler"},
    },
    "zh": {
        "tagline": "免费、开源、7 语言全覆盖、极致省流量的 A4 可打印内容合集——用一张纸把知识与快乐带给全世界",
        "web_btn": "🌐 全球多语言导览与搜索网站",
        "plain_btn": "⚡ 极简无图省流量目录",
        "roadmap_btn": "📋 持续更新选题池",
        "contrib_btn": "🤝 PR 规范与参与共建",
        "mission_h": "🌍 为什么要做 awesome-A4？",
        "mission_p": "在**非洲、拉美、亚洲偏远地区**及世界各地的教室与家庭里，几分钱一张的普通 A4 纸**不需要手机、不需要电量、不需要网络**，却能普及救命的清洁饮水与洗手常识、带来儿童数学教具与纸笔游戏，或折成一本公版口袋书。",
        "bullets": [
            "**🗣️ 7 大语言完整覆盖**：每套作品均完整支持 **中文、English、Français（法语非洲）、Kiswahili（东非）、Español、Português、العربية**，并由云端自动做语种完整度校验。",
            "**⚡ 极致无损压缩·省流量**：通过 `pypdf` + `qpdf` 无损压缩矢量 PDF、极简灰度预览图及零 JS 纯 HTML 省流量目录（`docs/browse/zh/`），为高流量费地区大幅减负。",
            "**🖤 黑白省墨优先**：专为最便宜的普通黑白打印机优化，高对比度线条、无大面积耗墨色块。",
            "**☁️ 24/7 云端持续自动扩充**：依托 GitHub Actions 云端流水线，不依赖个人电脑开机，按 8 大分类每日轮转产出新内容、压缩体积并自动部署网站。",
            "**🕊️ 永久免费（CC0 公有领域）**：学校、公益组织、家庭与图书馆可无限量免费印刷、翻译与分发。",
        ],
        "cat_h": "📚 8 大内容分类总览",
        "col_cat": "分类", "col_titles": "套数", "col_pdfs": "PDF 数", "col_desc": "收录方向",
        "col_prev": "预览", "col_item": "作品详情", "col_spec": "规格", "col_dl": "轻量 A4 PDF 下载",
        "pages_unit": "页 A4", "portrait": "竖版", "landscape": "横版",
        "tools_lbl": "工具", "license_lbl": "协议",
        "tips_h": "🖨️ 通用打印小贴士",
        "tips": [
            "**100% 实际大小**：打印纸飞机、1:1 尺子/量角器、一纸八页口袋书时，请关闭缩放选择 **100% 实际大小**。",
            "**北美 Letter 纸**：除 1:1 测量尺外，其他内容选「适应页面」即可完美打印。",
            "**极低成本分发**：普通 70g 复印纸黑白单面打印即可，每张只需几分钱。",
        ],
        "cloud_h": "☁️ 云端自动更新与 PR 合并规范",
        "cloud_p": "欢迎全球志愿者提交新作品或新增语言翻译！仓库运行 24/7 云端 **PR Guardian** 自动审查与合规合并机制：严格校验 A4 尺寸页数、CC0/公版版权、安全无外链、语言完整度与流量体积上限。完整标准见 [CONTRIBUTING.md](CONTRIBUTING.md)。",
        "tools_map": {"none": "无需工具", "scissors": "剪刀", "pen": "笔", "colored-pencils": "彩笔", "ruler": "直尺"},
    },
    "fr": {
        "tagline": "Fiches A4 gratuites, open-source, en 7 langues et ultra-légères pour tous sur Terre",
        "web_btn": "🌐 Galerie Web Multilingue & Recherche",
        "plain_btn": "⚡ Catalogue Léger (Économie Data)",
        "roadmap_btn": "📋 Feuille de route",
        "contrib_btn": "🤝 Règles PR & Contribuer",
        "mission_h": "🌍 Pourquoi awesome-A4 ?",
        "mission_p": "Partageons savoir et joie, une feuille A4 à la fois. Une feuille imprimée coûte quelques centimes, ne demande **ni électricité ni internet**, et se partage de main en main dans les écoles et familles du monde entier.",
        "bullets": [
            "**🗣️ 7 Langues Complètes** : **Français, English, Kiswahili, Español, Português, العربية et 中文**.",
            "**⚡ Ultra-Léger pour Économiser la Data** : PDF vectoriels compressés sans perte (`pypdf` + `qpdf`) + catalogue HTML ultra-léger (`docs/browse/fr/`).",
            "**🖤 Noir & Blanc Économique** : Optimisé pour les imprimantes noir et blanc simples.",
            "**☁️ Enrichissement Continu dans le Cloud** : GitHub Actions enrichit les 8 catégories chaque jour sans dépendre d'un PC local.",
            "**🕊️ 100 % Gratuit (CC0)** : Domaine public — imprimez, traduisez et partagez librement.",
        ],
        "cat_h": "📚 8 Grandes Catégories",
        "col_cat": "Catégorie", "col_titles": "Titres", "col_pdfs": "PDFs", "col_desc": "Contenu",
        "col_prev": "Aperçu", "col_item": "Détails", "col_spec": "Format", "col_dl": "Télécharger PDF A4 léger",
        "pages_unit": "p A4", "portrait": "Portrait", "landscape": "Paysage",
        "tools_lbl": "Outils", "license_lbl": "Licence",
        "tips_h": "🖨️ Conseils d'impression",
        "tips": [
            "**Taille réelle (100 %)** : Requis pour les avions en papier, la règle 1:1 et les livres de poche 8 pages.",
            "**Papier Letter** : Utilisez *Ajuster à la page* (sauf pour la règle 1:1).",
            "**Coût minimal** : Papier ordinaire 70–80 g en noir et blanc.",
        ],
        "cloud_h": "☁️ Automatisation Cloud & Règles PR",
        "cloud_p": "Chaque Pull Request est vérifiée automatiquement par **PR Guardian** (A4, licence CC0, sécurité, taille légère). Voir [CONTRIBUTING.md](CONTRIBUTING.md).",
        "tools_map": {"none": "Aucun", "scissors": "Ciseaux", "pen": "Crayon", "colored-pencils": "Couleurs", "ruler": "Règle"},
    },
    "sw": {
        "tagline": "Nyenzo za A4 za Bure, Lugha 7 na Faili Ndogo Sana kwa Kila Mtu Duniani",
        "web_btn": "🌐 Tovuti ya Kutafuta na Kupakua",
        "plain_btn": "⚡ Orodha Rahisi ya Kuokoa MB",
        "roadmap_btn": "📋 Mpango wa Maudhui",
        "contrib_btn": "🤝 Kanuni za Kuchangia (PR)",
        "mission_h": "🌍 Kwa nini awesome-A4?",
        "mission_p": "Shiriki maarifa na furaha, karatasi moja ya A4 kwa wakati mmoja. Karatasi moja hugharimu senti chache tu — **haihitaji umeme, simu wala mtandao** — na husaidia shule, vituo vya afya na familia kote duniani.",
        "bullets": [
            "**🗣️ Lugha 7 Kamili**: **Kiswahili, English, Français, Español, Português, العربية na 中文**.",
            "**⚡ Faili Ndogo Kuokoa Gharama ya Data**: PDF zimebanwa bila kupoteza ubora + orodha ya HTML nyepesi (`docs/browse/sw/`).",
            "**🖤 Nyeusi na Nyeupe**: Imeundwa kwa printa rahisi za kawaida.",
            "**☁️ Inajiongeza Mtandaoni (Cloud 24/7)**: GitHub Actions huongeza maudhui mapya katika makundi yote 8 kila siku.",
            "**🕊️ Bure Kabisa (CC0)**: Chapisha na sambaza bure shuleni na nyumbani.",
        ],
        "cat_h": "📚 Makundi 8 Makuu",
        "col_cat": "Kundi", "col_titles": "Mada", "col_pdfs": "PDF", "col_desc": "Maelezo",
        "col_prev": "Mwonekano", "col_item": "Maelezo", "col_spec": "Vipimo", "col_dl": "Pakua PDF Ndogo ya A4",
        "pages_unit": "kur. A4", "portrait": "Wima", "landscape": "Mlalo",
        "tools_lbl": "Vifaa", "license_lbl": "Leseni",
        "tips_h": "🖨️ Vidokezo vya Kuchapisha",
        "tips": [
            "**Ukubwa Halisi (100%)**: Tumia *Actual Size 100%* kwa ndege za karatasi, rula ya 1:1 na vitabu vya kurasa 8.",
            "**Gharama Ndogo**: Karatasi ya kawaida ya 70g–80g nyeusi na nyeupe inatosha.",
            "**Shiriki Bure**: Chapisha nakala na gawa shuleni au kwa majirani!",
        ],
        "cloud_h": "☁️ Mfumo wa Wingu na Kanuni za PR",
        "cloud_p": "Kila PR hukaguliwa kiotomatiki na **PR Guardian** kwa ubora wa A4, leseni huru (CC0), usalama na ukubwa mdogo wa faili. Soma [CONTRIBUTING.md](CONTRIBUTING.md).",
        "tools_map": {"none": "Hakuna", "scissors": "Mkasi", "pen": "Kalamu", "colored-pencils": "Rangi", "ruler": "Rula"},
    },
    "es": {
        "tagline": "Materiales A4 Gratuitos, en 7 Idiomas y Ultraligeros para Todas las Personas",
        "web_btn": "🌐 Galería Web Multilingüe y Buscador",
        "plain_btn": "⚡ Catálogo Ligero (Ahorro de Datos)",
        "roadmap_btn": "📋 Lista de Contenidos",
        "contrib_btn": "🤝 Reglas de PR y Contribuir",
        "mission_h": "🌍 ¿Por qué awesome-A4?",
        "mission_p": "Comparte conocimiento y alegría, hoja a hoja. Una sola hoja A4 cuesta centavos, **no necesita electricidad ni internet**, y puede compartirse de mano en mano en escuelas, bibliotecas y hogares.",
        "bullets": [
            "**🗣️ 7 Idiomas Completos**: **Español, English, Français, Kiswahili, Português, العربية y 中文**.",
            "**⚡ Ultraligeros para Ahorrar Datos**: PDFs comprimidos sin pérdida (`pypdf` + `qpdf`) + catálogo HTML ligero (`docs/browse/es/`).",
            "**🖤 Blanco y Negro Económico**: Alto contraste para cualquier impresora básica.",
            "**☁️ Crecimiento Diario en la Nube**: GitHub Actions genera y valida nuevos imprimibles en las 8 categorías.",
            "**🕊️ Gratis para Siempre (CC0)**: Imprime, traduce y comparte sin restricciones.",
        ],
        "cat_h": "📚 8 Categorías Principales",
        "col_cat": "Categoría", "col_titles": "Títulos", "col_pdfs": "PDFs", "col_desc": "Enfoque",
        "col_prev": "Vista", "col_item": "Detalle", "col_spec": "Formato", "col_dl": "Descargar PDF A4 Ligero",
        "pages_unit": "pág. A4", "portrait": "Vertical", "landscape": "Horizontal",
        "tools_lbl": "Útiles", "license_lbl": "Licencia",
        "tips_h": "🖨️ Consejos de Impresión",
        "tips": [
            "**Tamaño real (100 %)**: Úsalo en aviones de papel, regla 1:1 y libritos de 8 páginas.",
            "**Papel Carta (Letter)**: Selecciona *Ajustar a la página* (salvo en la regla 1:1).",
            "**Costo mínimo**: Papel común de 70–80 g en blanco y negro.",
        ],
        "cloud_h": "☁️ Automatización en la Nube y Normas PR",
        "cloud_p": "Nuestro bot **PR Guardian** verifica automáticamente A4, licencia libre, seguridad y peso ligero. Consulta [CONTRIBUTING.md](CONTRIBUTING.md).",
        "tools_map": {"none": "Ninguno", "scissors": "Tijeras", "pen": "Lápiz", "colored-pencils": "Colores", "ruler": "Regla"},
    },
    "pt": {
        "tagline": "Materiais A4 Gratuitos, em 7 Idiomas e Ultraleves para Todos no Planeta",
        "web_btn": "🌐 Galeria Web Multilíngue e Busca",
        "plain_btn": "⚡ Catálogo Leve (Economia de Dados)",
        "roadmap_btn": "📋 Plano de Conteúdos",
        "contrib_btn": "🤝 Regras de PR e Contribuir",
        "mission_h": "🌍 Por que awesome-A4?",
        "mission_p": "Compartilhe conhecimento e alegria, uma folha A4 por vez. Uma folha impressa custa centavos, **não precisa de energia nem internet**, e circula livremente em escolas, vilarejos e lares.",
        "bullets": [
            "**🗣️ 7 Idiomas Completos**: **Português, English, Français, Kiswahili, Español, العربية e 中文**.",
            "**⚡ Arquivos Ultraleves**: PDFs comprimidos sem perda (`pypdf` + `qpdf`) + catálogo HTML simples (`docs/browse/pt/`).",
            "**🖤 Preto e Branco Econômico**: Alto contraste para qualquer impressora simples.",
            "**☁️ Atualização Diária na Nuvem**: GitHub Actions gera e valida novos materiais nas 8 categorias automaticamente.",
            "**🕊️ 100% Gratuito (CC0)**: Imprima, traduza e compartilhe livremente.",
        ],
        "cat_h": "📚 8 Categorias Principais",
        "col_cat": "Categoria", "col_titles": "Títulos", "col_pdfs": "PDFs", "col_desc": "Conteúdo",
        "col_prev": "Prévia", "col_item": "Detalhes", "col_spec": "Formato", "col_dl": "Baixar PDF A4 Leve",
        "pages_unit": "pág. A4", "portrait": "Retrato", "landscape": "Paisagem",
        "tools_lbl": "Itens", "license_lbl": "Licença",
        "tips_h": "🖨️ Dicas de Impressão",
        "tips": [
            "**Tamanho Real (100%)**: Obrigatório para aviões de papel, régua 1:1 e livrinhos de 8 páginas.",
            "**Papel Carta**: Use *Ajustar à página* (exceto na régua 1:1).",
            "**Baixo custo**: Papel comum 70–80 g em preto e branco.",
        ],
        "cloud_h": "☁️ Automação na Nuvem e Regras de PR",
        "cloud_p": "O bot **PR Guardian** verifica formato A4, licença CC0, segurança e tamanho leve automaticamente. Leia [CONTRIBUTING.md](CONTRIBUTING.md).",
        "tools_map": {"none": "Nenhum", "scissors": "Tesoura", "pen": "Caneta", "colored-pencils": "Lápis cor", "ruler": "Régua"},
    },
    "ar": {
        "tagline": "محتوى A4 مجاني بـ 7 لغات ومضغوط الحجم للجميع على كوكب الأرض",
        "web_btn": "🌐 موقع التصفح والبحث متعدد اللغات",
        "plain_btn": "⚡ الفهرس الخفيف لتوفير البيانات",
        "roadmap_btn": "📋 خطة المحتوى",
        "contrib_btn": "🤝 قواعد المساهمة و PR",
        "mission_h": "🌍 لماذا مشروع awesome-A4؟",
        "mission_p": "شارك المعرفة والفرح، ورقة A4 تلو الأخرى. تكلف الورقة المطبوعة بضعة سنتات فقط، **ولا تحتاج كهرباء ولا إنترنت**، ويمكن تمريرها من يد إلى يد في المدارس والقرى والبيوت.",
        "bullets": [
            "**🗣️ 7 لغات كاملة**: **العربية و English و Français و Kiswahili و Español و Português و 中文**.",
            "**⚡ حجم فائق الصغر لتوفير البيانات**: ضغط غير فاقد لملفات PDF + فهرس HTML خفيف جداً (`docs/browse/ar/`).",
            "**🖤 أبيض وأسود موفّر للحبر**: مناسب لأبسط الطابعات العادية.",
            "**☁️ تحديث سحابي يومي 24/7**: يضيف محتوى جديداً في جميع الفئات الثماني عبر GitHub Actions.",
            "**🕊️ مجاني للأبد (CC0)**: اطبع وترجم وشارك بحرية تامة.",
        ],
        "cat_h": "📚 الفئات الثماني الرئيسية",
        "col_cat": "الفئة", "col_titles": "العناوين", "col_pdfs": "ملفات PDF", "col_desc": "الوصف",
        "col_prev": "معاينة", "col_item": "التفاصيل", "col_spec": "المواصفات", "col_dl": "تحميل PDF خفيف (A4)",
        "pages_unit": "صفحة A4", "portrait": "عمودي", "landscape": "أفقي",
        "tools_lbl": "الأدوات", "license_lbl": "الرخصة",
        "tips_h": "🖨️ نصائح الطباعة",
        "tips": [
            "**الحجم الفعلي (100%)**: اختر *Actual Size 100%* للطائرات الورقية والمسطرة الحقيقية وكتيبات 8 صفحات.",
            "**توفير التكلفة**: ورق A4 عادي (70–80 جم) وطباعة أبيض وأسود تكفي تماماً.",
            "**شارك المعرفة**: اطبع نسخاً وشاركها مع المدارس والأطفال مجاناً.",
        ],
        "cloud_h": "☁️ الأتمتة السحابية وقواعد طلبات الدمج (PR)",
        "cloud_p": "يتحقق **PR Guardian** السحابي تلقائياً من مقاس A4 والرخصة المفتوحة والأمان وصغر الحجم. راجع [CONTRIBUTING.md](CONTRIBUTING.md).",
        "tools_map": {"none": "لا شيء", "scissors": "مقص", "pen": "قلم", "colored-pencils": "ألوان", "ruler": "مسطرة"},
    },
}


def build_lang_switcher(current_lang: str) -> str:
    return " · ".join(
        f"**{label}**" if code == current_lang else f"[{label}]({fname})"
        for code, fname, label in README_FILES
    )


README_FRONT_DOOR = {
  "en": [
    "The live catalogue is the current list. The tables in this README are a snapshot, not the full library.",
    "Browse printable activities",
    "Open the low-data catalogue",
    "Suggest an activity in one language"
  ],
  "zh": [
    "最新作品请看在线目录。这份 README 的表格只是快照，不是完整作品库。",
    "浏览可打印活动",
    "打开低流量目录",
    "用任意一种语言推荐活动"
  ],
  "fr": [
    "Le catalogue en ligne est à jour. Les tableaux de ce README donnent un aperçu, pas la liste complète.",
    "Parcourir les activités à imprimer",
    "Ouvrir le catalogue léger",
    "Proposer une activité dans une seule langue"
  ],
  "sw": [
    "Katalogi ya tovuti ndiyo orodha ya sasa. Majedwali ya README yanaonyesha sehemu ya maktaba, si maktaba yote.",
    "Vinjari shughuli za kuchapisha",
    "Fungua katalogi inayotumia data kidogo",
    "Pendekeza shughuli kwa lugha moja"
  ],
  "es": [
    "El catálogo en línea es la lista actual. Las tablas de este README son una muestra, no la biblioteca completa.",
    "Explorar actividades para imprimir",
    "Abrir el catálogo de bajo consumo de datos",
    "Sugerir una actividad en un solo idioma"
  ],
  "pt": [
    "O catálogo on-line é a lista atualizada. As tabelas deste README são um recorte, não a biblioteca completa.",
    "Explorar atividades para imprimir",
    "Abrir o catálogo que usa poucos dados",
    "Sugerir uma atividade em um só idioma"
  ],
  "ar": [
    "الفهرس على الموقع هو القائمة المحدّثة. جداول هذا الملف تعرض لمحة عن المكتبة وليست قائمة كاملة.",
    "تصفّح الأنشطة القابلة للطباعة",
    "افتح الفهرس قليل الاستهلاك للبيانات",
    "اقترح نشاطًا بلغة واحدة"
  ]
}

def generate_readme_for_lang(
    lang: str,
    categories: List[Dict],
    items: List[Dict],
    lang_meta: Dict,
    sort_langs_fn,
) -> str:
    ui = UI[lang]
    by_cat: Dict[str, List[Dict]] = {c["id"]: [] for c in categories}
    for it in items:
        by_cat.setdefault(it["category"], []).append(it)

    snapshot_note, web_link, plain_link, suggestion_link = README_FRONT_DOOR[lang]
    rtl_open = '<div dir="rtl">\n\n' if lang == "ar" else ""
    rtl_close = "\n</div>\n" if lang == "ar" else ""
    plain_url = f"https://linghui.github.io/awesome-A4/browse/{lang}/"

    lines = [
        '<div align="center">',
        "",
        build_lang_switcher(lang),
        "",
        "# 📄 awesome-A4",
        "",
        f"**{ui['tagline']}**",
        "",
        f"[**{web_link}**](https://linghui.github.io/awesome-A4/?lang={lang}) · "
        f"[**{plain_link}**]({plain_url}) · "
        f"[{suggestion_link}](https://github.com/Linghui/awesome-A4/issues/new?template=a4-content-suggestion.md)",
        "",
        f"[{ui['roadmap_btn']}](BACKLOG.md) · "
        f"[{ui['contrib_btn']}](CONTRIBUTING.md)",
        "",
        "</div>",
        "",
        "---",
        "",
        rtl_open + f"## {ui['mission_h']}",
        "",
        ui["mission_p"],
        "",
    ]
    lines.extend(f"- {b}" for b in ui["bullets"])
    lines.extend([
        "", "---", "",
        f"## {ui['cat_h']}",
        "",
        snapshot_note,
        "",
        f"| # | {ui['col_cat']} | {ui['col_titles']} | {ui['col_pdfs']} | {ui['col_desc']} |",
        "| :-: | :--- | :-: | :-: | :--- |",
    ])

    for idx, c in enumerate(categories, start=1):
        cat_items = by_cat.get(c["id"], [])
        pdf_cnt = sum(len(i["editions"]) for i in cat_items)
        cname, cdesc = CAT_I18N.get(c["id"], {}).get(lang, (c["name_en"], c["desc_en"]))
        lines.append(f"| {idx:02d} | {c['emoji']} [**{cname}**](#{c['id']}) | **{len(cat_items)}** | {pdf_cnt} | {cdesc} |")

    lines.extend(["", "---", ""])
    tmap = ui["tools_map"]

    for c in categories:
        cat_items = by_cat.get(c["id"], [])
        cname, cdesc = CAT_I18N.get(c["id"], {}).get(lang, (c["name_en"], c["desc_en"]))
        lines.append(f'<a id="{c["id"]}"></a>')
        lines.append(f"## {c['emoji']} {cname}")
        lines.append("")
        lines.append(f"> {cdesc}")
        lines.append("")
        if not cat_items:
            lines.append("_Coming soon — [BACKLOG.md](BACKLOG.md)_")
            lines.append("")
            continue

        lines.append(f"| {ui['col_prev']} | {ui['col_item']} | {ui['col_spec']} | {ui['col_dl']} |")
        lines.append("| :---: | :--- | :--- | :--- |")

        for it in cat_items:
            editions = it["editions"]
            pref_lang = lang if lang in editions else it["default_edition"]
            pages_base = "https://linghui.github.io/awesome-A4"
            primary_pdf = f"{pages_base}/{editions[pref_lang]['pdf']}"
            img_rel = it["preview"]

            loc = it.get("i18n", {}).get(lang, {})
            title_main = loc.get("title") or (it["title_zh"] if lang == "zh" else it["title_en"])
            title_sub = it["title_en"] if title_main != it["title_en"] else it["title_zh"]
            summary_txt = loc.get("summary") or (it["summary_zh"] if lang == "zh" else it["summary_en"])
            instr_txt = loc.get("instructions") or (it["instructions_zh"] if lang == "zh" else it["instructions_en"])

            tools_txt = ", ".join(tmap.get(t, t) for t in it.get("tools_needed", ["none"]))
            orient_txt = ui["portrait"] if it["orientation"] == "portrait" else ui["landscape"]
            spec_cell = (
                f"**{it['pages']} {ui['pages_unit']}**<br>"
                f"{orient_txt}<br>"
                f"{ui['tools_lbl']}: {tools_txt}<br>"
                f"{ui['license_lbl']}: `{it['license']}`"
            )
            detail_cell = (
                f"**{title_main}**<br>"
                f"<sub>{title_sub}</sub><br><br>"
                f"{summary_txt}<br>"
                f"<sub>🖨️ {instr_txt}</sub>"
            )
            dl_links = []
            for elang in sort_langs_fn(list(editions.keys())):
                ed = editions[elang]
                short = lang_meta.get(elang, {}).get("native", elang.upper())
                kb = int(round(ed["pdf_kb"]))
                star = " ⭐" if elang == lang else ""
                dl_links.append(f"[**📄 {short}** (`{kb} KB`)]({pages_base}/{ed['pdf']}){star}")
            files_cell = "<br>".join(dl_links)
            lines.append(
                f'| <a href="{primary_pdf}"><img src="{img_rel}" width="160" alt="{it["title_en"]}" /></a> '
                f"| {detail_cell} | {spec_cell} | {files_cell} |"
            )
        lines.append("")

    lines.extend(["---", "", f"## {ui['tips_h']}", ""])
    for idx, tip in enumerate(ui["tips"], start=1):
        lines.append(f"{idx}. {tip}")
    lines.extend([
        "", "---", "", f"## {ui['cloud_h']}", "", ui["cloud_p"], "",
        rtl_close + '<div align="center"><sub>awesome-A4 · Content CC0 1.0 · Code MIT · Share knowledge and joy, one sheet at a time</sub></div>',
        "",
    ])
    return "\n".join(lines)
