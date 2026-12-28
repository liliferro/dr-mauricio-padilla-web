#!/usr/bin/env python3
"""Generate the static multipage site for Dr. Mauricio Padilla."""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://drmauriciopadilla.com"
PHYSICIAN_ID = ORIGIN + "/#physician"
CLINIC_ID = ORIGIN + "/#clinic"
WEBSITE_ID = ORIGIN + "/#website"

FAQS = [
    (
        "¿Cuánto cuesta una cirugía?",
        "Depende del plan: qué se hace, cuánto dura y en qué hospital. Por eso el costo se entrega por escrito después de la valoración, desglosado. [Rango orientativo por definir con el doctor].",
    ),
    (
        "¿Cuánto dura la recuperación?",
        "Cambia según la cirugía y tu cuerpo. Cada página de procedimiento explica las etapas; tu plan trae un calendario propio. [Tiempos por validar con el doctor].",
    ),
    (
        "¿Puedo viajar para operarme?",
        "Sí. La primera valoración puede ser por videoconsulta y se planea cuántos días necesitas quedarte en la ciudad. [Días mínimos por validar].",
    ),
    (
        "¿Y si no soy candidata?",
        "Te lo digo en la valoración, con la razón y con lo que sí tendría sentido hacer, si es que hay algo.",
    ),
]

PROCS = [
    ("blefaroplastia", "Blefaroplastia", "/blefaroplastia-cdmx/"),
    ("cirugia-mamaria", "Cirugía mamaria", "/cirugia-mamaria-cdmx/"),
    ("lipo-360", "Lipo 360 y LipoHD", "/lipo-360-cdmx/"),
    ("abdominoplastia", "Abdominoplastia", "/abdominoplastia-cdmx/"),
    ("mommy-makeover", "Mommy makeover", "/mommy-makeover-cdmx/"),
    ("revision", "Cirugía de revisión", "/cirugia-de-revision-cdmx/"),
    ("inyectables", "Inyectables", "/inyectables-cdmx/"),
]

TL_DEFAULT = [
    ("Primeros días", "Reposo, faja y ayuda en casa. Es la etapa más incómoda. [Días por validar]"),
    ("Primeras semanas", "Vuelves poco a poco a tu rutina. Hay inflamación y moretones. [Semanas por validar]"),
    ("Primeros meses", "La inflamación cede y el contorno se define. Regreso gradual al ejercicio. [Meses por validar]"),
    ("Resultado final", "Se valora cuando el tejido ya se asentó. [Tiempo por validar]"),
]

DATA = {
    "blefaroplastia": {
        "name": "Blefaro<em>plastia</em>",
        "plain": "Blefaroplastia",
        "line": "Párpados superiores, inferiores o ambos: menos bolsas y una mirada descansada, sin cambiar tu expresión.",
        "f": "parpados",
        "eye": "Cirugía de párpados en CDMX",
        "si": [
            "El párpado superior tiene piel de más que pesa o cansa la mirada.",
            "Hay bolsas en el párpado inferior que no ceden con descanso.",
            "Buscas verte descansada, no distinta.",
        ],
        "no": [
            "Tienes ojo seco importante o un problema ocular sin controlar.",
            "Esperas borrar todas las arrugas o las ojeras por pigmento.",
            "Tienes una condición médica sin controlar.",
        ],
        "con": [
            "Habrá moretones e inflamación visibles las primeras semanas.",
            "Puede haber ojo seco o lagrimeo por un tiempo.",
            "Deja una cicatriz en el pliegue del párpado: fina, pero existe.",
            "No levanta las cejas ni quita las líneas de expresión.",
            "El resultado final tarda meses en asentarse.",
        ],
        "risk": [
            "Asimetría",
            "Ojo seco",
            "Dificultad temporal para cerrar el párpado",
            "Cambios en la posición del párpado",
            "Problemas de cicatrización",
            "Riesgos de la anestesia",
        ],
        "q": [
            "¿Necesito párpado superior, inferior o ambos?",
            "¿Dónde quedan las cicatrices?",
            "¿Con cuánta anticipación a un evento debo operarme?",
        ],
        "tl": [
            ("Primeros días", "Compresas frías, cabeza elevada y descanso visual. [Días por validar]"),
            ("Primeras semanas", "Los moretones y la inflamación van bajando; se retiran puntos. [Semanas por validar]"),
            ("Primeros meses", "La cicatriz se afina y la mirada se asienta. [Meses por validar]"),
            ("Resultado final", "Se valora cuando el tejido ya se asentó. [Tiempo por validar]"),
        ],
    },
    "cirugia-mamaria": {
        "name": "Cirugía <em>mamaria</em>",
        "plain": "Cirugía mamaria",
        "line": "Aumento, reducción y simetría, decididos según tu proporción.",
        "f": "mama",
        "eye": "Aumento, reducción y corrección mamaria en CDMX",
        "si": [
            "El volumen o la forma no corresponden a tu proporción.",
            "Buscas una reducción por peso o por molestia.",
            "Tienes una expectativa realista de tamaño.",
        ],
        "no": [
            "Estás embarazada, lactando o lo harás pronto.",
            "Esperas que la cirugía resuelva algo que no es físico.",
            "Buscas un tamaño que tu cuerpo no puede sostener bien.",
        ],
        "con": [
            "Los implantes no son para toda la vida: pueden requerir recambio.",
            "Hay cicatrices; su ubicación depende de la técnica.",
            "La sensibilidad de areola y pezón puede cambiar.",
            "Una reducción puede afectar la lactancia.",
            "El mismo volumen no se ve igual en todos los cuerpos.",
        ],
        "risk": [
            "Contractura capsular",
            "Asimetría",
            "Cambios de sensibilidad",
            "Problemas de cicatrización",
            "Riesgos de la anestesia",
        ],
        "q": [
            "¿Qué volumen corresponde a mi estructura?",
            "¿Dónde quedarían mis cicatrices?",
            "¿Cada cuánto debo revisar mis implantes?",
        ],
    },
    "lipo-360": {
        "name": "Lipo 360 y <em>LipoHD</em>",
        "plain": "Lipo 360 y LipoHD",
        "line": "Contorno completo del torso, diseñado por proporción y no por zonas.",
        "f": "contorno",
        "eye": "Liposucción en CDMX",
        "si": [
            "Tu peso es estable y hay grasa localizada que no cede.",
            "Tu piel tiene buena calidad y capacidad de retraerse.",
            "Buscas contorno y definición, no un número en la báscula.",
        ],
        "no": [
            "Buscas bajar de peso.",
            "Hay flacidez marcada: puede hacer falta otro procedimiento.",
            "Hoy no puedes cumplir con la recuperación.",
            "Tienes una condición médica sin controlar.",
        ],
        "con": [
            "Usarás faja durante semanas.",
            "La inflamación tarda meses: el resultado final no se ve pronto.",
            "Habrá moretones y zonas con sensibilidad alterada por un tiempo.",
            "Si subes de peso, el resultado cambia.",
        ],
        "risk": [
            "Irregularidades del contorno",
            "Asimetría",
            "Acumulación de líquido",
            "Cambios de sensibilidad",
            "Trombosis",
            "Riesgos de la anestesia",
        ],
        "q": [
            "¿Mi piel va a retraerse bien o necesito algo más?",
            "¿Qué tecnología usarías en mi caso y por qué?",
            "¿Cuándo puedo volver a entrenar?",
        ],
    },
    "abdominoplastia": {
        "name": "Abdomino<em>plastia</em>",
        "plain": "Abdominoplastia",
        "line": "Para cuando la piel y la pared abdominal ya no responden al ejercicio.",
        "f": "abdomen",
        "eye": "Abdominoplastia en CDMX",
        "si": [
            "Hay exceso de piel o separación muscular tras un embarazo o una pérdida de peso.",
            "Tu peso es estable.",
            "No planeas otro embarazo.",
        ],
        "no": [
            "Planeas embarazarte.",
            "Fumas y no puedes suspenderlo.",
            "Lo que te molesta es solo grasa: quizá baste una lipo.",
        ],
        "con": [
            "Deja una cicatriz larga y permanente en la parte baja del abdomen.",
            "La recuperación es más larga que la de una lipo.",
            "Los primeros días no podrás erguirte del todo.",
            "Puede requerir drenajes.",
        ],
        "risk": [
            "Problemas de cicatrización",
            "Acumulación de líquido",
            "Cambios de sensibilidad en la piel",
            "Trombosis",
            "Riesgos de la anestesia",
        ],
        "q": [
            "¿Dónde quedará exactamente mi cicatriz?",
            "¿Necesito reparar la pared abdominal?",
            "¿Cuántos días necesito ayuda en casa?",
        ],
    },
    "mommy-makeover": {
        "name": "Mommy <em>makeover</em>",
        "plain": "Mommy makeover",
        "line": "Abdomen, pecho y contorno en un solo plan, con una sola recuperación.",
        "f": "mommy",
        "eye": "Cirugía combinada después de la maternidad",
        "si": [
            "Ya terminaste tu etapa de embarazos y lactancia.",
            "Quieres resolver varias cosas con un plan único.",
            "Tienes quien te apoye las primeras semanas.",
        ],
        "no": [
            "Planeas otro embarazo.",
            "No tendrás ayuda en casa durante la recuperación.",
            "Tu salud no permite una cirugía combinada: se puede hacer en etapas.",
        ],
        "con": [
            "Es más de una cirugía a la vez: la recuperación exige más.",
            "Necesitarás ayuda real con la casa y los hijos.",
            "Habrá más de una cicatriz.",
            "A veces lo más seguro es dividirlo en dos tiempos.",
        ],
        "risk": [
            "Los de cada cirugía que se combina",
            "Mayor tiempo en quirófano",
            "Trombosis",
            "Riesgos de la anestesia",
        ],
        "q": [
            "¿Conviene hacerlo todo junto o en dos tiempos?",
            "¿Cuántos días sin cargar a mis hijos?",
            "¿Qué dejo organizado antes de operarme?",
        ],
    },
    "revision": {
        "name": "Cirugía de <em>revisión</em>",
        "plain": "Cirugía de revisión",
        "line": "Una segunda opinión honesta sobre una cirugía que no quedó como esperabas.",
        "f": "revision",
        "eye": "Segunda opinión en CDMX",
        "si": [
            "Hay una irregularidad o asimetría que te incomoda.",
            "Ya pasó tiempo suficiente desde tu cirugía anterior.",
            "Quieres un diagnóstico claro antes que una promesa.",
        ],
        "no": [
            "Tu cirugía fue hace poco: los tejidos todavía cambian.",
            "Esperas un resultado perfecto.",
            "Buscas que alguien juzgue a tu cirujano anterior.",
        ],
        "con": [
            "El tejido ya operado es menos predecible.",
            "No todo se puede corregir.",
            "Puede requerir más de un tiempo quirúrgico.",
            "A veces la recomendación es no volver a operar.",
        ],
        "risk": [
            "Irregularidades por cicatriz interna",
            "Asimetría residual",
            "Problemas de cicatrización",
            "Riesgos de la anestesia",
        ],
        "q": [
            "¿Qué pasó en mi cirugía anterior?",
            "¿Qué parte sí se puede mejorar y cuál no?",
            "¿Cuánto debo esperar antes de reoperar?",
        ],
    },
    "inyectables": {
        "name": "Inyec<em>tables</em>",
        "plain": "Inyectables",
        "line": "Toxina botulínica, ácido hialurónico y bioestimuladores aplicados en consultorio: resultados sutiles que acompañan tu anatomía sin cambiar tus rasgos.",
        "f": "inyectables",
        "eye": "Medicina estética en Polanco, CDMX",
        "si": [
            "Buscas suavizar líneas de expresión sin congelar ni cambiar tu gesto.",
            "Quieres restaurar soporte, hidratación o proporción facial de forma sutil y sin quirófano.",
            "Deseas complementar o mantener en el tiempo el resultado de un procedimiento previo.",
        ],
        "no": [
            "Esperas el efecto de una cirugía cuando existe flacidez o exceso importante de piel.",
            "Buscas cambios exagerados o sobrecorrecciones fuera de tu proporción natural.",
            "Estás embarazada, en lactancia o presentas una infección activa en la zona.",
        ],
        "con": [
            "El resultado es temporal: la toxina botulínica suele durar entre 3 y 6 meses, y los rellenos o bioestimuladores entre 9 y 18 meses, según zona y producto.",
            "Puede haber inflamación leve o pequeños hematomas durante los primeros días.",
            "Más producto no significa mejor resultado: parte del criterio médico es saber cuándo detenerse.",
        ],
        "risk": [
            "Hematomas o inflamación local",
            "Asimetría temporal",
            "Nódulos o irregularidades",
            "Reacción inflamatoria o compromiso vascular (infrecuente; se atiende con protocolo médico inmediato)",
        ],
        "tl": [
            ("Sesión en consultorio", "Aplicación ambulatoria de 20 a 45 minutos, sin incapacidad."),
            ("Primeros 2 a 3 días", "Inflamación leve o pequeños puntos de inserción; se evita ejercicio intenso y calor extremo las primeras 24 horas."),
            ("1 a 2 semanas", "El producto se asienta y, en el caso de toxina botulínica, se alcanza el efecto completo."),
            ("Mantenimiento", "Se revisa en consulta cuándo conviene retocar y cuándo es mejor esperar."),
        ],
        "q": [
            "¿Qué producto exacto se aplica y cuál es su registro sanitario?",
            "¿Cuánto dura de forma realista en mi caso y cada cuándo conviene dar mantenimiento?",
            "¿Qué puede lograr un inyectable en mi rostro y qué requeriría otro enfoque?",
        ],
    },
}

WHO = [
    {
        "label": "Quiero una mirada más descansada",
        "k": "Blefaroplastia",
        "t": "Verte descansada, no distinta.",
        "x": "Párpados superiores, inferiores o ambos. Se quitan las bolsas y el exceso de piel sin cambiar tu expresión.",
        "l": [
            ("Blefaroplastia: para quién sí y para quién no", "/blefaroplastia-cdmx/"),
            ("Un caso real a los 2 meses", "/resultados/"),
            ("Cómo evaluar a un cirujano", "/dr-mauricio-padilla/"),
        ],
        "c": "Agenda tu valoración",
        "m": "Párpados y mirada",
    },
    {
        "label": "Quiero cambiar mi pecho",
        "k": "Cirugía mamaria",
        "t": "El volumen que corresponde a tu proporción.",
        "x": "Aumento, reducción o simetría. El mismo implante no se ve igual en todos los cuerpos: se decide midiendo el tuyo.",
        "l": [
            ("Cirugía mamaria: opciones, contras y riesgos", "/cirugia-mamaria-cdmx/"),
            ("Los contras antes de decidir", "/antes-de-operarte/"),
            ("Casos de mama", "/resultados/?f=mama"),
        ],
        "c": "Agenda tu valoración",
        "m": "Cirugía mamaria",
    },
    {
        "label": "Quiero trabajar mi contorno",
        "k": "Contorno corporal",
        "t": "Un plan, no cirugías sueltas.",
        "x": "Lipo 360, LipoHD, abdominoplastia o mommy makeover: se valora tu cuerpo completo y se planea una sola recuperación.",
        "l": [
            ("Lipo 360 y LipoHD", "/lipo-360-cdmx/"),
            ("Mommy makeover: qué incluye y qué no", "/mommy-makeover-cdmx/"),
            ("Casos de contorno", "/resultados/?f=contorno"),
        ],
        "c": "Agenda tu valoración",
        "m": "Contorno corporal",
    },
    {
        "label": "Ya me operé y busco una segunda opinión",
        "k": "Cirugía de revisión",
        "t": "Primero, entender qué pasó.",
        "x": "Una segunda opinión honesta: qué se puede corregir, qué no y en cuánto tiempo.",
        "l": [
            ("Revisión: lo posible y lo que no", "/cirugia-de-revision-cdmx/"),
            ("Cómo evaluar a un cirujano", "/dr-mauricio-padilla/"),
            ("Videoconsulta si no vives en CDMX", "/valoracion/"),
        ],
        "c": "Pide una segunda opinión",
        "m": "Segunda opinión",
    },
    {
        "label": "Busco un tratamiento sin cirugía",
        "k": "Inyectables",
        "t": "Sutileza con criterio médico.",
        "x": "Toxina botulínica, ácido hialurónico y bioestimuladores en consultorio. Para refrescar rasgos sin perder tu expresión.",
        "l": [
            ("Inyectables: alcances, duración y contras", "/inyectables-cdmx/"),
            ("Casos reales de inyectables", "/resultados/?f=inyectables"),
            ("Cómo evaluar a un especialista", "/dr-mauricio-padilla/"),
        ],
        "c": "Agenda tu valoración",
        "m": "Inyectables en consultorio",
    },
]

FIL = [
    ("todos", "Todos"),
    ("parpados", "Párpados"),
    ("mama", "Mama"),
    ("contorno", "Contorno"),
    ("abdomen", "Abdomen"),
    ("mommy", "Mommy makeover"),
    ("revision", "Revisión"),
    ("inyectables", "Inyectables"),
]

CASES = [
    ("parpados", "Blefaroplastia superior e inferior", "2 meses de evolución · Buscaba disminuir las bolsas y rejuvenecer la mirada", "caso01"),
    ("parpados", "Blefaroplastia superior", "Paciente real · Definición del pliegue superior y mirada más descansada", "caso02"),
    ("parpados", "Blefaroplastia inferior", "Paciente real · Corrección de bolsas inferiores manteniendo la expresión natural", "caso03"),
    ("parpados", "Blefaroplastia superior", "Paciente real · Retiro de exceso de piel en párpado superior con resultado natural", "caso04"),
    ("mama", "Aumento mamario", "Paciente real · Perfil lateral con volumen proporcionado a la estructura del tórax", "caso05"),
    ("contorno", "Contorno corporal masculino", "Paciente real · Definición de torso y cintura con transición natural", "caso06"),
    ("inyectables", "Inyectables · Armonización facial", "Paciente real · Tratamiento no quirúrgico en consultorio con resultado sutil", "caso07"),
    ("inyectables", "Inyectables · Armonización facial masculina", "Paciente real · Balance facial en consultorio manteniendo rasgos naturales", "caso08"),
    ("mama", "Reducción mamaria", None, None),
    ("abdomen", "Abdominoplastia", None, None),
    ("mommy", "Mommy makeover", None, None),
    ("revision", "Cirugía de revisión", None, None),
]

HCASES = [
    {
        "id": "caso01",
        "n": "Caso 01",
        "tab": "Blefaroplastia",
        "k1": "CIRUGÍA",
        "v1": "Blefaroplastia superior e inferior",
        "v2": "2 meses después",
        "v3": "Disminuir las bolsas y rejuvenecer la mirada",
    },
    {
        "id": "caso02",
        "n": "Caso 02",
        "tab": "Párpado sup.",
        "k1": "CIRUGÍA",
        "v1": "Blefaroplastia superior",
        "v2": "Posoperatorio en consultorio",
        "v3": "Definición del pliegue superior y mirada descansada",
    },
    {
        "id": "caso05",
        "n": "Caso 05",
        "tab": "Mama",
        "k1": "CIRUGÍA",
        "v1": "Aumento mamario",
        "v2": "Posoperatorio en consultorio",
        "v3": "Volumen proporcionado a la estructura del tórax",
    },
    {
        "id": "caso06",
        "n": "Caso 06",
        "tab": "Contorno",
        "k1": "CIRUGÍA",
        "v1": "Contorno corporal masculino",
        "v2": "Posoperatorio en consultorio",
        "v3": "Definición de torso y cintura con transición natural",
    },
    {
        "id": "caso07",
        "n": "Caso 07",
        "tab": "Inyectables",
        "k1": "PROCEDIMIENTO",
        "v1": "Inyectables · Armonización facial",
        "v2": "Aplicación en consultorio",
        "v3": "Resultado sutil manteniendo expresión natural",
    },
]

POSTS = {
    "blefaroplastia-recuperacion": {
        "cat": "Párpados",
        "read": 4,
        "t": "Recuperación de una blefaroplastia: qué esperar en cada etapa",
        "lead": "La cirugía de párpados es de las que más se notan los primeros días y de las que mejor se disimulan después. Esto es lo que pasa en cada etapa y lo que ayuda.",
        "d": "Cómo es la recuperación de una blefaroplastia: los primeros días, las primeras semanas, los primeros meses y cuándo llamar al doctor.",
        "proc": ("/blefaroplastia-cdmx/", "Blefaroplastia: para quién sí y para quién no"),
        "body": [
            (
                "Los primeros días",
                [
                    "Lo normal es tener inflamación y moretones alrededor de los ojos. Se ve más aparatoso de lo que se siente: suele describirse como molestia y tirantez más que como dolor fuerte.",
                    "En esta etapa ayudan las compresas frías, dormir con la cabeza elevada y descansar la vista. El doctor te indica por cuánto tiempo y con qué frecuencia.",
                ],
            ),
            (
                "Las primeras semanas",
                [
                    "Los moretones cambian de color y van bajando, y en una revisión se retiran los puntos. Poco a poco vuelves a tus actividades; el maquillaje, los lentes de contacto y el ejercicio se retoman cuando el doctor lo autoriza.",
                    "Es normal sentir los ojos resecos o llorosos por un tiempo. Si pasa, se trata.",
                ],
            ),
            (
                "Los primeros meses",
                [
                    "La cicatriz queda en el pliegue natural del párpado y se va afinando. El resultado no se juzga en las primeras semanas: la mirada termina de asentarse con los meses."
                ],
            ),
            (
                "Cuándo llamar al doctor",
                [
                    "Dolor que aumenta en lugar de bajar, cambios en la visión, sangrado o una inflamación de un solo lado que crece. Cualquiera de estas señales se consulta el mismo día, sin esperar a la siguiente cita."
                ],
            ),
            (
                "Cómo llegar mejor preparada",
                [
                    [
                        "Organiza quién te acompaña el día de la cirugía y los primeros días.",
                        "Ten a la mano compresas frías y almohadas para dormir elevada.",
                        "Dile al doctor todos los medicamentos y suplementos que tomas.",
                        "Planea tus compromisos sabiendo que al principio se va a notar.",
                    ]
                ],
            ),
        ],
    },
    "aumento-reduccion-o-correccion-mamaria": {
        "cat": "Mama",
        "read": 4,
        "t": "Aumento, reducción o corrección mamaria: en qué se diferencian",
        "lead": "Las tres son cirugías de mama, pero resuelven cosas distintas y dejan cicatrices distintas. Saber cuál corresponde a tu caso es el primer paso.",
        "d": "Diferencias entre aumento, reducción y corrección mamaria: qué resuelve cada una, qué cicatriz deja y cómo saber cuál corresponde a tu caso.",
        "proc": ("/cirugia-mamaria-cdmx/", "Cirugía mamaria: opciones, contras y riesgos"),
        "body": [
            (
                "Aumento mamario",
                [
                    "Busca dar volumen o recuperar el que se perdió, por lo general con implantes. El tamaño no se elige en un catálogo: se decide midiendo tu tórax, tu piel y tu proporción."
                ],
            ),
            (
                "Reducción mamaria",
                [
                    "Retira tejido y piel para que el pecho pese menos y quede en proporción con tu cuerpo. Quien la busca suele hablar de molestia en espalda y hombros, y de ropa que no le queda. Deja más cicatriz que un aumento, y eso se explica desde la valoración."
                ],
            ),
            (
                "Corrección mamaria",
                [
                    "Aquí entran la asimetría, la caída del pecho y las cirugías previas que no quedaron como se esperaba. A veces se resuelve levantando, a veces cambiando implantes y a veces combinando técnicas. Es la que más depende de una revisión en persona."
                ],
            ),
            (
                "Lo que las tres tienen en común",
                [
                    [
                        "Todas dejan cicatriz; cambia dónde y cuánto.",
                        "La sensibilidad puede cambiar, a veces de forma temporal.",
                        "Si planeas un embarazo o lactancia, dilo: puede cambiar el plan o el momento.",
                        "El resultado final se valora meses después, no al quitar el vendaje.",
                    ]
                ],
            ),
            (
                "Cómo saber cuál es la tuya",
                [
                    "No tienes que llegar con el diagnóstico hecho. En la valoración se toman medidas, se revisa la calidad de tu piel y se te explica qué opción tiene sentido para ti, con sus contras."
                ],
            ),
        ],
    },
    "como-elegir-cirujano-plastico": {
        "cat": "Decidir",
        "read": 3,
        "t": "Cómo elegir cirujano plástico en CDMX: seis cosas que puedes verificar",
        "lead": "Antes de comparar precios o fotos, hay datos que cualquiera puede comprobar en minutos. Estos seis ayudan a distinguir a un cirujano plástico certificado.",
        "d": "Seis cosas que puedes verificar antes de elegir cirujano plástico en CDMX: cédula de especialidad, certificación, hospital, casos, contras y criterio.",
        "proc": ("/dr-mauricio-padilla/", "Conoce al Dr. Mauricio Padilla"),
        "body": [
            (
                "1. La cédula de especialidad",
                [
                    "Un médico especialista tiene dos cédulas: la profesional y la de especialidad. Las dos se consultan gratis en el Registro Nacional de Profesionistas. La de especialidad debe decir cirugía plástica."
                ],
            ),
            (
                "2. La certificación del consejo",
                [
                    "El consejo de la especialidad certifica a los cirujanos plásticos y esa certificación se renueva. Pide el número y compruébalo."
                ],
            ),
            (
                "3. Dónde opera",
                [
                    "Una cirugía se hace en un hospital o una clínica con licencia sanitaria, con anestesiólogo certificado y equipo para atender una complicación. Pregunta el nombre del lugar y búscalo."
                ],
            ),
            (
                "4. Casos parecidos al tuyo",
                [
                    "Pide ver antes y después de personas con un cuerpo o un rostro parecido al tuyo, con la misma luz y la misma postura, y pregunta cuánto tiempo llevan de operadas."
                ],
            ),
            (
                "5. Que te hable de los contras",
                [
                    "Un buen cirujano te explica riesgos, cicatrices y límites sin que se lo pidas. Si todo suena perfecto, falta información."
                ],
            ),
            (
                "6. Que sea capaz de decirte que no",
                [
                    "A veces la mejor recomendación es no operar, esperar o hacer algo distinto de lo que venías a pedir. Esa respuesta también es un resultado."
                ],
            ),
            (
                "Los datos del Dr. Mauricio Padilla",
                [
                    "Cédula profesional 9536085 y cédula de especialidad 14533178. Certificado n.º 2544 del consejo de la especialidad. Opera en Novics Health Specialist y en Hospital Ángeles Pedregal."
                ],
            ),
        ],
    },
}

PAGES = {
    "inicio": {
        "path": "/",
        "file": "index.html",
        "nav": "inicio",
        "t": "Cirujano plástico en Polanco, CDMX | Dr. Mauricio Padilla",
        "d": "Cirujano plástico certificado en Polanco, CDMX. Blefaroplastia, cirugía mamaria y contorno corporal con resultados naturales. Agenda tu valoración.",
        "og_type": "website",
    },
    "procedimientos": {
        "path": "/procedimientos/",
        "file": "procedimientos/index.html",
        "nav": "procedimientos",
        "n": "Procedimientos",
        "t": "Cirugía plástica en CDMX: procedimientos | Dr. Padilla",
        "d": "Blefaroplastia, cirugía mamaria, lipo 360, abdominoplastia, mommy makeover, revisión e inyectables en CDMX. Cada procedimiento con sus contras, riesgos y recuperación.",
        "og_type": "website",
        "schema": "CollectionPage",
    },
    "blefaroplastia": {
        "path": "/blefaroplastia-cdmx/",
        "file": "blefaroplastia-cdmx/index.html",
        "nav": "procedimientos",
        "n": "Blefaroplastia",
        "t": "Blefaroplastia en CDMX: cirugía de párpados | Dr. Padilla",
        "d": "Blefaroplastia superior e inferior en Polanco, CDMX. Para quién sí, para quién no, contras, riesgos, recuperación y un caso real a los 2 meses.",
        "og_type": "website",
        "proc": "blefaroplastia",
    },
    "cirugia-mamaria": {
        "path": "/cirugia-mamaria-cdmx/",
        "file": "cirugia-mamaria-cdmx/index.html",
        "nav": "procedimientos",
        "n": "Cirugía mamaria",
        "t": "Cirugía mamaria en CDMX: aumento y reducción | Dr. Padilla",
        "d": "Aumento, reducción y corrección mamaria en Polanco, CDMX. El tamaño se decide midiendo tu proporción. Contras, cicatrices y recuperación.",
        "og_type": "website",
        "proc": "cirugia-mamaria",
    },
    "lipo-360": {
        "path": "/lipo-360-cdmx/",
        "file": "lipo-360-cdmx/index.html",
        "nav": "procedimientos",
        "n": "Lipo 360 y LipoHD",
        "t": "Lipo 360 y LipoHD en CDMX | Dr. Mauricio Padilla",
        "d": "Lipo 360 y LipoHD en Polanco, CDMX: contorno del torso por proporción, no por peso. Para quién sí, contras, riesgos y recuperación.",
        "og_type": "website",
        "proc": "lipo-360",
    },
    "abdominoplastia": {
        "path": "/abdominoplastia-cdmx/",
        "file": "abdominoplastia-cdmx/index.html",
        "nav": "procedimientos",
        "n": "Abdominoplastia",
        "t": "Abdominoplastia en CDMX | Dr. Mauricio Padilla",
        "d": "Abdominoplastia en Polanco, CDMX, para cuando piel y pared abdominal ya no responden. Cicatriz, contras, riesgos y recuperación, sin letras chiquitas.",
        "og_type": "website",
        "proc": "abdominoplastia",
    },
    "mommy-makeover": {
        "path": "/mommy-makeover-cdmx/",
        "file": "mommy-makeover-cdmx/index.html",
        "nav": "procedimientos",
        "n": "Mommy makeover",
        "t": "Mommy makeover en CDMX | Dr. Mauricio Padilla",
        "d": "Mommy makeover en Polanco, CDMX: un solo plan y una sola recuperación después de la maternidad. Qué incluye, qué no, contras y riesgos.",
        "og_type": "website",
        "proc": "mommy-makeover",
    },
    "revision": {
        "path": "/cirugia-de-revision-cdmx/",
        "file": "cirugia-de-revision-cdmx/index.html",
        "nav": "procedimientos",
        "n": "Cirugía de revisión",
        "t": "Cirugía de revisión en CDMX: segunda opinión | Dr. Padilla",
        "d": "Segunda opinión y cirugía de revisión en Polanco, CDMX: qué se puede corregir, qué no y en cuánto tiempo. También por videoconsulta.",
        "og_type": "website",
        "proc": "revision",
    },
    "inyectables": {
        "path": "/inyectables-cdmx/",
        "file": "inyectables-cdmx/index.html",
        "nav": "procedimientos",
        "n": "Inyectables",
        "t": "Inyectables en CDMX: toxina botulínica y rellenos | Dr. Padilla",
        "d": "Toxina botulínica, ácido hialurónico y bioestimuladores en Polanco, CDMX. Alcances reales, duración, contras y casos clínicos.",
        "og_type": "website",
        "proc": "inyectables",
    },
    "resultados": {
        "path": "/resultados/",
        "file": "resultados/index.html",
        "nav": "resultados",
        "n": "Resultados",
        "t": "Antes y después de cirugía plástica | Dr. Mauricio Padilla",
        "d": "Casos reales de antes y después: blefaroplastia, mama y contorno corporal. Misma luz, misma postura y cuánto tiempo pasó. Los resultados varían.",
        "og_type": "website",
        "schema": "CollectionPage",
    },
    "doctor": {
        "path": "/dr-mauricio-padilla/",
        "file": "dr-mauricio-padilla/index.html",
        "nav": "doctor",
        "n": "El doctor",
        "t": "Dr. Mauricio Padilla, cirujano plástico certificado en CDMX",
        "d": "Cirujano plástico certificado, cédula de especialidad 14533178. Diez años de práctica y más de 1,500 cirugías. Consulta en Polanco, CDMX.",
        "og_type": "website",
        "schema": "AboutPage",
    },
    "antes-de-operarte": {
        "path": "/antes-de-operarte/",
        "file": "antes-de-operarte/index.html",
        "nav": "antes-de-operarte",
        "n": "Antes de operarte",
        "t": "Antes de operarte: contras y cómo decidir | Dr. Padilla",
        "d": "Lo que conviene saber antes de una cirugía plástica: los contras que casi nadie cuenta, cómo es el proceso y qué pasa en la valoración.",
        "og_type": "website",
        "schema": "WebPage",
        "faqs": True,
    },
    "valoracion": {
        "path": "/valoracion/",
        "file": "valoracion/index.html",
        "nav": "valoracion",
        "n": "Valoración",
        "t": "Agenda tu valoración en Polanco, CDMX | Dr. Mauricio Padilla",
        "d": "Agenda tu valoración con el Dr. Mauricio Padilla en Polanco, CDMX, o por videoconsulta. Termina con un plan por escrito y no te compromete a operarte.",
        "og_type": "website",
        "schema": "ContactPage",
    },
    "blog": {
        "path": "/blog/",
        "file": "blog/index.html",
        "nav": "blog",
        "n": "Blog",
        "t": "Blog de cirugía plástica | Dr. Mauricio Padilla",
        "d": "Guías sobre blefaroplastia, cirugía mamaria y contorno corporal: recuperación, diferencias entre cirugías y cómo elegir cirujano plástico en CDMX.",
        "og_type": "website",
        "schema": "CollectionPage",
    },
    "blefaroplastia-recuperacion": {
        "path": "/blog/blefaroplastia-recuperacion/",
        "file": "blog/blefaroplastia-recuperacion/index.html",
        "nav": "blog",
        "n": "Recuperación de una blefaroplastia: qué esperar en cada etapa",
        "t": "Recuperación de una blefaroplastia | Dr. Padilla",
        "d": "Cómo es la recuperación de una blefaroplastia: los primeros días, las primeras semanas, los primeros meses y cuándo llamar al doctor.",
        "og_type": "article",
        "post": "blefaroplastia-recuperacion",
    },
    "aumento-reduccion-o-correccion-mamaria": {
        "path": "/blog/aumento-reduccion-o-correccion-mamaria/",
        "file": "blog/aumento-reduccion-o-correccion-mamaria/index.html",
        "nav": "blog",
        "n": "Aumento, reducción o corrección mamaria: en qué se diferencian",
        "t": "Aumento, reducción o corrección mamaria | Dr. Padilla",
        "d": "Diferencias entre aumento, reducción y corrección mamaria: qué resuelve cada una, qué cicatriz deja y cómo saber cuál corresponde a tu caso.",
        "og_type": "article",
        "post": "aumento-reduccion-o-correccion-mamaria",
    },
    "como-elegir-cirujano-plastico": {
        "path": "/blog/como-elegir-cirujano-plastico/",
        "file": "blog/como-elegir-cirujano-plastico/index.html",
        "nav": "blog",
        "n": "Cómo elegir cirujano plástico en CDMX: seis cosas que puedes verificar",
        "t": "Cómo elegir cirujano plástico en CDMX | Dr. Padilla",
        "d": "Seis cosas que puedes verificar antes de elegir cirujano plástico en CDMX: cédula de especialidad, certificación, hospital, casos, contras y criterio.",
        "og_type": "article",
        "post": "como-elegir-cirujano-plastico",
    },
}


def e(text: str) -> str:
    return html.escape(text, quote=True)


def abs_url(path: str) -> str:
    if path.startswith("http"):
        return path
    return ORIGIN + path


def picture(src: str, alt: str, w: int, h: int, *, cls: str = "", lazy: bool = True, fetchpriority: str | None = None, extra: str = "") -> str:
    stem = src.rsplit(".", 1)[0]
    webp = "/img/" + stem + ".webp"
    fallback = "/img/" + src
    attrs = [
        f'class="{cls}"' if cls else "",
        f'src="{fallback}"',
        f'alt="{e(alt)}"',
        f'width="{w}"',
        f'height="{h}"',
        'decoding="async"',
        'loading="lazy"' if lazy else 'loading="eager"',
        f'fetchpriority="{fetchpriority}"' if fetchpriority else "",
        extra,
    ]
    img = "<img " + " ".join(a for a in attrs if a) + ">"
    return f'<picture><source srcset="{webp}" type="image/webp">{img}</picture>'


def faq_html() -> str:
    items = "".join(
        f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQS
    )
    return f'''<section style="position:relative;overflow:hidden"><div class="glow" style="left:-10%;bottom:-60%;width:70%;height:150%"></div><div class="wrap row sec" style="gap:48px 80px;position:relative">
<div style="flex:1.2 1 420px;min-width:0;display:flex;flex-direction:column;gap:28px;align-items:flex-start"><div class="eye b">Valoración</div><h2 style="font-size:clamp(44px,7cqi,104px);line-height:.98">¿Hablamos de <em>tu caso</em>?</h2><p class="lead" style="color:var(--hueso)">Una valoración no te compromete a operarte. Te dice qué tiene sentido para ti, y qué no.</p><a class="pill" href="/valoracion/">Agenda tu valoración</a></div>
<div style="flex:1 1 380px;min-width:0;align-self:flex-end"><div class="eye" style="margin-bottom:8px">Lo que más preguntan</div><div class="rule">{items}</div></div>
</div></section>'''


def stars_html() -> str:
    return '''<div class="row stars"><a class="star" href="/blefaroplastia-cdmx/"><span class="sg" aria-hidden="true">Mirada</span><div class="eye" style="color:var(--perla)">Cirugía insignia 01</div><h3>Blefaroplastia</h3><p>Párpados superiores e inferiores. Menos bolsas y una mirada descansada, sin cambiar tu expresión.</p><ul><li>Superior</li><li>Inferior</li><li>Caso real a 2 meses</li></ul><span class="more" style="padding-bottom:0">Para quién sí, contras y recuperación →</span></a><a class="star" href="/cirugia-mamaria-cdmx/"><span class="sg" aria-hidden="true">Mama</span><div class="eye" style="color:var(--perla)">Cirugía insignia 02</div><h3>Cirugía mamaria</h3><p>Aumento, reducción y simetría, decididos midiendo tu proporción y no un catálogo.</p><ul><li>Aumento</li><li>Reducción</li><li>Simetría</li></ul><span class="more" style="padding-bottom:0">Para quién sí, contras y recuperación →</span></a></div>'''


def physician_node(full: bool = True) -> dict:
    node = {
        "@type": "Physician",
        "@id": PHYSICIAN_ID,
        "name": "Dr. Mauricio Padilla Sierra",
        "url": ORIGIN + "/dr-mauricio-padilla/",
        "image": ORIGIN + "/img/og.jpg",
        "description": PAGES["inicio"]["d"],
        "medicalSpecialty": "https://schema.org/PlasticSurgery",
        "telephone": "+52 55 7422 9095",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Lafontaine 73, piso 3",
            "addressLocality": "Polanco, Miguel Hidalgo",
            "addressRegion": "CDMX",
            "addressCountry": "MX",
        },
        "areaServed": "Ciudad de México",
        "sameAs": ["https://www.instagram.com/dr.mauriciopadilla/"],
        "identifier": [
            {"@type": "PropertyValue", "name": "Cédula profesional", "value": "9536085"},
            {"@type": "PropertyValue", "name": "Cédula de especialidad", "value": "14533178"},
            {"@type": "PropertyValue", "name": "Certificado CMCPER", "value": "2544"},
        ],
    }
    if full:
        node.update(
            {
                "alumniOf": [
                    {"@type": "CollegeOrUniversity", "name": "Universidad Anáhuac México Norte"},
                    {"@type": "CollegeOrUniversity", "name": "Universidad Simón Bolívar, Colombia"},
                ],
                "hospitalAffiliation": [
                    {"@type": "Hospital", "name": "Hospital Ángeles Pedregal"},
                    {"@type": "Hospital", "name": "Novics Health Specialist"},
                ],
                "availableService": [
                    {"@type": "MedicalProcedure", "name": name, "url": abs_url(path)}
                    for _, name, path in PROCS
                ],
                "worksFor": {"@id": CLINIC_ID},
            }
        )
    return node


def clinic_node() -> dict:
    return {
        "@type": "MedicalClinic",
        "@id": CLINIC_ID,
        "name": "Consultorio del Dr. Mauricio Padilla",
        "url": ORIGIN + "/",
        "telephone": "+52 55 7422 9095",
        "image": ORIGIN + "/img/og.jpg",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Lafontaine 73, piso 3",
            "addressLocality": "Polanco, Miguel Hidalgo",
            "addressRegion": "CDMX",
            "addressCountry": "MX",
        },
        "areaServed": "Ciudad de México",
        "sameAs": ["https://www.instagram.com/dr.mauriciopadilla/"],
        "medicalSpecialty": "https://schema.org/PlasticSurgery",
        "employee": {"@id": PHYSICIAN_ID},
    }


def faq_node() -> dict:
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in FAQS
        ],
    }


def breadcrumb(page: dict) -> dict:
    items = [("Inicio", "/")]
    if page.get("proc"):
        items.append(("Procedimientos", "/procedimientos/"))
    if page.get("post"):
        items.append(("Blog", "/blog/"))
    if page.get("n"):
        items.append((page["n"], page["path"]))
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "name": name,
                "item": abs_url(path),
            }
            for i, (name, path) in enumerate(items)
        ],
    }


def jsonld(page_key: str) -> dict:
    page = PAGES[page_key]
    graph: list[dict] = []
    if page_key == "inicio":
        graph.extend(
            [
                physician_node(True),
                clinic_node(),
                {
                    "@type": "WebSite",
                    "@id": WEBSITE_ID,
                    "name": "Dr. Mauricio Padilla · Cirugía plástica",
                    "url": ORIGIN + "/",
                    "inLanguage": "es-MX",
                    "publisher": {"@id": PHYSICIAN_ID},
                },
                faq_node(),
            ]
        )
        return {"@context": "https://schema.org", "@graph": graph}

    graph.append(physician_node(False))
    graph.append({"@type": "MedicalClinic", "@id": CLINIC_ID, "name": "Consultorio del Dr. Mauricio Padilla", "url": ORIGIN + "/"})
    graph.append(breadcrumb(page))

    if page.get("proc"):
        key = page["proc"]
        graph.append(
            {
                "@type": "MedicalProcedure",
                "name": DATA[key]["plain"],
                "description": page["d"],
                "url": abs_url(page["path"]),
                "procedureType": "https://schema.org/NoninvasiveProcedure"
                if key == "inyectables"
                else "https://schema.org/SurgicalProcedure",
                "provider": {"@id": PHYSICIAN_ID},
                "availableService": {"@id": CLINIC_ID},
            }
        )
    elif page.get("post"):
        post = POSTS[page["post"]]
        graph.append(
            {
                "@type": "BlogPosting",
                "headline": post["t"],
                "description": page["d"],
                "inLanguage": "es-MX",
                "url": abs_url(page["path"]),
                "image": ORIGIN + "/img/og.jpg",
                "mainEntityOfPage": abs_url(page["path"]),
                "author": {"@id": PHYSICIAN_ID},
                "publisher": {"@id": PHYSICIAN_ID},
            }
        )
    else:
        graph.append(
            {
                "@type": page.get("schema", "WebPage"),
                "name": page["t"],
                "description": page["d"],
                "url": abs_url(page["path"]),
                "inLanguage": "es-MX",
                "isPartOf": {"@id": WEBSITE_ID},
                "about": {"@id": PHYSICIAN_ID},
            }
        )
    if page.get("faqs"):
        graph.append(faq_node())
    return {"@context": "https://schema.org", "@graph": graph}


def nav_link(href: str, label: str, key: str, current: str) -> str:
    cur = ' aria-current="page"' if key == current else ""
    return f'<a href="{href}" data-nav="{key}"{cur}>{label}</a>'


def chrome(page_key: str, main: str) -> str:
    page = PAGES[page_key]
    current = page["nav"]
    canonical = abs_url(page["path"] if page["path"] != "/" else "/")
    og_image = ORIGIN + "/img/og.jpg"
    ld = json.dumps(jsonld(page_key), ensure_ascii=False, separators=(",", ":"))
    nav_current_home = ' aria-current="page"' if current == "inicio" else ""
    return f'''<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(page["t"])}</title>
<meta name="description" content="{e(page["d"])}">
<meta name="theme-color" content="#1D1D1D">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{page["og_type"]}">
<meta property="og:locale" content="es_MX">
<meta property="og:site_name" content="Dr. Mauricio Padilla · Cirugía plástica">
<meta property="og:title" content="{e(page["t"])}">
<meta property="og:description" content="{e(page["d"])}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(page["t"])}">
<meta name="twitter:description" content="{e(page["d"])}">
<meta name="twitter:image" content="{og_image}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/eina01-300.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600&family=Jost:wght@300;400&display=swap">
<link rel="stylesheet" href="/css/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header id="topbar"><nav class="wrap row nav" aria-label="Principal">
<a class="brand" href="/"{nav_current_home} style="white-space:nowrap"><span class="iso" style="width:20px;height:29px"></span>MAURICIO PADILLA</a>
<div class="row links" style="flex-wrap:nowrap">{nav_link("/procedimientos/", "Procedimientos", "procedimientos", current)}{nav_link("/resultados/", "Resultados", "resultados", current)}{nav_link("/dr-mauricio-padilla/", "El doctor", "doctor", current)}{nav_link("/antes-de-operarte/", "Antes de operarte", "antes-de-operarte", current)}{nav_link("/blog/", "Blog", "blog", current)}</div>
<a class="pill" href="/valoracion/"{' aria-current="page"' if current == "valoracion" else ""}>Valoración</a>
<button class="burger" type="button" aria-label="Abrir menú" aria-controls="menu" aria-expanded="false"><span></span><span></span><span></span></button>
</nav></header>
<div id="site">
{main}
<footer><div class="wrap row" style="padding-top:64px;padding-bottom:44px;gap:36px 64px;justify-content:space-between">
<div style="flex:1 1 260px;display:flex;flex-direction:column;gap:14px">{picture("logo-blanco.png", "Mauricio Padilla, cirugía plástica", 580, 323)}<div>Cirugía plástica · Blefaroplastia · Cirugía mamaria · Contorno corporal</div></div>
<div style="flex:1 1 220px"><div class="eye" style="margin-bottom:10px">Consultorio</div>Lafontaine 73, piso 3<br>Polanco, Ciudad de México<br>+52 55 7422 9095 · WhatsApp</div>
<div style="flex:1 1 220px"><div class="eye" style="margin-bottom:10px">Credenciales</div>Céd. profesional 9536085<br>Céd. de especialidad 14533178<br>Aviso de publicidad COFEPRIS [NÚMERO]</div>
<div style="flex:1 1 160px"><div class="eye" style="margin-bottom:10px">Sitio</div><a href="/procedimientos/">Procedimientos</a><br><a href="/resultados/">Resultados</a><br><a href="/dr-mauricio-padilla/">El doctor</a><br><a href="/antes-de-operarte/">Antes de operarte</a><br><a href="/blog/">Blog</a><br><a href="https://www.instagram.com/dr.mauriciopadilla/">Instagram</a></div>
</div><div class="wrap rule" style="padding-top:20px;padding-bottom:28px;font-size:13px;line-height:1.5">Los textos entre corchetes y el contenido médico están pendientes de validación por el doctor. Los resultados varían en cada persona.</div></footer>
</div>
<a class="wa" href="https://wa.me/525574229095" aria-label="Escribir por WhatsApp al +52 55 7422 9095" title="WhatsApp · +52 55 7422 9095"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3.5a8.5 8.5 0 0 0-7.3 12.8L3.5 20.5l4.3-1.1A8.5 8.5 0 1 0 12 3.5z"></path><path d="M8.5 12h.01M12 12h.01M15.5 12h.01"></path></svg></a>
<div id="menu" role="dialog" aria-modal="true" aria-label="Menú" hidden>
<div class="top"><a class="brand" href="/"><span class="iso" style="width:24px;height:34px"></span>MAURICIO PADILLA</a><button class="x" type="button" aria-label="Cerrar menú">×</button></div>
<ol><li><a href="/"{' aria-current="page"' if current == "inicio" else ""} data-nav="inicio">Inicio</a></li><li>{nav_link("/procedimientos/", "Procedimientos", "procedimientos", current)}</li><li>{nav_link("/resultados/", "Resultados", "resultados", current)}</li><li>{nav_link("/dr-mauricio-padilla/", "El doctor", "doctor", current)}</li><li>{nav_link("/antes-de-operarte/", "Antes de operarte", "antes-de-operarte", current)}</li><li>{nav_link("/blog/", "Blog", "blog", current)}</li></ol>
<div class="bot"><a class="pill" href="/valoracion/">Agenda tu valoración</a><span>Lafontaine 73, piso 3, Polanco · +52 55 7422 9095</span></div>
</div>
<script src="/js/site.js" defer></script>
</body>
</html>
'''


def page_hero(eye: str, h1: str, lead: str, extra: str = "") -> str:
    return f'''<header style="position:relative;overflow:hidden;border-bottom:1px solid var(--linea)"><div class="navspace"></div><div class="wrap row" style="padding-top:clamp(40px,6cqi,88px);gap:32px 56px;align-items:flex-end;justify-content:space-between;position:relative">
<div style="flex:1.6 1 420px;min-width:0;display:flex;flex-direction:column;gap:24px;padding-bottom:clamp(40px,6cqi,80px)"><div class="eye b">{eye}</div><h1>{h1}</h1><p class="lead">{lead}</p></div>{extra}</div></header>'''


def home_main() -> str:
    who = []
    for i, item in enumerate(WHO):
        on = i == 0
        links = "".join(
            f'<a href="{href}"><span>{e(label)}</span><span aria-hidden="true">→</span></a>'
            for label, href in item["l"]
        )
        who.append(
            f'''<div class="opt{" on" if on else ""}"><button type="button" class="opt-b" aria-expanded="{"true" if on else "false"}" data-i="{i}"><b>0{i+1}</b><span>{e(item["label"])}</span><i aria-hidden="true"></i></button><div class="opt-c"><div class="eye" style="color:var(--hueso)">{e(item["k"])}</div><h3>{e(item["t"])}</h3><p class="lead">{e(item["x"])}</p><div class="start">{links}</div><div style="margin-top:8px"><a class="pill" href="/valoracion/">{e(item["c"])}</a></div></div></div>'''
        )
    chips = "".join(
        (
            f'<button class="chip" type="button" data-case="{c["id"]}" data-n="{e(c["n"])}" data-k1="{e(c["k1"])}" data-v1="{e(c["v1"])}" data-v2="{e(c["v2"])}" data-v3="{e(c["v3"])}" data-alt-antes="Paciente antes del procedimiento, de frente" data-alt-despues="La misma paciente después del procedimiento, de frente" aria-pressed="{"true" if i == 0 else "false"}">{e(c["tab"])}</button>'
        )
        for i, c in enumerate(HCASES)
    )
    tags = "".join(
        f'<a href="/resultados/?f={key}">{label}</a>'
        for key, label in FIL
        if key != "todos"
    )
    mq = "".join(
        f"<span>{name}</span>"
        for name in [
            "Blefaroplastia",
            "Cirugía mamaria",
            "Lipo 360",
            "LipoHD",
            "Abdominoplastia",
            "Mommy makeover",
            "Cirugía de revisión",
            "Inyectables",
        ]
        * 3
    )
    return f'''<main>
<header style="position:relative;overflow:hidden"><div class="navspace"></div>
<div class="wrap row hero">
<div class="ghost" aria-hidden="true">Padilla</div>
<div class="txt">
<div class="eye b">Cirujano plástico en Polanco, CDMX</div>
<h1>Tu cuerpo no es una <em>tendencia.</em></h1>
<p class="lead">Es tu inversión más valiosa. Aquí encontrarás lo que necesitas para tomar una decisión con criterio: resultados reales, expectativas claras y conocerme como cirujano.</p>
<div class="row" style="align-items:center;gap:14px 28px"><a class="pill" href="/valoracion/">Agenda tu valoración</a><a class="more" href="/resultados/">Ver resultados reales</a></div>
</div>
<div class="pic"><div class="glow" style="inset:-6% -30% 8% -30%"></div>{picture("dr-brazos.png", "Dr. Mauricio Padilla, de traje y con los brazos cruzados", 840, 1622, cls="cut", lazy=False, fetchpriority="high")}
<div class="meta"><span class="eye">Polanco · CDMX</span><span class="eye">Céd. esp. 14533178</span></div></div>
</div>
<div class="wrap row tri" style="position:relative;z-index:1">
<a href="/resultados/"><b>01</b><span>Resultados reales, sin retoque</span></a><a href="/antes-de-operarte/"><b>02</b><span>Los contras de cada cirugía</span></a><a href="/dr-mauricio-padilla/"><b>03</b><span>Credenciales que puedes verificar</span></a>
</div>
</header>
<div class="mq" aria-hidden="true"><div>{mq}</div></div>
<section class="sec" style="padding-bottom:0"><div class="wrap"><div class="row head"><div style="display:flex;flex-direction:column;gap:18px"><div class="eye b">Lo que más distingue al doctor</div><h2>Dos cirugías <em>insignia.</em></h2></div><a class="more" href="/procedimientos/">Ver todos los procedimientos</a></div></div>
{stars_html()}</section>
<section class="wrap sec">
<div class="row head"><div style="display:flex;flex-direction:column;gap:18px"><div class="eye b">Tu momento</div><h2>¿Qué te trae <em>hoy</em>?</h2></div><p class="lead" style="max-width:380px">Elige lo que más se parece a tu momento y mira por dónde empezar.</p></div>
<div class="who" id="who">{"".join(who)}</div>
</section>
<section style="background:var(--carbon)"><div class="wrap sec">
<div class="row head"><div style="display:flex;flex-direction:column;gap:18px"><div class="eye b">Resultados</div><h2>Reales, <em>sin retoque.</em></h2></div><p class="lead" style="max-width:400px">Misma luz, misma postura, misma distancia. Cada caso dice qué se hizo y cuánto tiempo pasó.</p></div>
<div class="row" style="gap:40px 64px;align-items:flex-start">
<div style="flex:1.1 1 380px;max-width:560px;min-width:0;display:flex;flex-direction:column;gap:14px">
<div class="marks"><div class="cmp" id="cmp">{picture("caso01-antes.jpg", "Paciente antes del procedimiento, de frente", 640, 740, extra='id="cmpImgB" draggable="false"')}<span class="tagl" style="left:18px">Antes</span><div id="cmpA" style="position:absolute;inset:0;clip-path:inset(0 0 0 50%)">{picture("caso01-despues.jpg", "La misma paciente después del procedimiento, de frente", 640, 740, extra='id="cmpImgA" draggable="false"')}<span class="tagl" style="right:18px">Después</span></div><div class="bar" id="cmpB" style="left:50%"></div></div></div>
<label for="rng" class="eye" style="display:flex;justify-content:space-between;margin-top:8px"><span>Antes</span><span>Arrastra</span><span>Después</span></label>
<input id="rng" type="range" min="0" max="100" value="50" style="width:100%;height:44px;accent-color:var(--acento)">
</div>
<div style="flex:1 1 320px;min-width:0"><div class="row" id="home-cases" style="gap:8px;margin-bottom:18px" role="group" aria-label="Casos destacados">{chips}</div><div class="eye" id="hc-eye" style="color:var(--hueso)">Caso 01</div>
<dl class="sheet"><div><dt id="hc-k1">CIRUGÍA</dt><dd id="hc-v1">Blefaroplastia superior e inferior</dd></div><div><dt>EVOLUCIÓN</dt><dd id="hc-v2">2 meses después</dd></div><div><dt>OBJETIVO</dt><dd id="hc-v3">Disminuir las bolsas y rejuvenecer la mirada</dd></div></dl>
<p style="margin-top:14px;font-size:13px;line-height:1.5;color:var(--gris)">Paciente real. Los resultados varían en cada persona.</p>
<div class="row tags" style="margin-top:28px">{tags}</div>
<div style="margin-top:20px"><a class="more" href="/resultados/">Ver todos los casos</a></div></div>
</div>
</div></section>
<section class="sec" style="padding-bottom:0"><div class="wrap"><div class="row head"><div style="display:flex;flex-direction:column;gap:18px"><div class="eye b">Antes de decidir</div><h2>Tres cosas que <em>revisar.</em></h2></div></div></div>
<div class="row doors">
<a class="door" href="/dr-mauricio-padilla/">{picture("dr-quirofano.jpg", "El doctor operando, con lupas y lámpara frontal", 705, 990, cls="bw")}<span class="n">01</span><div style="display:flex;flex-direction:column;gap:12px"><div class="eye" style="color:var(--hueso)">Quién te opera</div><h3>El doctor, sus cédulas y cómo trabaja.</h3></div></a>
<a class="door" href="/antes-de-operarte/"><span class="n">02</span><div style="display:flex;flex-direction:column;gap:12px"><div class="eye">Antes de operarte</div><h3>Los contras, los riesgos y el recorrido completo.</h3></div></a>
<a class="door" href="/procedimientos/"><span class="n">03</span><div style="display:flex;flex-direction:column;gap:12px"><div class="eye">Procedimientos</div><h3>Seis cirugías e inyectables, cada uno con su página honesta.</h3></div></a>
</div></section>
{faq_html()}
</main>'''


def procedimientos_main() -> str:
    return f'''<main>
{page_hero("Procedimientos", "Seis cirugías e inyectables, <em>un criterio.</em>", "Dos cirugías son la insignia del doctor; además de contorno corporal y revisión, ofrecemos tratamientos inyectables en consultorio. Todos tienen su página con para quién sí, para quién no, sus contras, sus riesgos y su recuperación.")}
{stars_html()}
<section class="wrap sec" style="padding-top:clamp(48px,6cqi,88px)"><div class="eye b" style="margin-bottom:20px">También</div><div class="pl rule"><a href="/lipo-360-cdmx/"><b>03</b><span class="n">Lipo 360 y LipoHD</span><span class="d">Contorno del torso, por proporción &nbsp;→</span></a><a href="/abdominoplastia-cdmx/"><b>04</b><span class="n">Abdominoplastia</span><span class="d">Cuando piel y pared abdominal ya no responden &nbsp;→</span></a><a href="/mommy-makeover-cdmx/"><b>05</b><span class="n">Mommy makeover</span><span class="d">Un solo plan después de la maternidad &nbsp;→</span></a><a href="/cirugia-de-revision-cdmx/"><b>06</b><span class="n">Cirugía de revisión</span><span class="d">Segunda opinión y corrección &nbsp;→</span></a></div><div class="eye b" style="margin:48px 0 20px">No quirúrgico · En consultorio</div><div class="pl rule"><a href="/inyectables-cdmx/"><b>07</b><span class="n">Inyectables</span><span class="d">Toxina botulínica, ácido hialurónico y bioestimuladores &nbsp;→</span></a></div>
<div class="row" style="margin-top:56px;gap:24px 56px;align-items:center;justify-content:space-between"><p class="lead">¿No sabes cuál es la tuya? No tienes por qué saberlo: eso se decide en la valoración.</p><a class="pill" href="/valoracion/">Agenda tu valoración</a></div></section>
</main>'''


def proc_main(key: str) -> str:
    d = DATA[key]
    page = PAGES[key]
    si = "".join(f"<li><span>{e(t)}</span></li>" for t in d["si"])
    no = "".join(f"<li><span>{e(t)}</span></li>" for t in d["no"])
    con = "".join(f"<li>{e(t)}</li>" for t in d["con"])
    risk = "".join(f"<li>{e(t)}</li>" for t in d["risk"])
    tl = "".join(f"<li><b>{e(a)}</b>{e(b)}</li>" for a, b in d.get("tl", TL_DEFAULT))
    qs = "".join(f"<li><span>{e(t)}</span></li>" for t in d["q"])
    nxt = "".join(
        f'<a class="pill o" href="{path}">{e(name)}</a>'
        for k, name, path in PROCS
        if k != key
    )
    related = [
        (slug, POSTS[slug]["t"])
        for slug, post in POSTS.items()
        if post["proc"][0] == page["path"]
    ]
    blog = ""
    if related:
        links = "".join(
            f'<a class="more" href="/blog/{slug}/" style="padding:6px 0">{e(title)}</a>'
            for slug, title in related
        )
        blog = f'<div class="row" style="gap:8px 28px;margin-top:24px;align-items:baseline"><span class="eye">Para leer</span>{links}</div>'
    cases_label = "Ver casos de inyectables" if key == "inyectables" else "Ver casos de esta cirugía"
    return f'''<main>
<header style="position:relative;overflow:hidden;border-bottom:1px solid var(--linea)"><div class="navspace"></div><div class="wrap row" style="padding-top:clamp(40px,6cqi,88px);gap:32px 56px;align-items:flex-end;justify-content:space-between;position:relative">
<div style="flex:1.6 1 420px;min-width:0;display:flex;flex-direction:column;gap:24px;padding-bottom:clamp(40px,6cqi,80px)"><a class="more" href="/procedimientos/" style="padding:0;color:var(--gris)">← Todos los procedimientos</a><div class="eye b">{e(d["eye"])}</div><h1>{d["name"]}</h1><p class="lead">{e(d["line"])}</p></div></div></header>
<div class="wrap sec" style="padding-top:36px;display:flex;flex-direction:column;gap:clamp(64px,8cqi,112px)">
<div style="display:flex;flex-direction:column;gap:20px"><p class="note">Contenido médico de muestra: debe validarlo el doctor antes de publicarse.</p>
<div class="row two rule" style="border-bottom:1px solid var(--linea)"><div><div class="eye" style="color:var(--hueso)">Para quién sí</div><ul class="bul">{si}</ul></div><div><div class="eye" style="color:var(--perla)">Para quién no</div><ul class="bul">{no}</ul></div></div></div>
<section style="display:flex;flex-direction:column;gap:36px"><div style="display:flex;flex-direction:column;gap:18px"><div class="eye b">Lo que no te van a decir</div><h2>Los contras, <em>sin letras chiquitas.</em></h2></div><ol class="cons">{con}</ol></section>
<section style="display:flex;flex-direction:column;gap:22px"><div class="eye b">Riesgos que se revisan contigo</div><ul class="row risk">{risk}</ul><p class="lead">Ningún procedimiento médico está libre de riesgo. En la valoración se habla de cada uno, de qué tan frecuente es y de qué se hace para reducirlo.</p></section>
<section style="display:flex;flex-direction:column;gap:36px"><h2>La <em>recuperación</em>, por etapas.</h2><ol class="row tl">{tl}</ol></section>
<section class="row" style="gap:36px 72px;align-items:flex-end"><div style="flex:1.3 1 420px;min-width:0;display:flex;flex-direction:column;gap:18px"><div class="eye b">Pregúntalo en tu valoración</div><ul class="bul rule">{qs}</ul></div><div style="flex:1 1 300px;display:flex;flex-direction:column;gap:14px;align-items:flex-start"><a class="pill" href="/valoracion/">Agenda tu valoración</a><a class="more" href="/resultados/?f={d["f"]}">{cases_label}</a></div></section>
<section style="display:flex;flex-direction:column;gap:18px"><div class="eye">Otros procedimientos</div><div class="row nextp">{nxt}</div>{blog}</section>
</div>
</main>'''


def resultados_main() -> str:
    filters = "".join(
        f'<button class="chip" type="button" data-filter="{key}" aria-pressed="{"true" if key == "todos" else "false"}">{e(label)}</button>'
        for key, label in FIL
    )
    cards = []
    for i, (f, title, desc, img) in enumerate(CASES, start=1):
        if img:
            media = (
                picture(f"{img}-antes.jpg", f"Antes: {title}", 640, 740)
                + picture(f"{img}-despues.jpg", f"Después: {title}", 640, 740)
            )
            eye = f"Caso {i:02d}"
            text = desc
        else:
            media = '<div class="ph">Antes</div><div class="ph">Después</div>'
            eye = f"Caso {i:02d} · en documentación"
            text = "Caso en documentación clínica · Próximamente"
        cards.append(
            f'<article class="case" data-f="{f}"><div class="duo">{media}</div><div class="eye">{eye}</div><h3>{e(title)}</h3><p>{e(text)}</p></article>'
        )
    return f'''<main>
{page_hero("Resultados", "Antes y después, <em>con contexto.</em>", "Cada caso dice qué se hizo, cuánto tiempo pasó y qué buscaba la persona.")}
<div class="wrap sec" style="padding-top:36px;display:flex;flex-direction:column;gap:48px">
<div style="display:flex;flex-direction:column;gap:18px"><div class="row" id="filters" style="gap:10px" role="group" aria-label="Filtrar por cirugía">{filters}</div>
<p style="font-size:13px;color:var(--gris);border:1px dashed var(--linea);padding:10px 18px;align-self:flex-start">Casos con fotografía: pacientes reales del Dr. Mauricio Padilla. Los resultados varían en cada persona. Las categorías marcadas como «en documentación» se actualizarán conforme se autoricen nuevos casos.</p></div>
<div class="cases" id="cases">{"".join(cards)}</div>
<section style="display:flex;flex-direction:column;gap:36px;margin-top:40px"><h2>Cómo leer un antes y <em>después.</em></h2><ul class="row read" style="gap:28px 40px"><li><b>Misma luz y postura</b>Si cambian, la foto engaña aunque nadie lo quiera.</li><li><b>El tiempo importa</b>A las pocas semanas hay inflamación. Busca casos con meses de evolución.</li><li><b>Un cuerpo parecido al tuyo</b>El mejor caso para comparar es el que empezó donde tú estás.</li><li><b>Sin retoque</b>Aquí solo se empareja el encuadre. Nada de piel ni silueta.</li></ul></section>
<div><a class="pill" href="/valoracion/">Agenda tu valoración</a></div>
</div>
</main>'''


def doctor_main() -> str:
    extra = f'<div style="flex:1 1 240px;max-width:360px;align-self:flex-end;position:relative"><div class="glow" style="inset:-4% -34% 6% -34%"></div>{picture("dr-de-pie.png", "Dr. Mauricio Padilla, de pie y de traje", 688, 1608, cls="cut", lazy=False, fetchpriority="high")}</div>'
    return f'''<main>
{page_hero("Quién te opera", "Dr. Mauricio <em>Padilla</em>", "Cirujano plástico certificado. Blefaroplastia, cirugía mamaria y contorno corporal.", extra)}
<section style="background:var(--carbon);border-bottom:1px solid var(--linea)"><div class="wrap sec">
<div class="manif">
<div class="eye b">Manifiesto</div>
<p>Creo que un cuerpo no se corrige: se entiende.</p>
<p>Que antes del bisturí va el criterio, y antes del criterio, escucharte.</p>
<p>No vendo cirugías. Propongo planes. Y cuando algo no vale la pena, te lo digo.</p>
<p>No creo en los resultados que se notan desde lejos. Creo en los que nadie sabe explicar y todos perciben.</p>
<p>Creo que la recuperación empieza semanas antes: en cómo duermes, qué comes y cómo llegas.</p>
<p>Que la excelencia vive en lo que casi nadie ve: la cicatriz, la proporción, el detalle.</p>
<p>Tu cuerpo no es una tendencia. Es tu inversión más larga.</p>
<p class="close">Trátala con el <u>estándar</u> más alto.</p>
<div class="sig">— Dr. Mauricio Padilla</div>
</div>
</div></section>
<section class="wrap row sec" style="gap:56px 88px;align-items:center">
<div style="flex:1 1 300px;max-width:440px"><div class="marks">{picture("dr-consulta.jpg", "El doctor en uniforme quirúrgico, con un calibrador en las manos", 680, 870, cls="shot bw")}</div></div>
<div style="flex:1.4 1 440px;min-width:0;display:flex;flex-direction:column;gap:26px"><div class="eye b">Credenciales</div><h2>Lo que puedes <em>verificar.</em></h2>
<dl class="facts2 rule"><div><dt>CÉDULAS</dt><dd>Profesional 9536085 · Especialidad 14533178</dd></div><div><dt>FORMACIÓN</dt><dd>Médico Cirujano, Universidad Anáhuac México Norte<br>Cirugía Plástica, Reconstructiva y Estética, Universidad Simón Bolívar, Colombia</dd></div><div><dt>CERTIFICACIÓN</dt><dd>Consejo Mexicano de Cirugía Plástica, Estética y Reconstructiva · certificado n.º 2544</dd></div><div><dt>EXPERIENCIA</dt><dd>10 años de práctica · más de 1,500 cirugías</dd></div><div><dt>CIRUGÍAS</dt><dd>Más de 700 estéticas<br>Más de 400 corporales combinadas<br>Más de 300 mamarias</dd></div><div><dt>OPERA EN</dt><dd>Novics Health Specialist y Hospital Ángeles Pedregal</dd></div><div><dt>CONSULTA</dt><dd>Lafontaine 73, piso 3, Polanco · presencial y videoconsulta</dd></div></dl></div>
</section>
<section style="background:var(--carbon)"><div class="wrap row sec" style="gap:56px 88px;align-items:center">
<div style="flex:1.4 1 440px;min-width:0;display:flex;flex-direction:column;gap:26px"><div class="eye b">Así es una consulta conmigo</div><h2>Antes del bisturí va el <em>criterio.</em></h2>
<ol class="how2 rule"><li>Empiezo por entenderte, no por ofrecerte algo.</li><li>Veo tu cuerpo como un todo, no por zonas.</li><li>Te explico qué tiene sentido y qué no vale la pena.</li><li>Propongo un plan integral, no cambios aislados.</li><li>Decido contigo, desde el criterio médico.</li></ol></div>
<div style="flex:1 1 280px;max-width:400px"><div class="marks">{picture("dr-quirofano.jpg", "El doctor operando, con lupas y lámpara frontal", 705, 990, cls="shot bw")}</div></div>
</div></section>
<section class="wrap row sec" style="gap:40px 88px">
<div style="flex:1 1 340px;min-width:0;display:flex;flex-direction:column;gap:24px;align-items:flex-start"><div class="eye b">Para comparar</div><h2>Compárame. <em>En serio.</em></h2><p class="lead">Seis cosas que deberías revisar de cualquier cirujano antes de operarte. Incluido yo.</p><a class="pill" href="/valoracion/">Agenda tu valoración</a></div>
<ol class="how2 rule" style="flex:1.5 1 480px;min-width:0"><li>Su cédula de especialidad aparece en el Registro Nacional de Profesionistas.</li><li>Está certificado por el consejo de su especialidad.</li><li>Opera en un hospital, con anestesiólogo certificado.</li><li>Te muestra casos parecidos al tuyo y te dice cuánto tiempo llevan.</li><li>Te explica riesgos y contras sin que se los pidas.</li><li>Es capaz de decirte que no.</li></ol>
</section>
</main>'''


def antes_main() -> str:
    return f'''<main>
{page_hero("Antes de operarte", "Lo que casi nadie pone en su <em>página.</em>", "Contras, tiempos y preguntas incómodas. Léelo con calma antes de decidir.")}
<section class="wrap sec"><div class="row head"><div style="display:flex;flex-direction:column;gap:18px"><div class="eye b">Los contras</div><h2>Una buena cirugía a veces empieza con un <em>no.</em></h2></div><a class="more" href="/procedimientos/">Cada cirugía tiene su página de contras</a></div>
<div class="rule"><div class="con"><b>01</b><h3>No es una forma de bajar de peso.</h3><p>La lipoescultura moldea; no sustituye hábitos. Si todavía estás lejos de un peso estable, te lo voy a decir.</p></div><div class="con"><b>02</b><h3>La recuperación es la mitad del resultado.</h3><p>Faja, reposo, drenajes y semanas sin entrenar. Si hoy no puedes darle ese tiempo, conviene esperar.</p></div><div class="con"><b>03</b><h3>Toda cirugía deja cicatriz.</h3><p>Se planea dónde queda y cómo se cuida, pero existe. Antes de operarte debes saber cuál será la tuya.</p></div><div class="con"><b>04</b><h3>Hay riesgos, y se hablan uno por uno.</h3><p>Asimetrías, irregularidades, acumulación de líquido, cambios de sensibilidad. En tu valoración no se omite ninguno.</p></div></div></section>
<section style="background:var(--carbon)"><div class="wrap sec"><div class="row head"><div style="display:flex;flex-direction:column;gap:18px"><div class="eye b">El recorrido</div><h2>Del primer mensaje a tu <em>recuperación.</em></h2></div></div>
<ol class="row steps"><li><span>01</span><h3>Valoración</h3><p>Presencial o por videoconsulta. Empieza por lo que buscas y lo que necesitas.</p></li><li><span>02</span><h3>Tu plan por escrito</h3><p>Qué se hace, qué no, tiempos y costos. Sin letras chiquitas.</p></li><li><span>03</span><h3>Preparación</h3><p>Sueño, estrés y suplementación: la recuperación empieza antes.</p></li><li><span>04</span><h3>Cirugía</h3><p>En hospital, con el equipo que conociste en tu plan.</p></li><li><span>05</span><h3>Recuperación acompañada</h3><p>Guía semana a semana y un teléfono directo.</p></li></ol></div></section>
{faq_html()}
</main>'''


def valoracion_main() -> str:
    extra = f'<div style="flex:1 1 240px;max-width:360px;align-self:flex-end;position:relative"><div class="glow" style="inset:-4% -34% 6% -34%"></div>{picture("dr-retrato.png", "Dr. Mauricio Padilla", 920, 1682, cls="cut", lazy=False, fetchpriority="high")}</div>'
    motivos = "".join(
        f'<label><input type="radio" name="motivo" value="{e(w["m"])}"{" checked" if i == 0 else ""}>{e(w["m"])}</label>'
        for i, w in enumerate(WHO)
    )
    motivos += '<label><input type="radio" name="motivo" value="Otra cosa">Otra cosa</label>'
    return f'''<main>
{page_hero("Valoración", "Empecemos por <em>escucharte.</em>", "Cuéntame qué buscas. La valoración termina con un plan por escrito, también cuando la respuesta es no operarte.", extra)}
<div class="wrap row sec" style="padding-top:48px;gap:40px 72px;align-items:flex-start">
<form class="form" id="form" novalidate>
<label for="f-nombre">Tu nombre<input id="f-nombre" name="nombre" autocomplete="name" required></label>
<fieldset style="border:0;padding:0;margin:0"><legend class="eye" style="padding:0;margin-bottom:12px">Qué te trae</legend><div class="row opt" id="f-motivo">{motivos}</div></fieldset>
<fieldset style="border:0;padding:0;margin:0"><legend class="eye" style="padding:0;margin-bottom:12px">Cómo prefieres la valoración</legend><div class="row opt"><label><input type="radio" name="modo" value="Presencial en Polanco" checked>Presencial en Polanco</label><label><input type="radio" name="modo" value="Videoconsulta">Videoconsulta</label></div></fieldset>
<label for="f-msg">Cuéntame lo que quieras (opcional)<textarea id="f-msg" name="msg"></textarea></label>
<div class="err" id="f-err" role="alert" hidden>Escribe tu nombre para poder enviar el mensaje.</div>
<div style="display:flex;flex-direction:column;gap:12px;align-items:flex-start"><button class="pill" type="submit">Enviar por WhatsApp</button><span style="font-size:13px;color:var(--gris)">Se abre WhatsApp con tu mensaje ya escrito al +52 55 7422 9095. Tú decides si lo envías.</span></div>
<div id="f-ok" role="status" hidden class="rule" style="padding-top:20px"><b id="f-ok-t" style="font:300 26px/1.2 var(--serif)"></b><p style="color:var(--gris);margin:8px 0 16px">Tu mensaje ya está escrito. Si WhatsApp no se abrió solo, ábrelo desde aquí y presiona enviar.</p><a class="pill o" id="f-wa" href="https://wa.me/525574229095">Abrir WhatsApp</a></div>
</form>
<div class="side" style="flex:1 1 300px;min-width:0">
<div><div class="eye">Qué pasa después</div>01 · Te respondemos por WhatsApp para acordar día y hora.<br>02 · En la valoración se revisa lo que buscas y lo que necesitas.<br>03 · Recibes tu plan por escrito, con contras y costos.</div>
<div><div class="eye">Consultorio</div>Lafontaine 73, piso 3, Polanco, CDMX<br>+52 55 7422 9095</div>
<div style="border-bottom:1px solid var(--linea)"><div class="eye">Trae contigo</div>Tus dudas por escrito, estudios recientes si los tienes y, si ya te operaste, lo que sepas de esa cirugía.</div>
</div>
</div>
</main>'''


def blog_main() -> str:
    return '''<main>
''' + page_hero("Blog", "Antes de decidir, <em>infórmate.</em>", "Guías claras sobre cirugía de párpados, cirugía mamaria y contorno corporal, para que llegues a tu valoración con mejores preguntas.") + '''
<section class="wrap sec blog" style="padding-top:clamp(40px,5cqi,72px)"><div class="pl rule"><a href="/blog/blefaroplastia-recuperacion/"><b>01</b><span class="n">Recuperación de una blefaroplastia: qué esperar en cada etapa</span><span class="d">Párpados · 4 min &nbsp;→</span></a><a href="/blog/aumento-reduccion-o-correccion-mamaria/"><b>02</b><span class="n">Aumento, reducción o corrección mamaria: en qué se diferencian</span><span class="d">Mama · 4 min &nbsp;→</span></a><a href="/blog/como-elegir-cirujano-plastico/"><b>03</b><span class="n">Cómo elegir cirujano plástico en CDMX: seis cosas que puedes verificar</span><span class="d">Decidir · 3 min &nbsp;→</span></a><div class="soon"><b>04</b><span class="n">¿Blefaroplastia o tratamientos sin cirugía? Cómo saber qué necesitas</span><span class="d">Párpados · Próximamente</span></div><div class="soon"><b>05</b><span class="n">Diez preguntas para llevar a tu valoración de cirugía mamaria</span><span class="d">Mama · Próximamente</span></div><div class="soon"><b>06</b><span class="n">Lipo o abdominoplastia: cuál corresponde a cada caso</span><span class="d">Contorno · Próximamente</span></div></div>
<div class="row" style="margin-top:56px;gap:24px 56px;align-items:center;justify-content:space-between"><p class="lead">¿Tienes una duda que no está aquí? En la valoración se responde con tu caso enfrente.</p><a class="pill" href="/valoracion/">Agenda tu valoración</a></div></section>
</main>'''


def post_main(slug: str) -> str:
    p = POSTS[slug]
    body = []
    for title, blocks in p["body"]:
        body.append(f"<h2>{e(title)}</h2>")
        for block in blocks:
            if isinstance(block, list):
                body.append("<ul>" + "".join(f"<li>{e(item)}</li>" for item in block) + "</ul>")
            else:
                body.append(f"<p>{e(block)}</p>")
    return f'''<main>
<header style="position:relative;overflow:hidden;border-bottom:1px solid var(--linea)"><div class="navspace"></div><div class="wrap row" style="padding-top:clamp(40px,6cqi,88px);gap:32px 56px;align-items:flex-end;justify-content:space-between;position:relative">
<div style="flex:1.6 1 420px;min-width:0;display:flex;flex-direction:column;gap:24px;padding-bottom:clamp(40px,6cqi,80px)"><a class="more" href="/blog/" style="padding:0;color:var(--gris)">← Todos los artículos</a><div class="eye b">{e(p["cat"])} · {p["read"]} min de lectura</div><h1 style="font-size:clamp(34px,5cqi,68px);line-height:1.04">{e(p["t"])}</h1><p class="lead" style="max-width:640px">{e(p["lead"])}</p></div></div></header>
<section class="wrap sec" style="padding-top:clamp(32px,4cqi,56px)"><p style="font-size:13px;color:var(--gris);border:1px dashed var(--linea);padding:10px 18px;display:inline-block;margin-bottom:28px">Borrador: el contenido médico debe revisarlo y firmarlo el doctor antes de publicarse.</p>
<article class="post">{"".join(body)}</article>
<div class="rule" style="margin-top:56px;padding-top:28px;display:flex;flex-direction:column;gap:18px;max-width:760px"><div class="eye">Por el Dr. Mauricio Padilla · Cirujano plástico · Céd. esp. 14533178</div><div class="row" style="gap:12px"><a class="pill o" href="{p["proc"][0]}">{e(p["proc"][1])}</a><a class="pill" href="/valoracion/">Agenda tu valoración</a></div></div></section>
</main>'''


def render(page_key: str) -> str:
    page = PAGES[page_key]
    if page_key == "inicio":
        main = home_main()
    elif page_key == "procedimientos":
        main = procedimientos_main()
    elif page.get("proc"):
        main = proc_main(page["proc"])
    elif page_key == "resultados":
        main = resultados_main()
    elif page_key == "doctor":
        main = doctor_main()
    elif page_key == "antes-de-operarte":
        main = antes_main()
    elif page_key == "valoracion":
        main = valoracion_main()
    elif page_key == "blog":
        main = blog_main()
    elif page.get("post"):
        main = post_main(page["post"])
    else:
        raise ValueError(page_key)
    return chrome(page_key, main)


def main() -> None:
    for key, page in PAGES.items():
        dest = ROOT / page["file"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render(key), encoding="utf-8")
        print("wrote", dest.relative_to(ROOT))


if __name__ == "__main__":
    main()
