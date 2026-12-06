#!/usr/bin/env python3
"""Render 5-language Essential Community Health Poster: Handwashing, Clean Water & Homemade ORS."""
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

DATA = {
    "en": {
        "title": "Healthy Hands · Safe Water · Rehydration",
        "subtitle": "Essential Low-Cost Family & School Health Guide (Aligned with WHO / UNICEF Public Health Basics)",
        "s1_title": "1. WASH HANDS WITH SOAP (AT LEAST 20 SECONDS)",
        "s1_when": "CRITICAL TIMES: Before eating or cooking · After using the toilet · After cleaning a child · After touching animals.",
        "s1_steps": [
            ("1. Wet & Soap", "Wet hands with clean water and apply soap (or clean wood ash if no soap)."),
            ("2. Palms", "Rub palms firmly together."),
            ("3. Backs", "Wash the back of both hands."),
            ("4. Between Fingers", "Interlace fingers and scrub well."),
            ("5. Thumbs & Nails", "Clean around both thumbs and fingertips."),
            ("6. Rinse & Air Dry", "Rinse with clean poured water; air dry.")
        ],
        "s2_title": "2. MAKE DRINKING WATER SAFE",
        "s2_methods": [
            ("Method A · Boiling (Most Reliable)", "Filter cloudy water through a clean folded cloth first. Bring water to a full rolling boil for at least 1 full minute (3 min at high altitude). Let cool in a covered clean container."),
            ("Method B · Solar Disinfection (SODIS)", "Fill a clean, clear PET plastic bottle (up to 2L) with clear water, shake to add oxygen, and place flat in direct sunlight for 6 hours (2 full days if cloudy). UV rays kill germs!"),
            ("Safe Storage Rule", "Always store safe water in a clean, covered narrow-neck container. Pour water out—never dip dirty cups or hands inside!")
        ],
        "s3_title": "3. HOMEMADE ORAL REHYDRATION (ORS) — FIGHTING DEHYDRATION",
        "s3_intro": "Diarrhea causes dangerous water & salt loss, especially in young children. If medical ORS packets are not available, prepare clean homemade ORS carefully:",
        "s3_recipe": [
            ("1 LITER", "Clean, safe drinking water (5 cups of 200 mL)"),
            ("6 LEVEL tsp", "Sugar (approx. 30 grams — level, never heaped!)"),
            ("½ LEVEL tsp", "Salt (approx. 2.5 grams — taste should be NO saltier than tears!)")
        ],
        "s3_use": "Stir until completely dissolved. Give small, frequent sips (especially after each loose stool). Make a fresh batch every 24 hours. Keep breastfeeding infants!",
        "s3_warn_title": "SEEK A HEALTH CLINIC IMMEDIATELY IF:",
        "s3_warn": "Unable to drink or repeated vomiting · Blood in stool · High fever · Sunken eyes, very dry mouth, or extreme drowsiness · Symptoms last more than 2 days."
    },
    "fr": {
        "title": "Mains Propres · Eau Potable · Réhydratation",
        "subtitle": "Guide Essentiel de Santé Familiale et Scolaire (Basé sur les recommandations OMS / UNICEF)",
        "s1_title": "1. SE LAVER LES MAINS AU SAVON (AU MOINS 20 SECONDES)",
        "s1_when": "MOMENTS CLÉS : Avant de manger ou cuisiner · Après les toilettes · Après avoir changé un enfant · Après contact avec des animaux.",
        "s1_steps": [
            ("1. Eau & Savon", "Mouille les mains à l'eau propre et savonne (ou cendre propre sans savon)."),
            ("2. Paumes", "Frotte paume contre paume."),
            ("3. Dos des mains", "Lave le dos de chaque main."),
            ("4. Entre les doigts", "Entrelace les doigts et frotte bien."),
            ("5. Pouces & Ongles", "Nettoie les pouces et le bout des doigts."),
            ("6. Rincer & Sécher", "Rince à l'eau propre versée ; laisse sécher à l'air.")
        ],
        "s2_title": "2. RENDRE L'EAU POTABLE SANS DANGER",
        "s2_methods": [
            ("Méthode A · Faire bouillir (La plus sûre)", "Filtre d'abord l'eau trouble avec un tissu propre. Porte à grosse ébullition pendant au moins 1 minute (3 min en altitude). Laisse refroidir à couvert."),
            ("Méthode B · Désinfection Solaire (SODIS)", "Remplis une bouteille plastique transparente propre (max 2L) d'eau claire, secoue-la et expose-la au soleil direct pendant 6 heures (2 jours si nuageux). Les UV tuent les microbes !"),
            ("Stockage Hygiénique", "Conserve l'eau potable dans un récipient propre et fermé. Verse l'eau sans jamais plonger les mains ou une tasse sale dedans.")
        ],
        "s3_title": "3. SOLUTION DE RÉHYDRATATION ORALE (SRO) MAISON",
        "s3_intro": "La diarrhée fait perdre eau et sels vitaux, surtout chez les jeunes enfants. Sans sachet SRO médical, prépare soigneusement cette solution :",
        "s3_recipe": [
            ("1 LITRE", "D'eau potable propre (5 verres de 200 mL)"),
            ("6 c. à café RASES", "De sucre (env. 30 g — cuillères rases !)"),
            ("½ c. à café RASE", "De sel (env. 2,5 g — PAS plus salé que des larmes !)")
        ],
        "s3_use": "Mélange jusqu'à dissolution complète. Donne de petites gorgées fréquentes. Prépare une nouvelle solution après 24 heures. Continue l'allaitement des bébés !",
        "s3_warn_title": "CONSULTE UN CENTRE DE SANTÉ D'URGENCE SI :",
        "s3_warn": "Impossible de boire ou vomissements répétés · Sang dans les selles · Forte fièvre · Yeux creusés, bouche très sèche ou somnolence extrême · Plus de 2 jours."
    },
    "sw": {
        "title": "Mikono Safi · Maji Salama · Kurejesha Maji Mwilini",
        "subtitle": "Mwongozo Muhimu wa Afya kwa Familia na Shule (Kwa kuzingatia misingi ya WHO / UNICEF)",
        "s1_title": "1. NAWA MIKONO KWA SABUNI (ANGALAU SEKUNDE 20)",
        "s1_when": "NYAKATI MUHIMU: Kabla ya kula au kupika · Baada ya kutoka chooni · Baada ya kumsafisha mtoto · Baada ya kugusa wanyama.",
        "s1_steps": [
            ("1. Maji & Sabuni", "Lowesha mikono kwa maji safi na paka sabuni (au majivu safi ikikosekana)."),
            ("2. Viganja", "Sugua viganja vyote viwili pamoja."),
            ("3. Nyuma ya mikono", "Sugua sehemu ya nyuma ya kila mkono."),
            ("4. Kati ya vidole", "Pishanisha vidole na sugua katikati."),
            ("5. Vidole gumba", "Safisha vidole gumba na kucha vizuri."),
            ("6. Suuza & Kausha", "Suuza kwa maji yanayotiririka; acha vikauke hewani.")
        ],
        "s2_title": "2. FANYA MAJI YA KUNYWA KUWA SALAMA",
        "s2_methods": [
            ("Njia A · Kuchemsha (Bora Zaidi)", "Chuja maji yenye matope kwa kitambaa safi kwanza. Chemsha hadi yachemke kabisa kwa angalau dakika 1 (dakika 3 milimani). Poza kwenye chombo kilichofunikwa."),
            ("Njia B · Kutakasa kwa Jua (SODIS)", "Jaza chupa safi ya plastiki angavu (hadi lita 2) maji maangavu, tikisa, kisha weka kwenye jua kali kwa saa 6 (siku 2 kama kuna mawingu). Miale ya jua huua vijidudu!"),
            ("Hifadhi Salama", "Hifadhi maji salama katika chombo safi kilichofunikwa. Mimina maji — usiwahi kutumbukiza kikombe kichafu au mkono ndani!")
        ],
        "s3_title": "3. MCHANGANYIKO WA CHUMVI NA SUKARI (ORS) KUZUIA UPUNGUFU WA MAJI",
        "s3_intro": "Kuhara hupoteza maji na madini muhimu haraka, hasa kwa watoto wadogo. Kama pakiti za ORS za hospitali hazipo, tengeneza kwa uangalifu:",
        "s3_recipe": [
            ("LITA 1", "Maji safi na salama ya kunywa (vikombe 5 vya 200 mL)"),
            ("Vijiko 6 SAWA", "Vya chai vya sukari (gramu 30 — vijiko vilivyosawazishwa!)"),
            ("Nusu (½) kijiko", "Cha chai cha chumvi (gramu 2.5 — ISIWE na chumvi nyingi kuliko machozi!)")
        ],
        "s3_use": "Koroga mpaka vyote viyeyuke. Mpe mgonjwa kidogo kidogo mara kwa mara. Tengeneza mchanganyiko mpya kila baada ya saa 24. Endelea kunyonyesha watoto wachanga!",
        "s3_warn_title": "NENDA KITUO CHA AFYA HARAKA SANA IKIWA:",
        "s3_warn": "Anashindwa kunywa au anatapika sana · Kuna damu kwenye choo · Homa kali · Macho yamezama, mdomo mkavu sana au uchovu uliokithiri · Hali inaendelea zaidi ya siku 2."
    },
    "es": {
        "title": "Manos Limpias · Agua Segura · Rehidratación",
        "subtitle": "Guía Esencial de Salud para Familias y Escuelas (Basada en principios básicos de OMS / UNICEF)",
        "s1_title": "1. LÁVATE LAS MANOS CON JABÓN (AL MENOS 20 SEGUNDOS)",
        "s1_when": "MOMENTOS CLAVE: Antes de comer o cocinar · Después de ir al baño · Tras limpiar a un bebé · Después de tocar animales.",
        "s1_steps": [
            ("1. Agua y Jabón", "Moja las manos con agua limpia y aplica jabón (o ceniza limpia si no hay)."),
            ("2. Palmas", "Frota firmemente palma contra palma."),
            ("3. Dorsos", "Lava el dorso de ambas manos."),
            ("4. Entre dedos", "Entrelaza los dedos y frota bien."),
            ("5. Pulgares y Uñas", "Limpia ambos pulgares y yemas."),
            ("6. Enjuagar", "Enjuaga con agua limpia corriente y seca al aire.")
        ],
        "s2_title": "2. CÓMO HACER SEGURA EL AGUA PARA BEBER",
        "s2_methods": [
            ("Método A · Hervir (Más confiable)", "Filtra primero el agua turbia con un paño limpio. Hierve a borbotones durante al menos 1 minuto completo (3 min en altura). Enfría en recipiente tapado."),
            ("Método B · Desinfección Solar (SODIS)", "Llena una botella plástica transparente limpia (máx. 2L) con agua clara, agítala y déjala al sol directo 6 horas (2 días si está nublado). ¡Los rayos UV matan gérmenes!"),
            ("Almacenamiento Seguro", "Guarda siempre el agua limpia en un recipiente tapado y de boca estrecha. Vierte el agua; nunca metas manos ni tazas sucias.")
        ],
        "s3_title": "3. SUERO DE REHIDRATACIÓN ORAL CASERO (SRO)",
        "s3_intro": "La diarrea provoca pérdida peligrosa de agua y sales, sobre todo en niños pequeños. Si no hay sobres médicos de SRO, prepara esta mezcla con exactitud:",
        "s3_recipe": [
            ("1 LITRO", "De agua limpia y segura (5 vasos de 200 mL)"),
            ("6 cditas RASAS", "De azúcar (aprox. 30 g — ¡rasas, sin colmar!)"),
            ("½ cdita RASA", "De sal (aprox. 2,5 g — ¡NO más salado que las lágrimas!)")
        ],
        "s3_use": "Disuelve completamente. Da sorbos pequeños y frecuentes. Prepara mezcla nueva cada 24 horas. ¡Continúa la lactancia materna en bebés!",
        "s3_warn_title": "ACUDE DE INMEDIATO A UN CENTRO DE SALUD SI:",
        "s3_warn": "No puede beber o vomita seguido · Hay sangre en las heces · Fiebre alta · Ojos hundidos, boca muy seca o somnolencia extrema · Dura más de 2 días."
    },
    "zh": {
        "title": "科学洗手 · 安全饮水 · 防脱水补液指南",
        "subtitle": "家庭与学校基础公共卫生速查海报（参考 WHO 世界卫生组织 / UNICEF 公共卫生常识）",
        "s1_title": "一、用肥皂认真洗手（至少揉搓 20 秒）",
        "s1_when": "关键洗手时机：吃饭或做饭前 · 上厕所后 · 照顾婴幼儿或病人后 · 接触动物或垃圾后。",
        "s1_steps": [
            ("1. 湿手打皂", "用干净流动水打湿双手，涂抹肥皂（无肥皂时可用洁净草木灰）。"),
            ("2. 掌心相对", "两手掌心相对，手指并拢用力揉搓。"),
            ("3. 洗净手背", "一手掌心沿另一手背交替揉搓洗净。"),
            ("4. 揉搓指缝", "十指交叉，认真清洗手指缝隙。"),
            ("5. 拇指指尖", "旋转揉搓大拇指，并在掌心洗净指尖指甲。"),
            ("6. 冲洗晾干", "用干净流水彻底冲净泡沫，自然晾干或用干净毛巾擦干。")
        ],
        "s2_title": "二、让饮用水安全无菌的实用方法",
        "s2_methods": [
            ("方法 A · 彻底煮沸（最可靠）", "若水浑浊，先用干净折叠棉布过滤杂质。大火烧至剧烈沸腾并保持至少 1 分钟（高海拔地区 3 分钟），加盖自然放凉饮用。"),
            ("方法 B · 阳光紫外线消毒（SODIS）", "将清澈的水装入干净透明塑料瓶（2 升以内），摇晃增氧后平放于强烈阳光下暴晒至少 6 小时（阴天需 2 天），紫外线可有效灭菌！"),
            ("安全储水原则", "净化后的饮用水必须存放在干净加盖的窄口容器中；倒水饮用，切勿将脏杯子或手直接伸入水桶舀水。")
        ],
        "s3_title": "三、预防腹泻脱水：家庭自制口服补液盐（ORS）",
        "s3_intro": "腹泻极易导致水分与电解质流失，对婴幼儿尤其危险。若附近买不到医用口服补液盐，可严格按以下比例临时配制：",
        "s3_recipe": [
            ("1 升（1000 mL）", "干净安全的饮用水（约 5 杯 200 mL 水）"),
            ("6 平茶匙", "白糖（约 30 克——必须平匙，不可冒尖！）"),
            ("半平茶匙（½）", "食盐（约 2.5 克——尝起来绝不可比眼泪更咸！）")
        ],
        "s3_use": "充分搅拌至完全溶解。少量多次慢慢喂服（每次腹泻后及时补充）。超过 24 小时须重新配制。婴幼儿请继续母乳喂养！",
        "s3_warn_title": "出现以下危险信号请立即送医就诊：",
        "s3_warn": "无法进水或反复剧烈呕吐 · 大便带血 · 持续高烧 · 眼窝凹陷、口唇极干或精神萎靡嗜睡 · 症状持续超过 2 天未见好转。"
    }
}

STEP_ICONS = [
    # 1. Droplet + soap bar
    '<svg viewBox="0 0 36 30" width="32" height="26"><path d="M10,4 C10,4 5,11 5,15 a5,5 0 0 0 10,0 C15,11 10,4 10,4 Z" fill="none" stroke="#111" stroke-width="1.5"/><rect x="18" y="13" width="14" height="9" rx="3" fill="none" stroke="#111" stroke-width="1.5"/><circle cx="22" cy="8" r="1.8" fill="none" stroke="#111" stroke-width="1"/><circle cx="27" cy="6" r="1.3" fill="none" stroke="#111" stroke-width="1"/></svg>',
    # 2. Palms rubbing
    '<svg viewBox="0 0 36 30" width="32" height="26"><ellipse cx="14" cy="15" rx="6" ry="10" fill="none" stroke="#111" stroke-width="1.4"/><ellipse cx="22" cy="15" rx="6" ry="10" fill="none" stroke="#111" stroke-width="1.4"/><path d="M16,6 L20,6 M16,24 L20,24" stroke="#111" stroke-width="1.2"/></svg>',
    # 3. Back of hand
    '<svg viewBox="0 0 36 30" width="32" height="26"><rect x="7" y="10" width="18" height="12" rx="4" fill="none" stroke="#111" stroke-width="1.4"/><rect x="12" y="6" width="17" height="10" rx="4" fill="#fff" stroke="#111" stroke-width="1.4"/><path d="M16,11 L24,11" stroke="#111" stroke-width="1" stroke-dasharray="2,1.5"/></svg>',
    # 4. Between fingers
    '<svg viewBox="0 0 36 30" width="32" height="26"><path d="M6,22 L12,8 L16,16 L20,8 L24,16 L28,8 L31,22" fill="none" stroke="#111" stroke-width="1.5" stroke-linejoin="round"/><line x1="6" y1="24" x2="31" y2="24" stroke="#111" stroke-width="1.2"/></svg>',
    # 5. Thumb & nails circle
    '<svg viewBox="0 0 36 30" width="32" height="26"><circle cx="18" cy="15" r="9.5" fill="none" stroke="#111" stroke-width="1.3" stroke-dasharray="3,2"/><path d="M14,19 L14,11 A4,4 0 0 1 22,11 L22,19" fill="none" stroke="#111" stroke-width="1.5"/><circle cx="18" cy="11" r="1.5" fill="#111"/></svg>',
    # 6. Rinse water streams
    '<svg viewBox="0 0 36 30" width="32" height="26"><path d="M12,4 L12,13 M18,3 L18,14 M24,4 L24,13" stroke="#111" stroke-width="1.3" stroke-dasharray="2.5,1.5"/><path d="M7,19 Q18,26 29,19" fill="none" stroke="#111" stroke-width="1.6"/><path d="M10,23 Q18,28 26,23" fill="none" stroke="#111" stroke-width="1"/></svg>'
]


def render_lang(lang: str, d: dict) -> str:
    steps_html = []
    for idx, (st_title, st_desc) in enumerate(d["s1_steps"]):
        steps_html.append(f"""
        <div class="step-card">
          <div class="step-icon">{STEP_ICONS[idx]}</div>
          <div class="step-t">{html.escape(st_title)}</div>
          <div class="step-d">{html.escape(st_desc)}</div>
        </div>
        """)

    water_html = []
    water_icons = [
        '<svg viewBox="0 0 16 16" width="12" height="12" style="vertical-align:-2px;"><path d="M8,1 C10,5 13,7 13,10.5 A5,5 0 0 1 3,10.5 C3,7.5 5.5,6 6.5,4 C7,6 8,6.5 8,4 Z" fill="none" stroke="#111" stroke-width="1.4"/></svg>',
        '<svg viewBox="0 0 16 16" width="12" height="12" style="vertical-align:-2px;"><circle cx="8" cy="8" r="3.5" fill="none" stroke="#111" stroke-width="1.3"/><path d="M8,1.2 L8,3.2 M8,12.8 L8,14.8 M1.2,8 L3.2,8 M12.8,8 L14.8,8 M3.2,3.2 L4.6,4.6 M11.4,11.4 L12.8,12.8 M12.8,3.2 L11.4,4.6 M4.6,11.4 L3.2,12.8" stroke="#111" stroke-width="1.2"/></svg>',
        '<svg viewBox="0 0 16 16" width="12" height="12" style="vertical-align:-2px;"><rect x="5" y="1.8" width="6" height="2" rx="0.6" fill="none" stroke="#111" stroke-width="1.2"/><path d="M6,3.8 L4,7 L4,13.5 A1.2,1.2 0 0 0 5.2,14.7 L10.8,14.7 A1.2,1.2 0 0 0 12,13.5 L12,7 L10,3.8" fill="none" stroke="#111" stroke-width="1.3"/></svg>',
    ]
    for idx, (mt, md) in enumerate(d["s2_methods"]):
        water_html.append(f"""
        <div class="water-card">
          <div class="w-head"><span class="w-ico">{water_icons[idx]}</span> <strong>{html.escape(mt)}</strong></div>
          <p>{html.escape(md)}</p>
        </div>
        """)

    ors_html = []
    for qty, desc in d["s3_recipe"]:
        ors_html.append(f"""
        <div class="ors-pill">
          <div class="ors-qty">{html.escape(qty)}</div>
          <div class="ors-desc">{html.escape(desc)}</div>
        </div>
        """)

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<title>{html.escape(d['title'])} - awesome-A4</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 210mm;
    height: 297mm;
    background: #fff;
    color: #111;
    font-family: "Noto Sans CJK SC", "PingFang SC", "Noto Sans", "Helvetica Neue", Arial, sans-serif;
    overflow: hidden;
  }}
  .page {{
    width: 210mm;
    height: 297mm;
    padding: 9mm 11mm 8mm 11mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  header {{
    border: 1.8pt solid #111;
    padding: 3.2mm 4.5mm;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  header h1 {{ font-size: 15.5pt; font-weight: 900; letter-spacing: 0.01em; }}
  header .sub {{ font-size: 7.8pt; color: #333; margin-top: 1mm; }}
  .cross-badge {{
    width: 13mm;
    height: 13mm;
    border: 1.5pt solid #111;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16pt;
    font-weight: 900;
    flex-shrink: 0;
  }}
  .sec {{
    margin-top: 3.8mm;
  }}
  .sec-bar {{
    background: #111;
    color: #fff;
    padding: 1.6mm 3.5mm;
    font-size: 9.2pt;
    font-weight: 800;
    letter-spacing: 0.03em;
  }}
  .when-line {{
    border: 0.7pt solid #111;
    border-top: none;
    background: #f5f5f5;
    padding: 1.6mm 3.2mm;
    font-size: 7.4pt;
    font-weight: 700;
    line-height: 1.38;
  }}
  .steps-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 2.5mm;
    margin-top: 2.5mm;
  }}
  .step-card {{
    border: 0.8pt solid #222;
    border-radius: 1.5mm;
    padding: 2.2mm 2.6mm;
    text-align: center;
  }}
  .step-icon {{ margin-bottom: 0.8mm; }}
  .step-t {{ font-size: 8.2pt; font-weight: 800; margin-bottom: 0.8mm; }}
  .step-d {{ font-size: 6.9pt; line-height: 1.36; color: #222; }}

  .water-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 2.8mm;
    margin-top: 2.5mm;
  }}
  .water-card {{
    border: 0.8pt solid #222;
    border-radius: 1.5mm;
    padding: 2.6mm 3mm;
  }}
  .w-head {{ font-size: 8pt; margin-bottom: 1.3mm; line-height: 1.3; }}
  .w-ico {{ font-size: 9.5pt; }}
  .water-card p {{ font-size: 7pt; line-height: 1.42; color: #222; }}

  .ors-box {{
    border: 1.2pt solid #111;
    border-top: none;
    padding: 2.8mm 3.5mm 3mm 3.5mm;
  }}
  .ors-intro {{ font-size: 7.4pt; line-height: 1.4; margin-bottom: 2.4mm; color: #222; }}
  .ors-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 3mm;
    margin-bottom: 2.4mm;
  }}
  .ors-pill {{
    border: 1.2pt solid #111;
    background: #fafafa;
    padding: 2.2mm 2.5mm;
    text-align: center;
  }}
  .ors-qty {{ font-size: 11pt; font-weight: 900; border-bottom: 0.6pt dashed #666; padding-bottom: 1mm; margin-bottom: 1.2mm; }}
  .ors-desc {{ font-size: 7pt; line-height: 1.35; color: #222; }}
  .ors-use {{ font-size: 7.3pt; line-height: 1.4; font-weight: 600; color: #111; margin-bottom: 2.4mm; }}
  .warn-box {{
    border: 1.2pt dashed #111;
    background: #f2f2f2;
    padding: 2mm 3mm;
    font-size: 7.1pt;
    line-height: 1.4;
  }}
  .warn-box strong {{ font-weight: 900; }}
  footer {{
    margin-top: 2.5mm;
    border-top: 0.7pt solid #bbb;
    padding-top: 1.5mm;
    display: flex;
    justify-content: space-between;
    font-size: 6.8pt;
    color: #555;
  }}
</style>
</head>
<body>
<div class="page">
  <div>
    <header>
      <div>
        <h1>{html.escape(d['title'])}</h1>
        <div class="sub">{html.escape(d['subtitle'])}</div>
      </div>
      <div class="cross-badge">+</div>
    </header>

    <section class="sec">
      <div class="sec-bar">{html.escape(d['s1_title'])}</div>
      <div class="when-line">{html.escape(d['s1_when'])}</div>
      <div class="steps-grid">{"".join(steps_html)}</div>
    </section>

    <section class="sec">
      <div class="sec-bar">{html.escape(d['s2_title'])}</div>
      <div class="water-grid">{"".join(water_html)}</div>
    </section>

    <section class="sec">
      <div class="sec-bar">{html.escape(d['s3_title'])}</div>
      <div class="ors-box">
        <div class="ors-intro">{html.escape(d['s3_intro'])}</div>
        <div class="ors-grid">{"".join(ors_html)}</div>
        <div class="ors-use">{html.escape(d['s3_use'])}</div>
        <div class="warn-box">
          <strong>⚠ {html.escape(d['s3_warn_title'])}</strong> {html.escape(d['s3_warn'])}
        </div>
      </div>
    </section>
  </div>

  <footer>
    <span>awesome-A4 · Free CC0 Public Health Resource ({lang.upper()}) · Print & Post Freely</span>
    <span>github.com/Linghui/awesome-A4 · General education only; follow local health workers.</span>
  </footer>
</div>
</body>
</html>
"""


def main() -> None:
    trans_dir = HERE / "translations"
    trans_dir.mkdir(exist_ok=True)
    for lang, d in DATA.items():
        (trans_dir / f"{lang}.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out_dir = EDITIONS / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "source.html").write_text(render_lang(lang, d), encoding="utf-8")


if __name__ == "__main__":
    main()
