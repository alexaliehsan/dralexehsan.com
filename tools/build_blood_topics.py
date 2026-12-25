"""Build Dr. Ehsan's original blood-disorder topic pages (English + Spanish) and a hub page.
Usage: python3 tools/build_blood_topics.py dist
Adds the pages to patient-guide-index.json so homepage search finds them first."""
import sys, json, html as H
from pathlib import Path

D = Path(sys.argv[1] if len(sys.argv) > 1 else 'dist')
SITE = 'https://dralexehsan.com'
GA = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-W67KPLQPDR"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-W67KPLQPDR');</script>"""
CSS = """<style>
.p-hero{background:linear-gradient(160deg,#5a1020,#9b1c31 60%,#8a3c86);color:#fff;padding:48px 0 38px}
.p-hero h1{color:#fff;font-size:clamp(2rem,5vw,3rem);margin:0 0 12px}.p-hero p{color:#fbe9ec;max-width:62ch;font-size:1.12rem;margin:0}
.p-body{max-width:860px}.p-body h2{margin:30px 0 10px;font-size:1.45rem}.p-body li{margin:7px 0;line-height:1.55}.p-body p{line-height:1.6}
.urgent{background:#fdecee;border:1px solid #f0b3bc;border-radius:16px;padding:14px 18px}
.note{background:#fff7e6;border:1px solid #f1d49a;border-radius:16px;padding:14px 18px;font-size:.95rem}
.tgrid{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));padding:0;list-style:none}
.tgrid li{margin:0}.tgrid a{display:block;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px;text-decoration:none;height:100%}
.tgrid strong{display:block;color:var(--ink);font-size:1.08rem}.tgrid span{color:#555;font-size:.95rem}
.src{font-size:.92rem}
@media print{.top,.foot,.p-hero{background:none!important;color:#000}.p-hero h1,.p-hero p{color:#000}}
</style>"""

L10N = {
 'en': dict(back='Back to home', skip='Skip to main content', home='index.html', other='Español', what='What it is', signs='Signs and symptoms', tests='How it is found', treat='How it is treated',
   urgent='Get care right away if', ask='Questions to ask your doctor', src='Sources', hub='blood-disorders.html', hub_label='All blood topics',
   hub_title='Cancer and Blood Disorders Explained | Dr. Alex Ehsan, MD, PhD', hub_h1='Cancer and blood disorders, explained simply',
   hub_lead='The conditions Dr. Ehsan sees every day in clinic, in plain words. One page each, to read before or after your visit.',
   more='More blood and cancer topics', lib='Search all health topics', lib_url='index.html#find',
   review='Written for Dr. Ehsan’s website in plain language from the sources listed on this page. Educational only; it is not medical advice for you and does not create a doctor–patient relationship. Your own care team knows your situation best.',
   legal='General education only. This is Dr. Ehsan’s personal, independent website and has no connection to any of his current or former employers.'),
 'es': dict(back='Volver al inicio', skip='Ir al contenido', home='es.html', other='English', what='Qué es', signs='Señales y síntomas', tests='Cómo se detecta', treat='Cómo se trata',
   urgent='Busque atención de inmediato si', ask='Preguntas para su médico', src='Fuentes (en inglés)', hub='blood-disorders-es.html', hub_label='Todos los temas de la sangre',
   hub_title='Cáncer y enfermedades de la sangre explicados | Dr. Alex Ehsan, MD, PhD', hub_h1='Cáncer y enfermedades de la sangre, explicados de forma sencilla',
   hub_lead='Las condiciones que el Dr. Ehsan ve todos los días en la clínica, en palabras sencillas. Una página para cada una, para leer antes o después de su cita.',
   more='Más temas de sangre y cáncer', lib='Buscar todos los temas de salud', lib_url='es.html#find',
   review='Escrito para el sitio del Dr. Ehsan en lenguaje sencillo a partir de las fuentes que aparecen en esta página. Solo educativo; no es un consejo médico para usted y no crea una relación médico–paciente. Su propio equipo médico conoce mejor su situación.',
   legal='Solo educación general. Este es el sitio personal e independiente del Dr. Ehsan y no tiene relación con sus empleadores actuales o anteriores.'),
}

NHLBI = 'https://www.nhlbi.nih.gov/health'
T = []  # (slug, terms, sources, en dict, es dict)

def topic(slug, terms, sources, en, es): T.append((slug, terms, sources, en, es))

topic('hemolytic-anemia', 'hemolytic anemia hemolysis hemolisis anemia hemolitica AIHA autoimmune hemolytic anemia warm cold agglutinin Coombs DAT direct antiglobulin LDH haptoglobin reticulocyte bilirubin G6PD spherocytosis',
 [('NHLBI: Hemolytic anemia', NHLBI + '/anemia/hemolytic-anemia'), ('MedlinePlus: Hemolytic anemia', 'https://medlineplus.gov/ency/article/000571.htm')],
 dict(title='Hemolytic anemia', lead='When red blood cells are destroyed faster than the body can replace them.',
  what=['Red blood cells normally live about 120 days. In hemolytic anemia they break down early, so the blood carries less oxygen.',
        'It can be <b>inherited</b> (such as sickle cell disease, thalassemia, hereditary spherocytosis or G6PD deficiency) or <b>acquired</b> later in life. Acquired causes include the immune system attacking red cells (autoimmune hemolytic anemia, sometimes linked to lymphoma or CLL), some medicines, infections, artificial heart valves, and conditions that form tiny clots, such as TTP.'],
  signs=['Tiredness, weakness, shortness of breath', 'Pale skin, fast heartbeat', 'Yellow skin or eyes (jaundice)', 'Dark, tea-colored urine', 'Enlarged spleen (fullness on the upper left side of the belly)'],
  tests=['Complete blood count (CBC) and reticulocyte count (young red cells; usually high)', 'LDH and bilirubin (often high) and haptoglobin (often low)', 'Direct antiglobulin test (DAT, or Coombs test) to look for antibodies on red cells', 'A blood smear viewed under the microscope, and sometimes G6PD or other inherited tests'],
  treat=['Treatment depends on the cause: stopping a triggering medicine, treating an infection or an underlying lymphoma.', 'Autoimmune hemolytic anemia is often treated first with steroids; rituximab and other treatments are used if needed.', 'Folic acid, blood transfusions when needed, and sometimes removal of the spleen.'],
  urgent=['You have chest pain, trouble breathing or feel faint', 'Your urine turns dark or your eyes turn yellow quickly', 'You also have confusion, a severe headache or tiny red dots on the skin'],
  ask=['What is causing my red cells to break down?', 'Is my DAT (Coombs) test positive?', 'Could any of my medicines be the cause?', 'Do I need a transfusion, and what are my hemoglobin goals?']),
 dict(title='Anemia hemolítica', lead='Cuando los glóbulos rojos se destruyen más rápido de lo que el cuerpo puede reponerlos.',
  what=['Los glóbulos rojos normalmente viven unos 120 días. En la anemia hemolítica se destruyen antes, y la sangre lleva menos oxígeno.',
        'Puede ser <b>heredada</b> (como la anemia de células falciformes, la talasemia, la esferocitosis hereditaria o la deficiencia de G6PD) o <b>adquirida</b> más adelante. Las causas adquiridas incluyen que el sistema inmunitario ataque los glóbulos rojos (anemia hemolítica autoinmune, a veces ligada a linfoma o LLC), algunos medicamentos, infecciones, válvulas cardíacas artificiales y enfermedades que forman coágulos diminutos, como la PTT.'],
  signs=['Cansancio, debilidad, falta de aire', 'Piel pálida, corazón acelerado', 'Piel u ojos amarillos (ictericia)', 'Orina oscura, color té', 'Bazo agrandado (sensación de llenura en el lado izquierdo superior del abdomen)'],
  tests=['Biometría hemática (hemograma) y conteo de reticulocitos (glóbulos rojos jóvenes; suele estar alto)', 'LDH y bilirrubina (a menudo altas) y haptoglobina (a menudo baja)', 'Prueba de antiglobulina directa (DAT o prueba de Coombs) para buscar anticuerpos en los glóbulos rojos', 'Frotis de sangre al microscopio y, a veces, pruebas de G6PD u otras pruebas hereditarias'],
  treat=['El tratamiento depende de la causa: suspender un medicamento, tratar una infección o un linfoma.', 'La anemia hemolítica autoinmune suele tratarse primero con esteroides; si hace falta se usan rituximab y otros tratamientos.', 'Ácido fólico, transfusiones cuando se necesitan y, a veces, quitar el bazo.'],
  urgent=['Tiene dolor de pecho, falta de aire o se siente a punto de desmayarse', 'La orina se oscurece o los ojos se ponen amarillos rápidamente', 'También tiene confusión, dolor de cabeza fuerte o puntitos rojos en la piel'],
  ask=['¿Qué está causando que mis glóbulos rojos se destruyan?', '¿Mi prueba de Coombs (DAT) es positiva?', '¿Alguno de mis medicamentos podría ser la causa?', '¿Necesito una transfusión y cuál es la meta de mi hemoglobina?']))

topic('iron-deficiency-anemia', 'iron deficiency anemia low iron ferritin anemia por deficiencia de hierro hierro bajo iron pills IV iron infusion heavy periods falta de hierro ferropenica ferritina baja',
 [('NHLBI: Iron-deficiency anemia', NHLBI + '/anemia/iron-deficiency-anemia'), ('NIH Office of Dietary Supplements: Iron', 'https://ods.od.nih.gov/factsheets/Iron-Consumer/')],
 dict(title='Iron deficiency anemia', lead='The most common kind of anemia, and a clue that always deserves a cause.',
  what=['Your body needs iron to make hemoglobin, the part of red cells that carries oxygen. Without enough iron, red cells become small and few.',
        'Common causes are heavy menstrual periods, pregnancy, blood loss from the stomach or intestines, low iron in the diet, and poor absorption (for example celiac disease or weight-loss surgery). In men and in women after menopause, doctors look for hidden bleeding in the gut, including colon cancer.'],
  signs=['Tiredness and low energy', 'Shortness of breath with activity', 'Pale skin, brittle nails, hair loss', 'Craving ice or non-food items (pica)', 'Restless legs at night'],
  tests=['CBC (low hemoglobin, small red cells)', 'Ferritin (iron stores; low ferritin confirms the diagnosis)', 'Iron, TIBC and transferrin saturation', 'Often colonoscopy and upper endoscopy to look for bleeding'],
  treat=['Iron pills; taking them every other day may be absorbed as well and cause less stomach upset.', 'IV iron when pills do not work, cannot be tolerated, or iron is needed quickly.', 'Treating the cause of the iron loss is as important as replacing the iron.'],
  urgent=['You have black or bloody stools or are vomiting blood', 'You have chest pain or feel faint'],
  ask=['Why am I low on iron?', 'Do I need a colonoscopy or endoscopy?', 'Pills or IV iron, and for how long?', 'When will you recheck my ferritin?']),
 dict(title='Anemia por deficiencia de hierro', lead='El tipo de anemia más común, y una pista a la que siempre hay que buscarle la causa.',
  what=['El cuerpo necesita hierro para producir hemoglobina, la parte de los glóbulos rojos que lleva oxígeno. Sin suficiente hierro, los glóbulos rojos son pequeños y pocos.',
        'Las causas comunes son reglas abundantes, el embarazo, sangrado del estómago o los intestinos, poco hierro en la dieta y mala absorción (por ejemplo, enfermedad celíaca o cirugía para bajar de peso). En hombres y en mujeres después de la menopausia, los médicos buscan sangrado oculto en el intestino, incluido el cáncer de colon.'],
  signs=['Cansancio y poca energía', 'Falta de aire al hacer esfuerzo', 'Piel pálida, uñas quebradizas, caída del cabello', 'Antojo de hielo o de cosas que no son comida (pica)', 'Piernas inquietas por la noche'],
  tests=['Biometría hemática (hemoglobina baja, glóbulos rojos pequeños)', 'Ferritina (reservas de hierro; si está baja confirma el diagnóstico)', 'Hierro, TIBC y saturación de transferrina', 'Con frecuencia colonoscopia y endoscopia para buscar sangrado'],
  treat=['Pastillas de hierro; tomarlas un día sí y otro no puede absorberse igual de bien y molestar menos el estómago.', 'Hierro por vena cuando las pastillas no funcionan, no se toleran o se necesita rápido.', 'Tratar la causa de la pérdida de hierro es tan importante como reponerlo.'],
  urgent=['Tiene heces negras o con sangre, o vomita sangre', 'Tiene dolor de pecho o se siente a punto de desmayarse'],
  ask=['¿Por qué me falta hierro?', '¿Necesito colonoscopia o endoscopia?', '¿Pastillas o hierro por vena, y por cuánto tiempo?', '¿Cuándo vuelven a medir mi ferritina?']))

topic('vitamin-b12-deficiency', 'vitamin B12 deficiency cobalamin pernicious anemia macrocytic megaloblastic folate deficiency metformin numbness deficiencia de vitamina B12 anemia perniciosa',
 [('NIH Office of Dietary Supplements: Vitamin B12', 'https://ods.od.nih.gov/factsheets/VitaminB12-Consumer/'), ('NHLBI: Vitamin B12-deficiency anemia', NHLBI + '/anemia/vitamin-b12-deficiency-anemia')],
 dict(title='Vitamin B12 deficiency', lead='A common, treatable cause of anemia and nerve problems.',
  what=['Vitamin B12 is needed to make red blood cells and keep nerves healthy. Low B12 causes large red cells (macrocytic anemia) and can damage nerves if it goes on too long.',
        'Causes include pernicious anemia (the immune system blocks B12 absorption), stomach or bowel surgery, long-term use of metformin or acid-reducing medicines, older age and a vegan diet without supplements.'],
  signs=['Tiredness, shortness of breath', 'Numbness or tingling in the hands and feet', 'Trouble with balance or memory', 'A sore, smooth tongue'],
  tests=['CBC (anemia with large red cells)', 'Vitamin B12 level; methylmalonic acid if the result is borderline', 'Antibodies for pernicious anemia'],
  treat=['B12 shots or high-dose B12 pills. With pernicious anemia, treatment is usually lifelong.', 'Nerve symptoms improve best when treatment starts early.'],
  urgent=['You have new weakness, trouble walking, or confusion'],
  ask=['Why is my B12 low?', 'Shots or pills, and for how long?', 'Should my folate also be checked?']),
 dict(title='Deficiencia de vitamina B12', lead='Una causa común y tratable de anemia y de problemas en los nervios.',
  what=['La vitamina B12 es necesaria para producir glóbulos rojos y mantener sanos los nervios. La falta de B12 causa glóbulos rojos grandes (anemia macrocítica) y puede dañar los nervios si dura mucho tiempo.',
        'Las causas incluyen la anemia perniciosa (el sistema inmunitario impide absorber la B12), cirugías del estómago o el intestino, el uso prolongado de metformina o de medicinas para la acidez, la edad avanzada y una dieta vegana sin suplementos.'],
  signs=['Cansancio, falta de aire', 'Adormecimiento u hormigueo en manos y pies', 'Problemas de equilibrio o de memoria', 'Lengua adolorida y lisa'],
  tests=['Biometría hemática (anemia con glóbulos rojos grandes)', 'Nivel de vitamina B12; ácido metilmalónico si el resultado es dudoso', 'Anticuerpos de anemia perniciosa'],
  treat=['Inyecciones de B12 o pastillas de B12 en dosis altas. Con anemia perniciosa, el tratamiento suele ser de por vida.', 'Los síntomas de los nervios mejoran más si el tratamiento empieza pronto.'],
  urgent=['Tiene debilidad nueva, dificultad para caminar o confusión'],
  ask=['¿Por qué tengo la B12 baja?', '¿Inyecciones o pastillas, y por cuánto tiempo?', '¿También deben medir mi folato?']))

topic('low-platelets-itp', 'low platelets thrombocytopenia ITP immune thrombocytopenia immune thrombocytopenic purpura bruising petechiae plaquetas bajas trombocitopenia PTI',
 [('NHLBI: Immune thrombocytopenia', NHLBI + '/immune-thrombocytopenia'), ('NHLBI: Thrombocytopenia', NHLBI + '/thrombocytopenia')],
 dict(title='Low platelets and ITP', lead='Why platelet counts drop, and what immune thrombocytopenia (ITP) means.',
  what=['Platelets help blood clot. A normal count is about 150,000 to 450,000. A low count is called thrombocytopenia.',
        'Causes include ITP (the immune system destroys platelets), chemotherapy, some medicines including heparin, infections, liver disease and an enlarged spleen, and bone marrow problems. ITP is often diagnosed after other causes are ruled out.'],
  signs=['Easy bruising', 'Tiny red-purple dots on the skin (petechiae)', 'Nosebleeds or bleeding gums', 'Heavy periods; blood in urine or stool'],
  tests=['CBC, repeated to confirm', 'Blood smear to check that the count is real', 'Tests for HIV, hepatitis C and other causes; bone marrow biopsy only in some cases'],
  treat=['Many people with mild ITP and no bleeding only need monitoring.', 'Steroids or IV immune globulin (IVIG) raise the count quickly.', 'Longer-term options include thrombopoietin receptor agonists (romiplostim, eltrombopag, avatrombopag), rituximab, fostamatinib and sometimes spleen removal.'],
  urgent=['You have bleeding that will not stop, vomit blood, or have black stools', 'You have a severe headache, confusion or vision changes', 'You also have fever, confusion or dark urine (this can be TTP, an emergency)'],
  ask=['How low is too low for me?', 'Which activities or medicines (such as aspirin or ibuprofen) should I avoid?', 'Do I need treatment now, or just monitoring?']),
 dict(title='Plaquetas bajas y PTI', lead='Por qué bajan las plaquetas y qué significa la trombocitopenia inmunitaria (PTI).',
  what=['Las plaquetas ayudan a que la sangre coagule. Un conteo normal es de unas 150,000 a 450,000. Un conteo bajo se llama trombocitopenia.',
        'Las causas incluyen la PTI (el sistema inmunitario destruye las plaquetas), la quimioterapia, algunos medicamentos como la heparina, infecciones, enfermedad del hígado con bazo agrandado y problemas de la médula ósea. La PTI suele diagnosticarse después de descartar otras causas.'],
  signs=['Moretones con facilidad', 'Puntitos rojo-morados en la piel (petequias)', 'Sangrado de nariz o de encías', 'Reglas abundantes; sangre en la orina o las heces'],
  tests=['Biometría hemática, repetida para confirmar', 'Frotis de sangre para verificar que el conteo es real', 'Pruebas de VIH, hepatitis C y otras causas; biopsia de médula ósea solo en algunos casos'],
  treat=['Muchas personas con PTI leve y sin sangrado solo necesitan vigilancia.', 'Los esteroides o la inmunoglobulina por vena (IGIV) suben el conteo rápido.', 'A largo plazo hay agonistas del receptor de trombopoyetina (romiplostim, eltrombopag, avatrombopag), rituximab, fostamatinib y, a veces, quitar el bazo.'],
  urgent=['Tiene un sangrado que no para, vomita sangre o tiene heces negras', 'Tiene dolor de cabeza fuerte, confusión o cambios en la vista', 'También tiene fiebre, confusión u orina oscura (puede ser PTT, una emergencia)'],
  ask=['¿Qué tan bajo es demasiado bajo para mí?', '¿Qué actividades o medicinas (como aspirina o ibuprofeno) debo evitar?', '¿Necesito tratamiento ahora o solo vigilancia?']))

topic('ttp', 'TTP thrombotic thrombocytopenic purpura ADAMTS13 plasma exchange caplacizumab microangiopathic hemolytic anemia schistocytes HUS PTT purpura trombotica trombocitopenica',
 [('NHLBI: Thrombotic thrombocytopenic purpura', NHLBI + '/thrombotic-thrombocytopenic-purpura'), ('MedlinePlus: TTP', 'https://medlineplus.gov/ency/article/000552.htm')],
 dict(title='TTP (thrombotic thrombocytopenic purpura)', lead='A rare blood emergency that is very treatable when it is caught fast.',
  what=['In TTP, tiny clots form throughout small blood vessels. They use up platelets and break red blood cells apart (a type of hemolytic anemia), and they can harm the brain, heart and kidneys.',
        'Most adult TTP is caused by an antibody against an enzyme called ADAMTS13. A rare inherited form also exists.'],
  signs=['Bruising or tiny red dots on the skin', 'Tiredness, pale or yellow skin, dark urine', 'Confusion, headache, trouble speaking, stroke-like symptoms', 'Chest pain or belly pain'],
  tests=['CBC (low platelets and anemia) and blood smear showing broken red cells (schistocytes)', 'LDH (high) and haptoglobin (low)', 'ADAMTS13 activity level'],
  treat=['TTP is treated in the hospital right away, often before test results return.', 'Plasma exchange, steroids, caplacizumab and rituximab are standard treatments for the acquired form.'],
  urgent=['You have low platelets plus confusion, a severe headache, weakness, chest pain or dark urine. Call 911 or go to the emergency room.'],
  ask=['What was my ADAMTS13 level?', 'What are the signs of relapse?', 'How often will my blood counts be checked after I go home?']),
 dict(title='PTT (púrpura trombocitopénica trombótica)', lead='Una emergencia rara de la sangre que se trata muy bien si se detecta rápido.',
  what=['En la PTT se forman coágulos diminutos en los vasos pequeños. Gastan las plaquetas y rompen los glóbulos rojos (un tipo de anemia hemolítica), y pueden dañar el cerebro, el corazón y los riñones.',
        'La mayoría de la PTT en adultos se debe a un anticuerpo contra una enzima llamada ADAMTS13. También existe una forma heredada poco común.'],
  signs=['Moretones o puntitos rojos en la piel', 'Cansancio, piel pálida o amarilla, orina oscura', 'Confusión, dolor de cabeza, dificultad para hablar, síntomas parecidos a un derrame', 'Dolor de pecho o de abdomen'],
  tests=['Biometría hemática (plaquetas bajas y anemia) y frotis con glóbulos rojos rotos (esquistocitos)', 'LDH (alta) y haptoglobina (baja)', 'Nivel de actividad de ADAMTS13'],
  treat=['La PTT se trata en el hospital de inmediato, a menudo antes de tener los resultados.', 'El recambio de plasma, los esteroides, caplacizumab y rituximab son tratamientos estándar de la forma adquirida.'],
  urgent=['Tiene plaquetas bajas y además confusión, dolor de cabeza fuerte, debilidad, dolor de pecho u orina oscura. Llame al 911 o vaya a emergencias.'],
  ask=['¿Cuál fue mi nivel de ADAMTS13?', '¿Cuáles son las señales de que vuelve?', '¿Con qué frecuencia revisarán mis conteos al salir del hospital?']))

topic('von-willebrand-disease', 'von Willebrand disease VWD bleeding disorder heavy periods nosebleeds desmopressin DDAVP enfermedad de von Willebrand trastorno de sangrado',
 [('NHLBI: Bleeding disorders, including von Willebrand disease', NHLBI + '/bleeding-disorders'), ('CDC: Von Willebrand disease', 'https://www.cdc.gov/von-willebrand/about/')],
 dict(title='Von Willebrand disease', lead='The most common inherited bleeding disorder, and often missed for years.',
  what=['Von Willebrand factor is a protein that helps platelets stick and form a clot. When it is low or does not work well, bleeding lasts longer.',
        'It affects men and women, but women often notice it first because of heavy periods. Many people do not know they have it.'],
  signs=['Frequent or long nosebleeds', 'Heavy or long menstrual periods', 'Easy bruising', 'Heavy bleeding after dental work, surgery or childbirth'],
  tests=['Von Willebrand factor antigen and activity', 'Factor VIII level', 'Tests may need to be repeated; stress, pregnancy and birth control pills can change results'],
  treat=['Desmopressin (DDAVP) for many people with type 1.', 'Von Willebrand factor concentrates for others.', 'Tranexamic acid and hormonal treatment for heavy periods.', 'A plan before any surgery or dental work.'],
  urgent=['You have bleeding that will not stop, or a head injury'],
  ask=['What type of von Willebrand disease do I have?', 'Should my family members be tested?', 'What is my plan for surgery, dental work or childbirth?']),
 dict(title='Enfermedad de von Willebrand', lead='El trastorno de sangrado heredado más común, que muchas veces pasa años sin detectarse.',
  what=['El factor de von Willebrand es una proteína que ayuda a que las plaquetas se peguen y formen un coágulo. Cuando está bajo o no funciona bien, el sangrado dura más.',
        'Afecta a hombres y mujeres, pero las mujeres suelen notarlo primero por reglas abundantes. Muchas personas no saben que lo tienen.'],
  signs=['Sangrados de nariz frecuentes o largos', 'Reglas abundantes o largas', 'Moretones con facilidad', 'Sangrado fuerte después del dentista, una cirugía o el parto'],
  tests=['Antígeno y actividad del factor de von Willebrand', 'Nivel de factor VIII', 'A veces hay que repetir las pruebas; el estrés, el embarazo y las pastillas anticonceptivas cambian los resultados'],
  treat=['Desmopresina (DDAVP) para muchas personas con el tipo 1.', 'Concentrados de factor de von Willebrand para otras.', 'Ácido tranexámico y tratamiento hormonal para las reglas abundantes.', 'Un plan antes de cualquier cirugía o trabajo dental.'],
  urgent=['Tiene un sangrado que no para o un golpe en la cabeza'],
  ask=['¿Qué tipo de enfermedad de von Willebrand tengo?', '¿Deben hacerse pruebas mis familiares?', '¿Cuál es mi plan para cirugía, dentista o parto?']))

topic('polycythemia-vera', 'polycythemia vera PV high hemoglobin high hematocrit JAK2 phlebotomy myeloproliferative neoplasm MPN policitemia vera hemoglobina alta',
 [('NCI: Chronic myeloproliferative neoplasms (PDQ)', 'https://www.cancer.gov/types/myeloproliferative/patient/chronic-treatment-pdq'), ('MedlinePlus: Polycythemia vera', 'https://medlineplus.gov/ency/article/000589.htm')],
 dict(title='Polycythemia vera', lead='A slow-growing blood cancer that makes too many red blood cells.',
  what=['Polycythemia vera (PV) is a myeloproliferative neoplasm: the bone marrow makes too many red cells, and often too many platelets and white cells. Thick blood raises the risk of blood clots.',
        'Almost everyone with PV has a change in the JAK2 gene. Many people live for decades with good care. Not every high hemoglobin is PV; smoking, sleep apnea and testosterone are common causes.'],
  signs=['Headaches, dizziness, blurry vision', 'Itching, especially after a warm shower', 'Red face, burning pain in hands or feet', 'Fullness on the upper left side of the belly (large spleen)', 'Blood clots'],
  tests=['CBC (high hemoglobin and hematocrit)', 'JAK2 mutation test', 'EPO level; sometimes a bone marrow biopsy'],
  treat=['Phlebotomy (removing blood) to keep the hematocrit below 45%.', 'Low-dose aspirin for most people.', 'Hydroxyurea, interferon or ruxolitinib for people at higher risk.'],
  urgent=['You have signs of a stroke, chest pain, or a swollen painful leg', 'You have sudden shortness of breath'],
  ask=['Is my risk low or high?', 'What hematocrit goal should we keep?', 'Should I take aspirin?']),
 dict(title='Policitemia vera', lead='Un cáncer de la sangre de crecimiento lento que produce demasiados glóbulos rojos.',
  what=['La policitemia vera (PV) es una neoplasia mieloproliferativa: la médula ósea produce demasiados glóbulos rojos y a menudo también plaquetas y glóbulos blancos. La sangre espesa aumenta el riesgo de coágulos.',
        'Casi todas las personas con PV tienen un cambio en el gen JAK2. Muchas viven décadas con un buen cuidado. No toda hemoglobina alta es PV; fumar, la apnea del sueño y la testosterona son causas comunes.'],
  signs=['Dolor de cabeza, mareo, vista borrosa', 'Picazón, sobre todo después de un baño caliente', 'Cara roja, ardor en manos o pies', 'Llenura en el lado izquierdo superior del abdomen (bazo grande)', 'Coágulos de sangre'],
  tests=['Biometría hemática (hemoglobina y hematocrito altos)', 'Prueba de mutación de JAK2', 'Nivel de EPO; a veces biopsia de médula ósea'],
  treat=['Flebotomía (sacar sangre) para mantener el hematocrito por debajo de 45%.', 'Aspirina en dosis baja para la mayoría.', 'Hidroxiurea, interferón o ruxolitinib para personas de mayor riesgo.'],
  urgent=['Tiene señales de derrame cerebral, dolor de pecho o una pierna hinchada y adolorida', 'Le falta el aire de repente'],
  ask=['¿Mi riesgo es bajo o alto?', '¿Qué meta de hematocrito debemos mantener?', '¿Debo tomar aspirina?']))

topic('essential-thrombocythemia', 'essential thrombocythemia ET high platelets thrombocytosis JAK2 CALR MPL myeloproliferative trombocitemia esencial plaquetas altas',
 [('NCI: Chronic myeloproliferative neoplasms (PDQ)', 'https://www.cancer.gov/types/myeloproliferative/patient/chronic-treatment-pdq'), ('MedlinePlus Genetics: Essential thrombocythemia', 'https://medlineplus.gov/genetics/condition/essential-thrombocythemia/')],
 dict(title='High platelets and essential thrombocythemia', lead='Most high platelet counts are a reaction. A few are a slow bone marrow disease.',
  what=['A high platelet count is most often <b>reactive</b>: caused by low iron, infection, inflammation, surgery or a missing spleen. It usually settles when the cause is treated.',
        'Essential thrombocythemia (ET) is a slow-growing myeloproliferative neoplasm in which the marrow makes too many platelets. It is linked to changes in the JAK2, CALR or MPL genes and can raise the risk of clots or, at very high counts, bleeding.'],
  signs=['Often none; found on a routine blood test', 'Headaches, dizziness, burning pain in hands or feet', 'Blood clots, or less often bleeding'],
  tests=['Repeat CBC and iron studies', 'JAK2, CALR and MPL gene tests', 'Sometimes a bone marrow biopsy'],
  treat=['Reactive high platelets: treat the cause.', 'ET: low-dose aspirin for many people; hydroxyurea, anagrelide or interferon for those at higher risk.'],
  urgent=['You have signs of a stroke or heart attack, or a swollen painful leg', 'You have bleeding that will not stop'],
  ask=['Is this reactive or ET?', 'Am I low or high risk for clots?', 'Should I take aspirin?']),
 dict(title='Plaquetas altas y trombocitemia esencial', lead='La mayoría de las plaquetas altas son una reacción. Unas pocas son una enfermedad lenta de la médula.',
  what=['Las plaquetas altas casi siempre son <b>reactivas</b>: por falta de hierro, infección, inflamación, cirugía o falta del bazo. Suelen bajar al tratar la causa.',
        'La trombocitemia esencial (TE) es una neoplasia mieloproliferativa de crecimiento lento en la que la médula produce demasiadas plaquetas. Está ligada a cambios en los genes JAK2, CALR o MPL y puede aumentar el riesgo de coágulos o, con conteos muy altos, de sangrado.'],
  signs=['A menudo ninguno; se encuentra en un análisis de rutina', 'Dolor de cabeza, mareo, ardor en manos o pies', 'Coágulos o, con menos frecuencia, sangrado'],
  tests=['Repetir la biometría hemática y estudios de hierro', 'Pruebas de los genes JAK2, CALR y MPL', 'A veces biopsia de médula ósea'],
  treat=['Plaquetas altas reactivas: tratar la causa.', 'TE: aspirina en dosis baja para muchas personas; hidroxiurea, anagrelida o interferón para las de mayor riesgo.'],
  urgent=['Tiene señales de derrame cerebral o infarto, o una pierna hinchada y adolorida', 'Tiene un sangrado que no para'],
  ask=['¿Esto es reactivo o TE?', '¿Mi riesgo de coágulos es bajo o alto?', '¿Debo tomar aspirina?']))

topic('myelofibrosis', 'myelofibrosis MF scarring bone marrow JAK inhibitor ruxolitinib fedratinib pacritinib momelotinib enlarged spleen mielofibrosis',
 [('NCI: Chronic myeloproliferative neoplasms (PDQ)', 'https://www.cancer.gov/types/myeloproliferative/patient/chronic-treatment-pdq'), ('MedlinePlus Genetics: Primary myelofibrosis', 'https://medlineplus.gov/genetics/condition/primary-myelofibrosis/')],
 dict(title='Myelofibrosis', lead='A bone marrow cancer that causes scarring, low blood counts and a large spleen.',
  what=['In myelofibrosis, scar tissue builds up in the bone marrow, so it cannot make blood normally. Blood is then made in the spleen and liver, which grow larger.',
        'It can start on its own (primary) or develop years after polycythemia vera or essential thrombocythemia. It is linked to JAK2, CALR or MPL gene changes.'],
  signs=['Tiredness from anemia', 'Feeling full quickly, pain under the left ribs (large spleen)', 'Night sweats, fever, weight loss', 'Bone pain, easy bruising'],
  tests=['CBC and blood smear', 'Bone marrow biopsy', 'Gene tests (JAK2, CALR, MPL and others) to estimate risk'],
  treat=['Some people only need monitoring at first.', 'JAK inhibitors (ruxolitinib, fedratinib, pacritinib, momelotinib) shrink the spleen and ease symptoms.', 'Treatments for anemia, and transfusions.', 'Stem cell transplant is the only cure and is considered for fit, higher-risk patients.'],
  urgent=['You have fever with low white counts, heavy bleeding, or sudden severe belly pain'],
  ask=['What is my risk score?', 'Am I a candidate for a stem cell transplant?', 'Which JAK inhibitor fits my blood counts?']),
 dict(title='Mielofibrosis', lead='Un cáncer de la médula ósea que causa cicatrices, conteos bajos y bazo grande.',
  what=['En la mielofibrosis se acumula tejido cicatricial en la médula ósea, y esta no puede producir sangre normalmente. Entonces la sangre se produce en el bazo y el hígado, que crecen.',
        'Puede empezar por sí sola (primaria) o aparecer años después de una policitemia vera o una trombocitemia esencial. Está ligada a cambios en los genes JAK2, CALR o MPL.'],
  signs=['Cansancio por anemia', 'Llenarse rápido al comer, dolor bajo las costillas izquierdas (bazo grande)', 'Sudores nocturnos, fiebre, pérdida de peso', 'Dolor de huesos, moretones fáciles'],
  tests=['Biometría hemática y frotis de sangre', 'Biopsia de médula ósea', 'Pruebas genéticas (JAK2, CALR, MPL y otras) para estimar el riesgo'],
  treat=['Algunas personas al principio solo necesitan vigilancia.', 'Los inhibidores de JAK (ruxolitinib, fedratinib, pacritinib, momelotinib) reducen el bazo y alivian síntomas.', 'Tratamientos para la anemia y transfusiones.', 'El trasplante de células madre es la única cura y se considera en pacientes de mayor riesgo que están en condiciones.'],
  urgent=['Tiene fiebre con glóbulos blancos bajos, sangrado fuerte o dolor de abdomen fuerte y repentino'],
  ask=['¿Cuál es mi puntaje de riesgo?', '¿Soy candidato a trasplante de células madre?', '¿Qué inhibidor de JAK va con mis conteos?']))

topic('mgus', 'MGUS monoclonal gammopathy of undetermined significance M protein M-spike SPEP free light chains smoldering myeloma gammapatia monoclonal',
 [('NCI: Plasma cell neoplasms (PDQ)', 'https://www.cancer.gov/types/myeloma/patient/myeloma-treatment-pdq'), ('NCI Dictionary: Monoclonal gammopathy of undetermined significance', 'https://www.cancer.gov/publications/dictionaries/cancer-terms/def/monoclonal-gammopathy-of-undetermined-significance')],
 dict(title='MGUS', lead='A common, usually harmless blood finding that needs follow-up, not treatment.',
  what=['MGUS (monoclonal gammopathy of undetermined significance) means a small amount of an abnormal protein, called an M protein, is found in the blood. It is made by a small group of plasma cells.',
        'It is common after age 50, causes no symptoms and is not cancer. About 1 in 100 people with MGUS each year go on to develop multiple myeloma or a related disease, so it is checked over time.'],
  signs=['Usually none; found while testing for something else'],
  tests=['Serum protein electrophoresis (SPEP) and immunofixation', 'Serum free light chains', 'CBC, calcium and kidney tests; sometimes a bone marrow biopsy or bone imaging'],
  treat=['No treatment is needed. Blood tests are repeated, usually at 6 months and then every 1 to 3 years if stable, depending on risk.'],
  urgent=['You have new bone pain, a broken bone with little injury, or new numbness'],
  ask=['Is my MGUS low or higher risk?', 'How often should I be checked?', 'Which symptoms should I report between visits?']),
 dict(title='MGUS (gammapatía monoclonal)', lead='Un hallazgo común en la sangre, casi siempre inofensivo, que necesita seguimiento y no tratamiento.',
  what=['MGUS (gammapatía monoclonal de significado incierto) quiere decir que hay una pequeña cantidad de una proteína anormal, llamada proteína M, en la sangre. La produce un pequeño grupo de células plasmáticas.',
        'Es común después de los 50 años, no da síntomas y no es cáncer. Cada año, alrededor de 1 de cada 100 personas con MGUS desarrolla mieloma múltiple o una enfermedad parecida, por eso se revisa con el tiempo.'],
  signs=['Por lo general ninguno; se encuentra al buscar otra cosa'],
  tests=['Electroforesis de proteínas en suero (SPEP) e inmunofijación', 'Cadenas ligeras libres en suero', 'Biometría hemática, calcio y pruebas de riñón; a veces biopsia de médula ósea o estudios de huesos'],
  treat=['No necesita tratamiento. Se repiten los análisis, por lo general a los 6 meses y luego cada 1 a 3 años si está estable, según el riesgo.'],
  urgent=['Tiene dolor de huesos nuevo, una fractura con un golpe pequeño o adormecimiento nuevo'],
  ask=['¿Mi MGUS es de riesgo bajo o más alto?', '¿Cada cuánto debo revisarme?', '¿Qué síntomas debo avisar entre visitas?']))

topic('neutropenia', 'neutropenia low white blood cell count low WBC ANC absolute neutrophil count febrile neutropenia fever during chemo neutropenia glóbulos blancos bajos fiebre quimioterapia defensas bajas low white cells',
 [('CDC: Preventing infections in cancer patients', 'https://www.cdc.gov/cancer-preventing-infections/'), ('NCI: Infection and neutropenia', 'https://www.cancer.gov/about-cancer/treatment/side-effects/infection')],
 dict(title='Low white count (neutropenia)', lead='Why a low neutrophil count matters, and why fever during chemotherapy is an emergency.',
  what=['Neutrophils are white blood cells that fight bacteria. Neutropenia means the absolute neutrophil count (ANC) is low, usually under 1,500; under 500 is severe.',
        'Common causes are chemotherapy, some other medicines, infections, vitamin deficiencies, autoimmune disease and bone marrow diseases. Some healthy people, especially of African or Middle Eastern ancestry, naturally run lower counts (Duffy-null associated neutrophil count), which is not dangerous.'],
  signs=['Low counts cause no symptoms by themselves', 'Infections: fever, chills, sore throat, cough, burning with urination, a red or painful skin area'],
  tests=['CBC with differential (ANC)', 'Repeat counts over time; sometimes B12, copper and other tests, or a bone marrow biopsy'],
  treat=['Treat the cause. During chemotherapy, growth factor shots (filgrastim, pegfilgrastim) may be given.', 'Wash hands often and avoid people who are sick.'],
  urgent=['You are on chemotherapy and have a temperature of 100.4°F (38°C) or higher. Call your cancer team right away or go to the emergency room; do not wait until morning.'],
  ask=['What is my ANC today?', 'When will my counts be lowest after chemo?', 'Who do I call for a fever at night or on weekends?']),
 dict(title='Glóbulos blancos bajos (neutropenia)', lead='Por qué importa tener pocos neutrófilos, y por qué la fiebre durante la quimioterapia es una emergencia.',
  what=['Los neutrófilos son glóbulos blancos que combaten las bacterias. Neutropenia quiere decir que el conteo absoluto de neutrófilos (ANC) está bajo, por lo general menos de 1,500; menos de 500 es grave.',
        'Las causas comunes son la quimioterapia, otros medicamentos, infecciones, falta de vitaminas, enfermedades autoinmunes y enfermedades de la médula ósea. Algunas personas sanas, sobre todo de ascendencia africana o del Medio Oriente, tienen conteos naturalmente más bajos (asociados al genotipo Duffy nulo), lo cual no es peligroso.'],
  signs=['Un conteo bajo por sí solo no da síntomas', 'Infecciones: fiebre, escalofríos, dolor de garganta, tos, ardor al orinar, una zona de la piel roja o adolorida'],
  tests=['Biometría hemática con diferencial (ANC)', 'Repetir los conteos con el tiempo; a veces B12, cobre y otras pruebas, o biopsia de médula ósea'],
  treat=['Tratar la causa. Durante la quimioterapia pueden darse inyecciones de factores de crecimiento (filgrastim, pegfilgrastim).', 'Lávese las manos con frecuencia y evite a personas enfermas.'],
  urgent=['Está en quimioterapia y tiene una temperatura de 100.4°F (38°C) o más. Llame de inmediato a su equipo de cáncer o vaya a emergencias; no espere hasta la mañana.'],
  ask=['¿Cuál es mi ANC hoy?', '¿Cuándo estarán más bajos mis conteos después de la quimio?', '¿A quién llamo si tengo fiebre de noche o en fin de semana?']))

topic('high-white-blood-cell-count', 'high white blood cell count leukocytosis high WBC lymphocytosis neutrophilia steroids smoking leukemia glóbulos blancos altos leucocitosis high white cells',
 [('MedlinePlus: WBC count', 'https://medlineplus.gov/lab-tests/white-blood-count-wbc/'), ('NCI: Chronic lymphocytic leukemia (PDQ)', 'https://www.cancer.gov/types/leukemia/patient/cll-treatment-pdq')],
 dict(title='High white blood cell count', lead='Usually a sign the body is reacting to something. Occasionally a sign of a blood cancer.',
  what=['A normal white blood cell count (WBC) is about 4,000 to 11,000. A higher count is called leukocytosis.',
        'The most common causes are infection, inflammation, stress, smoking, obesity, pregnancy and steroid medicines such as prednisone. Less often, a high count comes from a blood cancer such as chronic lymphocytic leukemia (CLL), chronic myeloid leukemia (CML) or acute leukemia.'],
  signs=['Depends on the cause', 'Warning signs of a blood problem: fevers, night sweats, weight loss, swollen lymph nodes, easy bruising'],
  tests=['CBC with differential (which white cells are high)', 'Blood smear reviewed by a specialist', 'Flow cytometry or BCR-ABL testing if a leukemia is suspected'],
  treat=['Treat the cause. A mildly high count with an obvious reason often only needs a repeat test.'],
  urgent=['Your WBC is very high and you have confusion, shortness of breath, bleeding or fever'],
  ask=['Which type of white cell is high?', 'Could my medicines or smoking explain it?', 'Do I need a hematology visit or a repeat test?']),
 dict(title='Glóbulos blancos altos', lead='Por lo general es señal de que el cuerpo está reaccionando a algo. A veces es señal de un cáncer de la sangre.',
  what=['Un conteo normal de glóbulos blancos (WBC) es de unos 4,000 a 11,000. Un conteo más alto se llama leucocitosis.',
        'Las causas más comunes son infecciones, inflamación, estrés, fumar, obesidad, embarazo y esteroides como la prednisona. Con menos frecuencia, un conteo alto viene de un cáncer de la sangre como la leucemia linfocítica crónica (LLC), la leucemia mieloide crónica (LMC) o una leucemia aguda.'],
  signs=['Dependen de la causa', 'Señales de alerta de un problema de la sangre: fiebres, sudores nocturnos, pérdida de peso, ganglios inflamados, moretones fáciles'],
  tests=['Biometría hemática con diferencial (qué glóbulos blancos están altos)', 'Frotis de sangre revisado por un especialista', 'Citometría de flujo o prueba de BCR-ABL si se sospecha una leucemia'],
  treat=['Tratar la causa. Un conteo un poco alto con una razón clara a menudo solo necesita repetir el análisis.'],
  urgent=['Su WBC está muy alto y tiene confusión, falta de aire, sangrado o fiebre'],
  ask=['¿Qué tipo de glóbulo blanco está alto?', '¿Mis medicinas o el cigarro podrían explicarlo?', '¿Necesito ver a un hematólogo o repetir el análisis?']))


import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clinic_topics import add as _add_clinic
_add_clinic(topic)

GROUPS = [
 (('Cancers I see every day', 'Cánceres que veo todos los días'), ['breast-cancer', 'colon-cancer', 'lung-cancer']),
 (('Blood cancers and related conditions', 'Cánceres de la sangre y condiciones relacionadas'), ['mds', 'mgus', 'multiple-myeloma', 'cll', 'cml', 'all', 'myelofibrosis', 'polycythemia-vera', 'essential-thrombocythemia']),
 (('Anemia and blood counts', 'Anemia y conteos de la sangre'), ['anemia', 'iron-deficiency-anemia', 'vitamin-b12-deficiency', 'hemolytic-anemia', 'neutropenia', 'high-white-blood-cell-count', 'enlarged-spleen']),
 (('Bleeding and clotting', 'Sangrado y coágulos'), ['low-platelets-itp', 'ttp', 'von-willebrand-disease']),
]
# Section anchors on the hub pages (the homepage Leukemia shortcut opens #blood-cancers).
GROUP_IDS = ['cancers', 'blood-cancers', 'anemia-and-counts', 'bleeding-and-clotting']
assert sorted(x for _, g in GROUPS for x in g) == sorted(t[0] for t in T)

# Spanish pages: one trusted page to read next in Spanish (all URLs checked December 10, 2026).
MP_ES = 'https://medlineplus.gov/spanish/'
ES_MORE = {
 'breast-cancer': ('MedlinePlus en español: Cáncer de mama', MP_ES + 'breastcancer.html'),
 'colon-cancer': ('MedlinePlus en español: Cáncer del colon y del recto', MP_ES + 'colorectalcancer.html'),
 'lung-cancer': ('MedlinePlus en español: Cáncer de pulmón', MP_ES + 'lungcancer.html'),
 'mds': ('MedlinePlus en español: Síndrome mielodisplásico', MP_ES + 'myelodysplasticsyndromes.html'),
 'mgus': ('Diccionario del NCI: Gammapatía monoclonal de significado incierto', 'https://www.cancer.gov/espanol/publicaciones/diccionarios/diccionario-cancer/def/gammapatia-monoclonal-de-significado-incierto'),
 'multiple-myeloma': ('MedlinePlus en español: Mieloma múltiple', MP_ES + 'multiplemyeloma.html'),
 'cll': ('MedlinePlus en español: Leucemia linfocítica crónica', MP_ES + 'chroniclymphocyticleukemia.html'),
 'cml': ('MedlinePlus en español: Leucemia mielógena crónica', MP_ES + 'chronicmyeloidleukemia.html'),
 'all': ('MedlinePlus en español: Leucemia linfocítica aguda', MP_ES + 'acutelymphocyticleukemia.html'),
 'myelofibrosis': ('MedlinePlus en español: Mielofibrosis', MP_ES + 'ency/article/000531.htm'),
 'polycythemia-vera': ('MedlinePlus en español: Policitemia vera', MP_ES + 'ency/article/000589.htm'),
 'essential-thrombocythemia': ('MedlinePlus en español: Trombocitemia esencial', MP_ES + 'ency/article/000543.htm'),
 'anemia': ('MedlinePlus en español: Anemia', MP_ES + 'anemia.html'),
 'iron-deficiency-anemia': ('MedlinePlus en español: Anemia ferropénica', MP_ES + 'ency/article/000584.htm'),
 'vitamin-b12-deficiency': ('MedlinePlus en español: Anemia por deficiencia de vitamina B12', MP_ES + 'ency/article/000574.htm'),
 'hemolytic-anemia': ('MedlinePlus en español: Anemia hemolítica', MP_ES + 'ency/article/000571.htm'),
 'neutropenia': ('Instituto Nacional del Cáncer: Infección y neutropenia', 'https://www.cancer.gov/espanol/cancer/tratamiento/efectos-secundarios/infecciones'),
 'high-white-blood-cell-count': ('MedlinePlus en español: Conteo de glóbulos blancos', MP_ES + 'pruebas-de-laboratorio/conteo-de-globulos-blancos/'),
 'enlarged-spleen': ('MedlinePlus en español: Esplenomegalia (bazo agrandado)', MP_ES + 'ency/article/003276.htm'),
 'low-platelets-itp': ('MedlinePlus en español: Púrpura trombocitopénica inmune (PTI)', MP_ES + 'ency/article/000535.htm'),
 'ttp': ('MedlinePlus en español: Púrpura trombocitopénica trombótica', MP_ES + 'ency/article/000552.htm'),
 'von-willebrand-disease': ('MedlinePlus en español: Enfermedad de von Willebrand', MP_ES + 'ency/article/000544.htm'),
}
assert sorted(ES_MORE) == sorted(t[0] for t in T)

def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

def shell(L, file, other_file, title, desc, h1, lead, body, page_type='MedicalWebPage'):
    s = L10N[L]; url = f'{SITE}/{file}'
    ld = json.dumps({'@context': 'https://schema.org', '@type': page_type, 'name': h1, 'description': desc, 'url': url, 'inLanguage': L,
                     'author': {'@type': 'Person', 'name': 'Alex Ehsan', 'honorificSuffix': 'MD, PhD, FACP'}}, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="{L}">
<head>
{GA}
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(title)}</title><meta name="description" content="{H.escape(desc)}"><link rel="canonical" href="{url}">
<link rel="alternate" hreflang="{L}" href="{url}"><link rel="alternate" hreflang="{'es' if L == 'en' else 'en'}" href="{SITE}/{other_file}"><link rel="alternate" hreflang="x-default" href="{url if L == 'en' else SITE + '/' + other_file}">
<meta name="theme-color" content="#9b1c31"><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="favicon.svg">
<meta property="og:title" content="{H.escape(title)}"><meta property="og:description" content="{H.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/share-card.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:type" content="article"><meta property="og:site_name" content="Dr. Alex Ehsan, MD, PhD"><meta property="og:locale" content="{'es_US' if L == 'es' else 'en_US'}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@DrAlexEhsan">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:opsz,wght@12..96,600..800&display=swap">
<link rel="stylesheet" href="home.css">{CSS}
</head>
<body>
<a class="skip" href="#main">{s['skip']}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{s['home']}"><span class="mark" aria-hidden="true">AE</span><span><b>Dr. Alex Ehsan</b><small>{s['back']}</small></span></a>
<a class="lang-m" style="display:inline-flex" href="{other_file}">{s['other']}</a>
</div></header>
<main id="main"><section class="p-hero"><div class="wrap"><h1>{h1}</h1><p>{lead}</p></div></section>
<section class="sec" style="padding-top:28px"><div class="wrap p-body">{body}</div></section></main>
<footer class="foot"><div class="wrap"><p class="legal" style="border:0;margin:0;padding:0">{s['legal']}</p></div></footer>
</body></html>'''

def fname(slug, L): return f'{slug}.html' if L == 'en' else f'{slug}-es.html'

index_entries = []
for L in ('en', 'es'):
    s = L10N[L]; cards = []
    for slug, terms, sources, en, es in T:
        t = en if L == 'en' else es
        f, of = fname(slug, L), fname(slug, 'es' if L == 'en' else 'en')
        body = (f'<h2>{s["what"]}</h2>' + ''.join(f'<p>{p}</p>' for p in t['what']) +
                f'<h2>{s["signs"]}</h2>' + ul(t['signs']) + f'<h2>{s["tests"]}</h2>' + ul(t['tests']) +
                f'<h2>{s["treat"]}</h2>' + ul(t['treat']) +
                f'<div class="urgent"><h2 style="margin-top:4px">{s["urgent"]}</h2>' + ul(t['urgent']) + '</div>' +
                f'<h2>{s["ask"]}</h2>' + ul(t['ask']) +
                (f'<h2>Más información en español</h2><ul class="src"><li><a href="{ES_MORE[slug][1]}" target="_blank" rel="noopener">{H.escape(ES_MORE[slug][0])}</a></li></ul>' if L == 'es' else '') +
                f'<h2>{s["src"]}</h2><ul class="src">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{H.escape(n)}</a></li>' for n, u in sources) + '</ul>' +
                f'<p class="note">{s["review"]}</p>' +
                f'<p><a href="{s["hub"]}">← {s["hub_label"]}</a> · <a href="{s["lib_url"]}">{s["lib"]}</a></p>')
        title = f'{t["title"]} | Dr. Alex Ehsan, MD, PhD'
        (D / f).write_text(shell(L, f, of, title, t['lead'], t['title'], t['lead'], body), encoding='utf-8')
        cards.append((slug, f'<li><a href="{f}"><strong>{t["title"]}</strong><span>{t["lead"]}</span></a></li>'))
        index_entries.append({'title': t['title'], 'url': f, 'language': 'English' if L == 'en' else 'Spanish', 'terms': t['title'] + ' ' + terms, 'kind': 'original'})
    hub, ohub = s['hub'], L10N['es' if L == 'en' else 'en']['hub']
    extra = ('<h2>' + s['more'] + '</h2><ul class="tgrid">' +
             ''.join(f'<li><a href="{u}"><strong>{n}</strong></a></li>' for u, n in (
                 [('aml-guide.html', 'Acute myeloid leukemia (AML)'), ('https://medlineplus.gov/leukemia.html', 'Leukemia (MedlinePlus)'), ('https://medlineplus.gov/lymphoma.html', 'Lymphoma (MedlinePlus)'), ('patient-guides.html?lang=en', 'Another diagnosis? Search all guides, A to Z')] if L == 'en' else
                 [('aml-guide-es.html', 'Leucemia mieloide aguda (LMA)'), ('https://medlineplus.gov/spanish/leukemia.html', 'Leucemia (MedlinePlus en español)'), ('https://medlineplus.gov/spanish/lymphoma.html', 'Linfoma (MedlinePlus en español)'), ('patient-guides.html?lang=es', '¿Otro diagnóstico? Buscar todas las guías, de la A a la Z')])) + '</ul>')
    cd = dict(cards)
    body = ''.join(f'<h2 id="{gid}">{names[0 if L == "en" else 1]}</h2><ul class="tgrid">' + ''.join(cd[x] for x in g) + '</ul>' for gid, (names, g) in zip(GROUP_IDS, GROUPS)) + extra + f'<p class="note">{s["review"].replace("listed on this page", "listed on each topic page").replace("que aparecen en esta página", "que aparecen en la página de cada tema")}</p>'
    (D / hub).write_text(shell(L, hub, ohub, s['hub_title'], s['hub_lead'], s['hub_h1'], s['hub_lead'], body, 'CollectionPage'), encoding='utf-8')
    index_entries.append({'title': s['hub_h1'], 'url': hub, 'language': 'English' if L == 'en' else 'Spanish', 'terms': 'blood disorders hematology anemia platelets clotting bleeding sangre hematologia', 'kind': 'original'})

# His other original pages, so the search box finds them too (Dec 15, 2026). Keywords only name what each page covers.
OTHER_PAGES = [
    ('aml-guide', 'AML (acute myeloid leukemia)', 'LMA (leucemia mieloide aguda)', 'AML acute myeloid leukemia myelogenous blasts APL promyelocytic MRD bone marrow LMA leucemia mieloide aguda mielogena LPA promielocitica'),
    ('cancer-visit-guide', 'Prepare for your cancer visit', 'Prepare su consulta de cáncer', 'cancer visit appointment questions to ask checklist oncologist new diagnosis cita consulta preguntas lista oncologo diagnostico nuevo first visit doctor primera visita medico'),
    ('second-opinion', 'Getting a second opinion', 'Cómo pedir una segunda opinión', 'second opinion segunda opinion another doctor otro medico otro doctor'),
    ('help-with-costs', 'Help with costs, rides and medicines', 'Ayuda con costos, transporte y medicamentos', 'help cost costs money bills copay co-pay insurance Medi-Cal Covered California BenefitsCal ride rides to appointment transportation food housing 211 support ayuda costo costos dinero cuentas copago seguro medico Medical transporte cita comida vivienda apoyo pagar'),
    ('cdh1-guide', 'CDH1 and your next conversation', 'CDH1 y su próxima conversación', 'CDH1 genetic genetics gene result inherited hereditary genetica genetico gen resultado hereditario'),
    ('health-guides', 'Health explainers: diabetes, blood pressure, concussion, depression', 'Temas de salud: diabetes, presión alta, conmoción, depresión', 'health explainers type 2 diabetes sugar high blood pressure hypertension concussion depression biomarkers ER PR HER2 salud azucar presion arterial alta hipertension conmocion cerebral golpe en la cabeza depresion biomarcadores'),
    ('genetics', 'Genes and genetic variants', 'Genes y pruebas genéticas', 'genes genetics genetic testing variants VUS BRCA BRCA1 BRCA2 Lynch hereditary inherited cancer gene directory genetica geneticas prueba pruebas resultado variante mutacion significado incierto hereditario heredado cancer gen examen genetico'),
    ('side-effects', 'Side effects of cancer treatment', 'Efectos secundarios del tratamiento del cáncer', 'side effect effects chemo chemotherapy immunotherapy radiation nausea vomiting throwing up diarrhea constipation mouth sores dry mouth appetite weight loss tired tiredness fatigue sleep insomnia pain memory chemo brain numbness tingling neuropathy hair loss alopecia skin rash nails swelling edema lymphedema infection fever bruising bleeding urinary bladder fertility sexual efecto efectos secundario secundarios quimio quimioterapia inmunoterapia radiacion nauseas vomitos diarrea estrenimiento llagas en la boca seca apetito peso cansancio fatiga dormir insomnio dolor memoria adormecimiento entumecimiento hormigueo neuropatia caida del cabello pelo piel sarpullido unas hinchazon linfedema infeccion fiebre moretones sangrado orina vejiga fertilidad sexual'),
    ('scans', 'Understand my scan: PET, CT, MRI and more', 'Entender mi estudio: PET, TC, resonancia y más', 'scan scans imaging PET PET/CT PET scan CT CAT scan MRI bone scan ultrasound mammogram mammography radiology report results stage staging pathology biopsy report estudio estudios imagen imagenes tomografia escaneo resonancia magnetica gammagrafia ultrasonido ecografia mamografia informe reporte resultados radiologia etapa estadificacion patologia biopsia'),
    ('books', 'Books by Dr. Ehsan', 'Libros del Dr. Ehsan', 'book books libro libros kids children ninos infantil cookbook recipes recetas fatty liver higado graso kitchen cocina Amazon Kindle'),
]
for base, en_t, es_t, terms in OTHER_PAGES:
    for f, title, lang in ((base + '.html', en_t, 'English'), (base + '-es.html', es_t, 'Spanish')):
        index_entries.append({'title': title, 'url': f, 'language': lang, 'terms': title + ' ' + terms, 'kind': 'original'})

# 'More' list: myeloma and general anemia were dropped (Dec 6, 2026); his own multiple-myeloma and anemia pages are listed above.
# Search: put original pages first; replace any earlier copies of these entries.
ip = D / 'patient-guide-index.json'
idx = [g for g in json.loads(ip.read_text()) if g.get('kind') != 'original']
ip.write_text(json.dumps(index_entries + idx, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')

# Sitemap
sp = D / 'pages-sitemap.xml'; sm = sp.read_text()
for e in index_entries:
    loc = f'<loc>{SITE}/{e["url"]}</loc>'
    if loc not in sm: sm = sm.replace('</urlset>', f'<url>{loc}</url></urlset>')
sp.write_text(sm)
print(f'Built {len(T)} topics x 2 languages + 2 hub pages; {len(index_entries)} search entries')
