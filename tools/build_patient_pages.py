"""Build patient pages: second opinion guide, help with costs and rides, and a printable waiting-room flyer (EN/ES)."""
import sys, html as H, io, base64
import qrcode, qrcode.image.svg

D = sys.argv[1] if len(sys.argv) > 1 else 'dist'
SITE = 'https://dralexehsan.com'
GA = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-W67KPLQPDR"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-W67KPLQPDR');</script>"""

CSS = """<style>
.p-hero{background:linear-gradient(160deg,#2a1d63,#5b3fa0 60%,#8a3c86);color:#fff;padding:52px 0 42px}
.p-hero h1{color:#fff;font-size:clamp(2rem,5vw,3.1rem);margin:0 0 12px}.p-hero p{color:#e9e5fb;max-width:62ch;font-size:1.12rem;margin:0}
.p-body{max-width:860px}.p-body h2{margin:34px 0 12px;font-size:1.5rem}.p-body li{margin:8px 0;line-height:1.55}.p-body p{line-height:1.6}
.cardlist{display:grid;gap:14px;padding:0;list-style:none}.cardlist li{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin:0}
.cardlist strong{display:block;font-size:1.08rem;color:var(--ink)}.cardlist .ph{display:inline-block;margin-top:6px;font-weight:700}
.note{background:#fff7e6;border:1px solid #f1d49a;border-radius:16px;padding:14px 18px}
@media print{.top,.foot,.noprint{display:none}}
</style>"""

def alt_links(L, file, other_file):
    """hreflang links so search engines pair the English and Spanish versions."""
    en, es = (file, other_file) if L == 'en' else (other_file, file)
    return (f'<link rel="alternate" hreflang="en" href="{SITE}/{en}"><link rel="alternate" hreflang="es" href="{SITE}/{es}">'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}/{en}">')

def page(L, file, other, title, desc, h1, lead, body, home, back, legal):
    url = f'{SITE}/{file}'
    return f'''<!doctype html>
<html lang="{L}">
<head>
{GA}
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(title)}</title><meta name="description" content="{H.escape(desc)}"><link rel="canonical" href="{url}">
{alt_links(L, file, other[0])}
<meta name="theme-color" content="#5b3fa0"><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="favicon.svg">
<meta property="og:title" content="{H.escape(title)}"><meta property="og:description" content="{H.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/share-card.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:type" content="article"><meta property="og:site_name" content="Dr. Alex Ehsan, MD, PhD"><meta property="og:locale" content="{'es_US' if L == 'es' else 'en_US'}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@DrAlexEhsan">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:opsz,wght@12..96,600..800&display=swap">
<link rel="stylesheet" href="home.css">{CSS}
</head>
<body>
<a class="skip" href="#main">{'Skip to main content' if L == 'en' else 'Ir al contenido'}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{home}"><span class="mark" aria-hidden="true">AE</span><span><b>Dr. Alex Ehsan</b><small>{back}</small></span></a>
<a class="lang-m" style="display:inline-flex" href="{other[0]}">{other[1]}</a>
</div></header>
<main id="main"><section class="p-hero"><div class="wrap"><h1>{h1}</h1><p>{lead}</p></div></section>
<section class="sec" style="padding-top:30px"><div class="wrap p-body">{body}</div></section></main>
<footer class="foot"><div class="wrap"><p class="legal" style="border:0;margin:0;padding:0">{legal}</p></div></footer>
</body></html>'''

LEGAL = {'en': 'General education only; it does not replace advice from your own care team. Program details change, so confirm with each organization. This is Dr. Ehsan’s personal, independent website and has no connection to any of his current or former employers.',
         'es': 'Solo para educación general; no reemplaza el consejo de su propio equipo médico. Los programas cambian, así que confirme con cada organización. Este es el sitio personal e independiente del Dr. Ehsan y no tiene ninguna relación con sus empleadores actuales o anteriores.'}

# ---------------- second opinion ----------------
SO = {
'en': dict(file='second-opinion.html', other=('second-opinion-es.html', 'Español'), home='index.html', back='Back to home',
  title='Getting a Second Opinion About Cancer | Dr. Alex Ehsan, MD, PhD',
  desc='What to bring and what to ask when you get a second opinion about cancer or a blood disorder — in plain English and Spanish.',
  h1='Getting a second opinion',
  lead='A second opinion is normal and your right. Good doctors welcome it. It can confirm your diagnosis and plan, or find options you did not know about.',
  body='''<h2>When a second opinion makes sense</h2><ul>
<li>You have a new cancer diagnosis, a rare cancer, or a cancer that came back.</li><li>You were offered surgery, a transplant or a treatment with serious side effects.</li>
<li>You are not sure about your diagnosis, or the treatment is not working.</li><li>You want to know whether a clinical trial could fit you.</li></ul>
<h2>What to bring</h2><ul class="cardlist">
<li><strong>Pathology (biopsy) report</strong>Ask the hospital or lab for a copy. The second doctor may also ask for the actual slides or tissue block to be sent.</li>
<li><strong>Scan reports and images</strong>CT, PET or MRI reports, plus a disc or online link to the images.</li>
<li><strong>Blood test results</strong>Recent results, especially blood counts and any tumor markers.</li>
<li><strong>Treatment history</strong>Surgeries, chemotherapy, radiation or other treatment, with dates.</li>
<li><strong>Medicine list</strong>Everything you take, including vitamins, herbs and remedies. Bringing the bottles works too.</li>
<li><strong>Insurance card, photo ID and a referral if your plan needs one</strong>Medi-Cal and many HMO plans need a referral for a second opinion.</li></ul>
<h2>Questions to ask</h2><ol>
<li>Do you agree with my diagnosis and stage?</li><li>What would you recommend, and why? Is it different from my first doctor’s plan?</li>
<li>What is the goal of treatment — cure, control or comfort?</li><li>Are there other options, including clinical trials?</li>
<li>What happens if I wait, or choose not to have treatment?</li><li>Can I keep getting treatment close to home?</li></ol>
<h2>Good to know</h2><ul><li>You can ask for an interpreter at no cost. Many clinics have Spanish-speaking staff.</li>
<li>Bring a family member or friend to listen and take notes.</li><li>A second opinion usually does not mean you must change doctors.</li></ul>
<p class="note">Also helpful: <a href="cancer-visit-guide.html">Prepare for your cancer visit</a> · <a href="medicines.html">Cancer medicines A to Z</a> · <a href="help-with-costs.html">Help with costs and rides</a></p>'''),
'es': dict(file='second-opinion-es.html', other=('second-opinion.html', 'English'), home='es.html', back='Volver al inicio',
  title='Cómo pedir una segunda opinión sobre el cáncer | Dr. Alex Ehsan, MD, PhD',
  desc='Qué llevar y qué preguntar al pedir una segunda opinión sobre el cáncer o una enfermedad de la sangre, en español sencillo.',
  h1='Cómo pedir una segunda opinión',
  lead='Pedir una segunda opinión es normal y es su derecho. Los buenos médicos lo aceptan. Puede confirmar su diagnóstico y su plan, o mostrar opciones que no conocía.',
  body='''<h2>Cuándo conviene una segunda opinión</h2><ul>
<li>Tiene un diagnóstico nuevo de cáncer, un cáncer raro o un cáncer que regresó.</li><li>Le ofrecieron cirugía, un trasplante o un tratamiento con efectos secundarios serios.</li>
<li>No está seguro de su diagnóstico, o el tratamiento no está funcionando.</li><li>Quiere saber si un estudio clínico podría ser para usted.</li></ul>
<h2>Qué llevar</h2><ul class="cardlist">
<li><strong>Reporte de patología (biopsia)</strong>Pida una copia al hospital o laboratorio. El segundo médico también puede pedir que envíen las laminillas o el bloque de tejido.</li>
<li><strong>Reportes e imágenes de estudios</strong>Reportes de TC, PET o RM, y un disco o enlace en línea con las imágenes.</li>
<li><strong>Resultados de análisis de sangre</strong>Los más recientes, sobre todo los conteos sanguíneos y los marcadores tumorales.</li>
<li><strong>Historial de tratamiento</strong>Cirugías, quimioterapia, radiación u otros tratamientos, con fechas.</li>
<li><strong>Lista de medicamentos</strong>Todo lo que toma, incluidas vitaminas, hierbas y remedios. También puede llevar los frascos.</li>
<li><strong>Tarjeta del seguro, identificación con foto y una referencia si su plan la pide</strong>Medi-Cal y muchos planes HMO piden una referencia para una segunda opinión.</li></ul>
<h2>Preguntas para hacer</h2><ol>
<li>¿Está de acuerdo con mi diagnóstico y mi etapa?</li><li>¿Qué me recomienda y por qué? ¿Es diferente del plan de mi primer médico?</li>
<li>¿Cuál es la meta del tratamiento: curar, controlar o dar alivio?</li><li>¿Hay otras opciones, incluidos estudios clínicos?</li>
<li>¿Qué pasa si espero o si decido no tratarme?</li><li>¿Puedo seguir recibiendo el tratamiento cerca de mi casa?</li></ol>
<h2>Bueno saber</h2><ul><li>Puede pedir un intérprete sin costo. Muchas clínicas tienen personal que habla español.</li>
<li>Vaya con un familiar o amigo que escuche y tome notas.</li><li>Una segunda opinión por lo general no significa que tenga que cambiar de médico.</li></ul>
<p class="note">También le puede servir: <a href="cancer-visit-guide-es.html">Prepare su consulta de cáncer</a> · <a href="medicines-es.html">Medicamentos de la A a la Z</a> · <a href="help-with-costs-es.html">Ayuda con costos y transporte</a></p>'''),
}

# ---------------- help with costs and rides ----------------
HC = {
'en': dict(file='help-with-costs.html', other=('help-with-costs-es.html', 'Español'), home='index.html', back='Back to home',
  title='Help With Cancer Costs, Rides and Medicines | Dr. Alex Ehsan, MD, PhD',
  desc='Free and low-cost help for people with cancer in Los Angeles: rides to treatment, Medi-Cal, help paying for medicines, and support — in English and Spanish.',
  h1='Help with costs, rides and medicines',
  lead='Cancer care can be hard to afford and hard to get to. These free programs help many patients. Ask your clinic’s social worker or financial counselor too — that is their job.',
  body='''<h2>Rides to treatment</h2><ul class="cardlist">
<li><strong>Medi-Cal rides</strong>If you have Medi-Cal, rides to covered medical visits are included. Call the member services number on your Medi-Cal plan card to schedule, a few days ahead. <a href="https://www.dhcs.ca.gov/services/medi-cal/Pages/Transportation.aspx" target="_blank" rel="noopener">How Medi-Cal rides work</a></li>
<li><strong>American Cancer Society Road To Recovery</strong>Free rides to cancer appointments by volunteer drivers, where available. Call several days before your visit. <span class="ph">1-800-227-2345</span></li></ul>
<h2>Health coverage</h2><ul class="cardlist">
<li><strong>Medi-Cal</strong>California’s free or low-cost health coverage. You can apply any time of year. <a href="https://benefitscal.com/" target="_blank" rel="noopener">Apply at BenefitsCal</a></li>
<li><strong>Covered California</strong>Health plans with help paying the cost, based on income. <a href="https://www.coveredca.com/" target="_blank" rel="noopener">coveredca.com</a></li></ul>
<h2>Paying for medicines</h2><ul class="cardlist">
<li><strong>Ask about patient assistance</strong>Most companies that make cancer medicines have programs that lower the cost or give the medicine free to people who qualify. Ask your clinic or pharmacist to help you apply.</li>
<li><strong>NeedyMeds</strong>A free directory of medicine assistance programs and discount cards. <a href="https://www.needymeds.org/" target="_blank" rel="noopener">needymeds.org</a></li>
<li><strong>Patient Advocate Foundation</strong>Free case managers who help with insurance problems, medical bills and co-pay assistance. <a href="https://www.patientadvocate.org/" target="_blank" rel="noopener">patientadvocate.org</a></li></ul>
<h2>Food, housing, bills and more</h2><ul class="cardlist">
<li><strong>211 LA</strong>Dial <span class="ph">2-1-1</span> any time, in English or Spanish, for food, housing, utilities and local services. <a href="https://211la.org/" target="_blank" rel="noopener">211la.org</a></li>
<li><strong>CancerCare</strong>Free counseling and support groups by phone or online, and limited financial help. <span class="ph">1-800-813-4673</span></li>
<li><strong>American Cancer Society helpline</strong>Answers and referrals, 24 hours a day, with Spanish-speaking staff. <span class="ph">1-800-227-2345</span></li></ul>
<p class="note">Tip: tell your care team early if money, work, transportation or immigration worries make treatment hard. There is often help.</p>'''),
'es': dict(file='help-with-costs-es.html', other=('help-with-costs.html', 'English'), home='es.html', back='Volver al inicio',
  title='Ayuda con costos, transporte y medicamentos | Dr. Alex Ehsan, MD, PhD',
  desc='Ayuda gratuita o de bajo costo para personas con cáncer en Los Ángeles: transporte al tratamiento, Medi-Cal, ayuda para pagar medicamentos y apoyo, en español e inglés.',
  h1='Ayuda con costos, transporte y medicamentos',
  lead='El tratamiento del cáncer puede ser caro y difícil de alcanzar. Estos programas gratuitos ayudan a muchos pacientes. Pregunte también a la trabajadora social o al consejero financiero de su clínica: ese es su trabajo.',
  body='''<h2>Transporte al tratamiento</h2><ul class="cardlist">
<li><strong>Transporte de Medi-Cal</strong>Si tiene Medi-Cal, el transporte a sus citas médicas cubiertas está incluido. Llame al número de servicios para miembros de la tarjeta de su plan de Medi-Cal para programarlo con unos días de anticipación. <a href="https://www.dhcs.ca.gov/services/medi-cal/Pages/Transportation.aspx" target="_blank" rel="noopener">Cómo funciona (en inglés)</a></li>
<li><strong>Road To Recovery de la Sociedad Americana Contra el Cáncer</strong>Transporte gratuito a citas de cáncer con conductores voluntarios, donde esté disponible. Llame varios días antes de su cita. <span class="ph">1-800-227-2345</span></li></ul>
<h2>Seguro médico</h2><ul class="cardlist">
<li><strong>Medi-Cal</strong>La cobertura médica gratuita o de bajo costo de California. Puede solicitarla en cualquier época del año. <a href="https://benefitscal.com/" target="_blank" rel="noopener">Solicite en BenefitsCal</a></li>
<li><strong>Covered California</strong>Planes de salud con ayuda para pagar según sus ingresos. <a href="https://www.coveredca.com/espanol/" target="_blank" rel="noopener">coveredca.com</a></li></ul>
<h2>Pagar los medicamentos</h2><ul class="cardlist">
<li><strong>Pregunte por la asistencia al paciente</strong>La mayoría de las compañías que fabrican medicamentos contra el cáncer tienen programas que bajan el costo o dan el medicamento gratis a quienes califican. Pida a su clínica o farmacéutico que le ayude a solicitarlo.</li>
<li><strong>NeedyMeds</strong>Un directorio gratuito de programas de ayuda con medicamentos y tarjetas de descuento. <a href="https://www.needymeds.org/" target="_blank" rel="noopener">needymeds.org</a></li>
<li><strong>Patient Advocate Foundation</strong>Administradores de casos gratuitos que ayudan con problemas del seguro, facturas médicas y copagos. <a href="https://www.patientadvocate.org/" target="_blank" rel="noopener">patientadvocate.org</a></li></ul>
<h2>Comida, vivienda, cuentas y más</h2><ul class="cardlist">
<li><strong>211 LA</strong>Marque <span class="ph">2-1-1</span> a cualquier hora, en español o inglés, para comida, vivienda, servicios públicos y ayuda local. <a href="https://211la.org/" target="_blank" rel="noopener">211la.org</a></li>
<li><strong>CancerCare</strong>Consejería y grupos de apoyo gratuitos por teléfono o en línea, y ayuda financiera limitada. <span class="ph">1-800-813-4673</span></li>
<li><strong>Línea de ayuda de la Sociedad Americana Contra el Cáncer</strong>Respuestas y referencias las 24 horas, con personal que habla español. <span class="ph">1-800-227-2345</span></li></ul>
<p class="note">Consejo: avise pronto a su equipo médico si el dinero, el trabajo, el transporte o preocupaciones de inmigración le dificultan el tratamiento. Con frecuencia hay ayuda.</p>'''),
}

# ---------------- side effects of treatment (links to the National Cancer Institute's page on each one) ----------------
# No advice of our own here: one plain-language name per side effect, linked to NCI's English or Spanish page.
# The "call right away" list is the same one as on the medicines pages (tools/build_medicines.py): change both together.
NCI = {'en': 'https://www.cancer.gov/about-cancer/treatment/side-effects', 'es': 'https://www.cancer.gov/espanol/cancer/tratamiento/efectos-secundarios'}
SIDE_GROUPS = [
 ('common', 'Eating, stomach and bowels', 'Comida, estómago e intestinos', [
  ('nausea-vomiting', 'nauseas-vomitos', 'Nausea and vomiting', 'Náuseas y vómitos'),
  ('diarrhea', 'diarrea', 'Diarrhea', 'Diarrea'),
  ('constipation', 'estrenimiento', 'Constipation', 'Estreñimiento'),
  ('mouth-throat', 'boca-garganta', 'Mouth sores, dry mouth and throat problems', 'Llagas en la boca, boca seca y problemas de garganta'),
  ('appetite-loss', 'perdida-apetito', 'Loss of appetite and weight changes', 'Falta de apetito y cambios de peso'),
  ('nutrition', 'nutricion', 'Eating well during treatment', 'Comer bien durante el tratamiento')]),
 ('energy', 'Tiredness, sleep, pain and memory', 'Cansancio, sueño, dolor y memoria', [
  ('fatigue', 'fatiga', 'Tiredness (fatigue)', 'Cansancio (fatiga)'),
  ('sleep-problems', 'insomnio', 'Trouble sleeping', 'Problemas para dormir'),
  ('pain', 'dolor', 'Pain', 'Dolor'),
  ('memory', 'memoria', 'Memory or concentration problems (“chemo brain”)', 'Problemas de memoria o concentración'),
  ('nerve-problems', 'problemas-nervios', 'Numbness or tingling in hands and feet (neuropathy)', 'Adormecimiento u hormigueo en manos y pies (neuropatía)')]),
 ('hair-skin', 'Hair, skin and swelling', 'Cabello, piel e hinchazón', [
  ('hair-loss', 'caida-pelo', 'Hair loss', 'Caída del cabello'),
  ('skin-nail-changes', 'cambios-piel-unas', 'Skin and nail changes', 'Cambios en la piel y las uñas'),
  ('edema', 'edema', 'Swelling (edema)', 'Hinchazón (edema)'),
  ('lymphedema', 'linfedema', 'Lymphedema', 'Linfedema')]),
 ('blood-counts', 'Low blood counts and infection', 'Conteos bajos de la sangre e infección', [
  ('infection', 'infecciones', 'Infection and low white cells (neutropenia)', 'Infección y glóbulos blancos bajos (neutropenia)'),
  ('anemia', 'anemia', 'Low red cells (anemia)', 'Glóbulos rojos bajos (anemia)'),
  ('bleeding-bruising', 'sangrado-moretones', 'Bleeding, bruising and low platelets', 'Sangrado, moretones y plaquetas bajas')]),
 ('immunotherapy', 'Immunotherapy', 'Inmunoterapia', [
  ('organ-inflammation', 'inflamacion-de-organos', 'Inflammation in the organs from immunotherapy', 'Inflamación de los órganos por la inmunoterapia'),
  ('flu-symptoms', 'sintomas-pseudogripales', 'Flu-like symptoms', 'Síntomas parecidos a la gripe')]),
 ('private', 'Bladder, fertility and sexual health', 'Vejiga, fertilidad y salud sexual', [
  ('urination-changes', 'problemas-urinarios', 'Urinary and bladder problems', 'Problemas urinarios y de la vejiga'),
  ('fertility-women', 'fecundidad-mujeres', 'Fertility: women', 'Fertilidad: mujeres'),
  ('fertility-men', 'fecundidad-hombres', 'Fertility: men', 'Fertilidad: hombres'),
  ('sexuality-women', 'sexualidad-mujeres', 'Sexual health: women', 'Salud sexual: mujeres'),
  ('sexuality-men', 'sexualidad-hombres', 'Sexual health: men', 'Salud sexual: hombres')]),
]
SIDE_CSS = """<style>.se{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:10px;padding:0;list-style:none}.p-body .se li{margin:0}
.se a{display:flex;align-items:center;min-height:52px;height:100%;padding:12px 16px;background:#fff;border:1px solid var(--line);border-radius:14px;font-weight:700;text-decoration:none;color:var(--ink)}
.se a:hover,.se a:focus-visible{border-color:#5b3fa0;text-decoration:underline}.call{background:#fdecec;border:1px solid #efb4b4;border-radius:16px;padding:4px 20px 10px}.p-body .call h2{margin:14px 0 6px;font-size:1.25rem}</style>"""

def side_links(L):
    out = []
    for gid, en, es, rows in SIDE_GROUPS:
        items = ''.join(f'<li><a href="{NCI[L]}/{r[0] if L == "en" else r[1]}" target="_blank" rel="noopener">{r[2] if L == "en" else r[3]}</a></li>' for r in rows)
        out.append(f'<h2 id="{gid}">{en if L == "en" else es}</h2><ul class="se">{items}</ul>')
    return ''.join(out)

SE = {
'en': dict(file='side-effects.html', other=('side-effects-es.html', 'Español'), home='index.html', back='Back to home',
  title='Cancer Treatment Side Effects, One by One | Dr. Alex Ehsan, MD, PhD',
  desc='Find help for a side effect of cancer treatment: nausea, hair loss, mouth sores, tiredness, numbness and more, in English and Spanish.',
  h1='Side effects of cancer treatment',
  lead='Tap what is bothering you. Each one opens a plain-language page from the National Cancer Institute. Tell your own care team about any side effect you have.',
  legal='General education only; it does not replace advice from your own care team. The linked pages belong to the National Cancer Institute, which does not endorse this site. This is Dr. Ehsan’s personal, independent website and has no connection to any of his current or former employers.',
  body=SIDE_CSS + """<div class="call"><h2>Call your care team right away for</h2><ul>
<li>A temperature of 100.4°F (38°C) or higher, or shaking chills</li><li>Trouble breathing, chest pain or a new cough</li><li>Bleeding or bruising that won’t stop</li>
<li>Vomiting or diarrhea that won’t stop, or you can’t keep fluids down</li><li>A new rash, swelling, or a reaction during or after an infusion</li><li>New confusion, severe weakness or severe pain</li></ul>
<p><strong>For a medical emergency, call 911.</strong></p></div>""" + side_links('en') + """
<p class="note">Also helpful: <a href="medicines.html">Cancer medicines A to Z</a> · <a href="neutropenia.html">Low white cells (neutropenia)</a> · <a href="low-platelets-itp.html">Low platelets</a> · <a href="cancer-visit-guide.html">Prepare for your cancer visit</a></p>"""),
'es': dict(file='side-effects-es.html', other=('side-effects.html', 'English'), home='es.html', back='Volver al inicio',
  title='Efectos secundarios del tratamiento del cáncer | Dr. Alex Ehsan, MD, PhD',
  desc='Ayuda en español para cada efecto secundario del tratamiento del cáncer: náuseas, caída del cabello, llagas en la boca, cansancio y más.',
  h1='Efectos secundarios del tratamiento del cáncer',
  lead='Toque lo que le molesta. Cada uno abre una página en español sencillo del Instituto Nacional del Cáncer. Avise a su propio equipo médico de cualquier efecto secundario que tenga.',
  legal='Solo para educación general; no reemplaza el consejo de su propio equipo médico. Las páginas enlazadas son del Instituto Nacional del Cáncer, que no respalda este sitio. Este es el sitio personal e independiente del Dr. Ehsan y no tiene ninguna relación con sus empleadores actuales o anteriores.',
  body=SIDE_CSS + """<div class="call"><h2>Llame de inmediato a su equipo médico si tiene</h2><ul>
<li>Temperatura de 100.4 °F (38 °C) o más, o escalofríos fuertes</li><li>Dificultad para respirar, dolor de pecho o tos nueva</li><li>Sangrado o moretones que no paran</li>
<li>Vómitos o diarrea que no paran, o no puede tomar líquidos</li><li>Un sarpullido nuevo, hinchazón o una reacción durante o después de una infusión</li><li>Confusión nueva, debilidad intensa o dolor intenso</li></ul>
<p><strong>Para una emergencia médica, llame al 911.</strong></p></div>""" + side_links('es') + """
<p class="note">También le puede servir: <a href="medicines-es.html">Medicamentos de la A a la Z</a> · <a href="neutropenia-es.html">Glóbulos blancos bajos (neutropenia)</a> · <a href="low-platelets-itp-es.html">Plaquetas bajas</a> · <a href="cancer-visit-guide-es.html">Prepare su consulta de cáncer</a></p>"""),
}

# ---------------- understand my scan (Start Here step 2; links only, Dec 25, 2026) ----------------
# No medical content of our own: each scan type links to the RadiologyInfo.org patient page (American College of
# Radiology and RSNA) in the reader's language, plus NCI and MedlinePlus pages. All URLs returned 200 on Dec 25, 2026.
RI = 'https://www.radiologyinfo.org/{L}/info/{p}'
SCAN_GROUPS = [
 ('scans', 'Scans used in cancer care', 'Estudios que se usan en el cuidado del cáncer', [
  ('pet', 'PET/CT scan', 'PET/TC (tomografía por emisión de positrones)'),
  ('bodyct', 'CT scan of the body', 'TC (tomografía computarizada) del cuerpo'),
  ('chestct', 'CT scan of the chest', 'TC del tórax (pecho)'),
  ('abdominct', 'CT scan of the belly and pelvis', 'TC del abdomen y la pelvis'),
  ('bodymr', 'MRI of the body', 'RM (resonancia magnética) del cuerpo'),
  ('bone-scan', 'Bone scan', 'Gammagrafía de hueso'),
  ('genus', 'Ultrasound', 'Ultrasonido (ecografía)')]),
 ('breast', 'Breast imaging', 'Estudios de la mama', [
  ('mammo', 'Mammogram', 'Mamografía'),
  ('breastmr', 'Breast MRI', 'Resonancia magnética de la mama')]),
 ('reports', 'Reading your report', 'Cómo leer su informe', [
  ('htr-your-pet-ct-radiology-report', 'How to read your PET/CT report', 'Cómo leer el informe de su PET/TC'),
  ('htr-lung-cancer-screening-report', 'How to read your lung cancer screening report', 'Cómo leer el informe de su examen de detección del cáncer de pulmón')]),
]
SCAN_MORE = {
 'en': [('https://www.cancer.gov/about-cancer/diagnosis-staging/staging', 'Cancer staging: what the stage means (National Cancer Institute)'),
        ('https://www.cancer.gov/about-cancer/diagnosis-staging/diagnosis/pathology-reports-fact-sheet', 'Your pathology (biopsy) report (National Cancer Institute)'),
        ('https://medlineplus.gov/diagnosticimaging.html', 'All imaging tests (MedlinePlus)')],
 'es': [('https://www.cancer.gov/espanol/cancer/diagnostico-estadificacion/estadificacion', 'La estadificación del cáncer: qué significa la etapa (Instituto Nacional del Cáncer)'),
        ('https://www.cancer.gov/espanol/cancer/diagnostico-estadificacion/diagnostico/hoja-informativa-informes-de-patologia', 'Su informe de patología (biopsia) (Instituto Nacional del Cáncer)'),
        ('https://medlineplus.gov/spanish/diagnosticimaging.html', 'Todos los estudios por imágenes (MedlinePlus)')],
}

def scan_links(L):
    out = []
    for gid, en, es, rows in SCAN_GROUPS:
        items = ''.join(f'<li><a href="{RI.format(L=L, p=p)}" target="_blank" rel="noopener">{e if L == "en" else s}</a></li>' for p, e, s in rows)
        out.append(f'<h2 id="{gid}">{en if L == "en" else es}</h2><ul class="se">{items}</ul>')
    items = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t in SCAN_MORE[L])
    out.append(f'<h2 id="more">{"Biopsy, stage and other tests" if L == "en" else "Biopsia, etapa y otros estudios"}</h2><ul class="se">{items}</ul>')
    return ''.join(out)

SC = {
'en': dict(file='scans.html', other=('scans-es.html', 'Español'), home='index.html', back='Back to home',
  title='Understand My Scan: PET, CT, MRI and More | Dr. Alex Ehsan, MD, PhD',
  desc='Plain-language guides to PET/CT, CT, MRI, bone scans, ultrasound and mammograms, and how to read your report, in English and Spanish.',
  h1='Understand my scan',
  lead='Tap the scan you had. Each one opens a plain-language page from RadiologyInfo.org, written by radiologists. Go over your own results with your care team.',
  legal='General education only; it does not replace advice from your own care team. The linked pages belong to RadiologyInfo.org (American College of Radiology and RSNA), the National Cancer Institute and MedlinePlus, which do not endorse this site. This is Dr. Ehsan’s personal, independent website and has no connection to any of his current or former employers.',
  body=SIDE_CSS + scan_links('en') + """
<h2 id="ask">Questions to bring to your visit</h2><ul>
<li>What did the scan show, in plain words?</li><li>Is anything different from my last scan?</li><li>What happens next, and do I need another test?</li><li>Can I have a copy of the report and the images?</li></ul>
<p class="note">Also helpful: <a href="cancer-visit-guide.html">Prepare for your cancer visit</a> · <a href="blood-disorders.html">Cancer and blood topics</a> · <a href="second-opinion.html">Getting a second opinion</a></p>"""),
'es': dict(file='scans-es.html', other=('scans.html', 'English'), home='es.html', back='Volver al inicio',
  title='Entender mi estudio: PET, TC, resonancia y más | Dr. Alex Ehsan, MD, PhD',
  desc='Guías en español sencillo sobre la PET/TC, la TC, la resonancia, la gammagrafía, el ultrasonido y la mamografía, y cómo leer su informe.',
  h1='Entender mi estudio',
  lead='Toque el estudio que le hicieron. Cada uno abre una página en español de RadiologyInfo.org, escrita por radiólogos. Repase sus propios resultados con su equipo médico.',
  legal='Solo para educación general; no reemplaza el consejo de su propio equipo médico. Las páginas enlazadas son de RadiologyInfo.org (American College of Radiology y RSNA), del Instituto Nacional del Cáncer y de MedlinePlus, que no respaldan este sitio. Este es el sitio personal e independiente del Dr. Ehsan y no tiene ninguna relación con sus empleadores actuales o anteriores.',
  body=SIDE_CSS + scan_links('es') + """
<h2 id="ask">Preguntas para llevar a su cita</h2><ul>
<li>¿Qué mostró el estudio, en palabras sencillas?</li><li>¿Hay algo diferente desde mi último estudio?</li><li>¿Qué sigue? ¿Necesito otro estudio?</li><li>¿Me pueden dar una copia del informe y de las imágenes?</li></ul>
<p class="note">También le puede servir: <a href="cancer-visit-guide-es.html">Prepare su consulta de cáncer</a> · <a href="blood-disorders-es.html">Temas de cáncer y sangre</a> · <a href="second-opinion-es.html">Cómo pedir una segunda opinión</a></p>"""),
}

for spec in (SO, HC, SE, SC):
    for L, s in spec.items():
        open(f"{D}/{s['file']}", 'w', encoding='utf-8').write(page(L, s['file'], s['other'], s['title'], s['desc'], s['h1'], s['lead'], s['body'], s['home'], s['back'], s.get('legal', LEGAL[L])))

# ---------------- printable waiting-room flyer with QR code ----------------
def qr_svg(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=2)
    b = io.BytesIO(); img.save(b); return b.getvalue().decode()

for L, url, file in (('en', SITE + '/', 'flyer.html'), ('es', SITE + '/es.html', 'flyer-es.html')):
    svg = qr_svg(url)
    open(f'{D}/qr-{L}.svg', 'w').write(svg)
    if L == 'en':
        h, sub, items, foot = ('Free answers about cancer and blood disorders', 'In plain English and Spanish. On your phone, any time.',
            ['What your diagnosis and scan results mean', 'Look up any cancer medicine by name', 'What to bring for a second opinion', 'Help with costs, rides and medicines', 'When to call your care team right away'],
            'Scan the code with your phone camera, or type:')
    else:
        h, sub, items, foot = ('Respuestas gratis sobre el cáncer y la sangre', 'En español sencillo y en inglés. En su teléfono, a cualquier hora.',
            ['Qué significan su diagnóstico y sus estudios', 'Busque cualquier medicamento contra el cáncer por su nombre', 'Qué llevar para una segunda opinión', 'Ayuda con costos, transporte y medicamentos', 'Cuándo llamar de inmediato a su equipo médico'],
            'Escanee el código con la cámara de su teléfono, o escriba:')
    other = 'flyer-es.html' if L == 'en' else 'flyer.html'
    open(f'{D}/{file}', 'w', encoding='utf-8').write(f'''<!doctype html><html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{'Flyer' if L == 'en' else 'Volante'} | dralexehsan.com</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:opsz,wght@12..96,700..800&display=swap">
<style>@page{{size:letter;margin:0.5in}}body{{font-family:'Atkinson Hyperlegible',system-ui,sans-serif;color:#17153a;margin:0;background:#fff}}
.f{{max-width:7.5in;margin:0 auto;padding:24px;text-align:center}}.f h1{{font:800 2.5rem/1.1 'Bricolage Grotesque',sans-serif;margin:10px 0 8px;color:#2a1d63}}
.f .sub{{font-size:1.35rem;margin:0 0 18px}}.f ul{{text-align:left;font-size:1.3rem;line-height:1.5;max-width:5.6in;margin:0 auto 18px;padding-left:1.2em}}
.f .qr{{width:3.1in;height:3.1in;margin:6px auto}}.f .qr svg{{width:100%;height:100%}}.f .url{{font:800 2.6rem 'Bricolage Grotesque',sans-serif;color:#5b3fa0;margin:4px 0 10px}}
.f .fine{{font-size:.95rem;color:#555;margin-top:14px}}.bar{{text-align:center;padding:12px}}@media print{{.bar{{display:none}}}}</style></head>
<body><div class="bar"><button onclick="print()">{'Print' if L == 'en' else 'Imprimir'}</button> · <a href="{other}">{'Español' if L == 'en' else 'English'}</a></div>
<div class="f"><div style="font-weight:700;letter-spacing:.08em;color:#8a3c86">DR. ALEX EHSAN, MD, PhD</div><h1>{h}</h1><p class="sub">{sub}</p>
<ul>{''.join(f'<li>{i}</li>' for i in items)}</ul><p style="font-size:1.2rem;margin:0">{foot}</p>
<div class="qr">{svg[svg.index('<svg'):]}</div><div class="url">dralexehsan.com</div>
<p class="fine">{'General education only. It does not replace your own care team. Medical emergency? Call 911.' if L == 'en' else 'Solo para educación general. No reemplaza a su equipo médico. ¿Emergencia médica? Llame al 911.'}</p></div></body></html>''')
print('built second-opinion, help-with-costs and flyer pages (EN/ES)')
