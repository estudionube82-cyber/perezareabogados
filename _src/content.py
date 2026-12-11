# -*- coding: utf-8 -*-
# Contenido del sitio perezareabogados.com.ar (vista previa). Textos en español rioplatense.

WA = "5492346699176"
MAIL = "estudiojuridicoperezare@gmail.com"
IG = "https://www.instagram.com/perezareabogados/"
LI = "https://www.linkedin.com/in/juan-jos%C3%A9-p%C3%A9rez-ar%C3%A9-372575233/"
SITE = "https://perezareabogados.com.ar"
PSICO = "https://estudiopsicojuridico.com.ar/"

FUEROS = [
  {
    "slug": "penal", "n": "01", "name": "Derecho penal", "short": "Penal",
    "title": "Abogado penalista en CABA y Provincia de Buenos Aires | Pérez Aré Abogados",
    "desc": "Defensa penal y querella en CABA y Provincia de Buenos Aires: detenciones, citaciones a declarar, excarcelaciones y juicio. Estudio Pérez Aré, Chivilcoy.",
    "lede": "Defendemos a personas imputadas en una causa penal y representamos a víctimas que quieren ser parte del proceso.",
    "card": "Detenciones, citaciones a declarar, excarcelaciones, juicio y querella.",
    "wa": "Hola, quiero hacer una consulta por una causa penal.",
    "casos": [
      "Detenciones: intervención desde el primer momento y pedidos de excarcelación.",
      "Citaciones a declarar como imputado.",
      "Defensa durante la investigación y en el juicio.",
      "Pedidos de prisión domiciliaria y otras formas de cumplir la detención.",
      "Delitos de tránsito: lesiones y homicidio culposo.",
      "Querella: representación de la víctima o de su familia.",
    ],
    "traer": [
      "La citación, cédula o cualquier papel que te hayan dado. Lo importante es el número de causa y qué fiscalía o juzgado interviene.",
      "Tu DNI.",
      "Si hay una persona detenida: dónde está, desde cuándo y por orden de quién.",
      "Un relato ordenado de lo que pasó, con fechas y nombres.",
      "Mensajes, fotos o audios relacionados. No los borres.",
    ],
    "plazos": [
      ("Detención", "Abogado de confianza desde el primer momento", "La persona detenida puede nombrar a un abogado de confianza. Conviene que ese abogado intervenga antes de cualquier declaración.", ["CN art. 18"]),
      ("Citación", "No vayas a declarar solo", "Si te citan como imputado, tenés derecho a no declarar, y eso no se puede usar en tu contra. Primero tu abogado tiene que ver la causa.", ["CN art. 18"]),
      ("Resoluciones", "Los plazos para apelar son de pocos días", "En penal, los plazos para recurrir una resolución se cuentan en días desde la notificación. Si te notificaron algo, consultá ese mismo día.", []),
    ],
  },
  {
    "slug": "laboral", "n": "02", "name": "Laboral: despidos y accidentes de trabajo", "short": "Laboral",
    "title": "Abogado laboral: despidos y accidentes de trabajo (ART) | Pérez Aré Abogados",
    "desc": "Despidos, trabajo no registrado, liquidaciones impagas y accidentes de trabajo con la ART. Comisión médica y juicio en CABA y Provincia de Buenos Aires.",
    "lede": "Trabajamos con quien perdió el trabajo o se lesionó trabajando. Del telegrama a la comisión médica y, si hace falta, al juicio.",
    "card": "Despidos, trabajo en negro, liquidaciones impagas, ART y comisión médica.",
    "wa": "Hola, quiero hacer una consulta laboral (despido o accidente de trabajo).",
    "calc": ("/calculadora-art/", "Calculadora orientativa de accidente de trabajo", "Con tu sueldo, tu edad y el porcentaje de incapacidad, un rango aproximado de la indemnización de la ART."),
    "casos_cols": [
      ("Despidos", [
        "Despido sin causa, o con una causa que no corresponde.",
        "Trabajo no registrado, o registrado con otra fecha de ingreso u otro sueldo.",
        "Liquidación final mal hecha o impaga.",
        "Intercambio de telegramas y cartas documento.",
      ]),
      ("Accidentes de trabajo y ART", [
        "Accidente en el trabajo o en el camino de ida o vuelta.",
        "Enfermedad causada por el trabajo.",
        "Trámite ante la comisión médica, donde el abogado es obligatorio.",
        "Alta médica o porcentaje de incapacidad con los que no estás de acuerdo.",
      ]),
    ],
    "traer": [
      "Recibos de sueldo. Los que tengas; si podés, los del último año.",
      "Telegramas y cartas documento, enviados y recibidos.",
      "Para un accidente: número de siniestro de la ART, estudios, certificados y el alta médica.",
      "Pruebas de que trabajabas ahí: mensajes, fotos, nombres de compañeros.",
      "DNI y CUIL.",
    ],
    "plazos": [
      ("Liquidación final", "El empleador tiene 4 días hábiles para pagar", "Desde que termina la relación, el empleador tiene 4 días hábiles para pagar la liquidación final y las indemnizaciones.", ["LCT arts. 128 y 255 bis"]),
      ("Reclamo", "Los créditos laborales prescriben a los 2 años", "Pasado ese plazo, lo que se debía ya no se puede reclamar. Cuanto antes se arma el reclamo, más fácil es probarlo.", ["LCT art. 256"]),
      ("ART", "Las acciones de la Ley de Riesgos del Trabajo, también 2 años", "Si te notificaron un dictamen de la comisión médica, el plazo para recurrirlo es corto y se cuenta en días hábiles.", ["Ley 24.557 art. 44"]),
    ],
  },
  {
    "slug": "transito", "n": "03", "name": "Accidentes de tránsito", "short": "Tránsito",
    "title": "Abogado de accidentes de tránsito en CABA y Provincia de Buenos Aires | Pérez Aré Abogados",
    "desc": "Reclamos por lesiones y daños en accidentes de tránsito: conductores, acompañantes, peatones, ciclistas y pasajeros. Mediación y juicio contra la aseguradora.",
    "lede": "Reclamamos por las lesiones y los daños de un choque o un atropello, frente al responsable y su aseguradora.",
    "card": "Lesiones de conductores, acompañantes, peatones, ciclistas y pasajeros.",
    "wa": "Hola, quiero hacer una consulta por un accidente de tránsito.",
    "calc": ("/calculadora-transito/", "Calculadora orientativa de accidente de tránsito", "Con tu edad, tus ingresos y el porcentaje de incapacidad, un rango aproximado de la incapacidad sobreviniente."),
    "casos": [
      "Lesiones como conductor, acompañante, peatón, ciclista o motociclista.",
      "Pasajeros de colectivo, taxi, remís o auto de aplicación.",
      "Daños al vehículo.",
      "Reclamo a la aseguradora del responsable, en mediación y en juicio.",
      "Fallecimiento de un familiar en un siniestro vial.",
    ],
    "traer": [
      "Datos del otro vehículo: patente, aseguradora y número de póliza si lo tenés.",
      "La denuncia policial o las actuaciones, y la denuncia que hiciste en tu seguro.",
      "Fotos del lugar y de los vehículos, y datos de testigos.",
      "Historia clínica, estudios, certificados y comprobantes de gastos: remedios, traslados, kinesiología.",
      "Si trabajás, recibos o algo que muestre tus ingresos. Si ibas o volvías del trabajo, avisanos: también puede ser un caso de ART.",
    ],
    "plazos": [
      ("Seguro", "Avisá a tu aseguradora dentro de los 3 días", "La denuncia del siniestro a tu propia compañía se hace dentro de los 3 días de conocerlo.", ["Ley 17.418 art. 46"]),
      ("Reclamo", "3 años para reclamar al responsable", "Es el plazo general para reclamar los daños. Si viajabas como pasajero de un transporte, el reclamo contra la empresa tiene un plazo de 2 años.", ["CCyC arts. 2561 y 2562"]),
      ("Antes del juicio", "Mediación obligatoria", "Antes de iniciar la demanda hay una instancia de mediación, tanto en CABA como en la Provincia.", ["Ley 26.589", "Ley 13.951 (PBA)"]),
    ],
  },
  {
    "slug": "familia", "n": "04", "name": "Familia", "short": "Familia",
    "title": "Abogado de familia: divorcio, alimentos y cuidado de los hijos | Pérez Aré Abogados",
    "desc": "Divorcio, cuota alimentaria, cuidado personal y régimen de comunicación, compensación económica y violencia familiar en CABA y Provincia de Buenos Aires.",
    "lede": "Divorcios, cuota alimentaria y acuerdos sobre los hijos. Buscamos acuerdos cuando se puede y litigamos cuando no.",
    "card": "Divorcio, cuota alimentaria, cuidado de los hijos y violencia familiar.",
    "wa": "Hola, quiero hacer una consulta de familia.",
    "casos": [
      "Divorcio, de común acuerdo o pedido por uno solo.",
      "Cuota alimentaria: fijarla, aumentarla, bajarla o cobrar lo atrasado.",
      "Cuidado personal de los hijos y régimen de comunicación.",
      "División de bienes y compensación económica.",
      "Uniones convivenciales.",
      "Violencia familiar: medidas de protección urgentes.",
    ],
    "traer": [
      "Partida de matrimonio y partidas de nacimiento de los hijos.",
      "Tu DNI.",
      "Lo que sepas de los ingresos de la otra parte: dónde trabaja, a qué se dedica.",
      "Gastos de los chicos: escuela, salud, actividades.",
      "Si hay bienes: escrituras, títulos, datos de cuentas.",
      "Si hubo violencia: denuncias anteriores, mensajes, certificados.",
    ],
    "plazos": [
      ("Alimentos", "La cuota se debe desde que se reclama", "Se debe desde la demanda, o desde el reclamo fehaciente (por ejemplo, una carta documento) si la demanda se inicia dentro de los 6 meses.", ["CCyC art. 669"]),
      ("Divorcio", "Compensación económica: 6 meses", "Se pide dentro de los 6 meses de la sentencia de divorcio. En una unión convivencial, dentro de los 6 meses del cese de la convivencia.", ["CCyC arts. 442 y 525"]),
      ("Violencia", "No hay que esperar", "Las medidas de protección se piden y se resuelven con urgencia.", []),
    ],
  },
  {
    "slug": "sucesiones", "n": "05", "name": "Sucesiones", "short": "Sucesiones",
    "title": "Abogado de sucesiones en CABA y Provincia de Buenos Aires | Pérez Aré Abogados",
    "desc": "Sucesiones con o sin testamento, declaratoria de herederos, inscripción y venta de bienes, partición y conflictos entre herederos. CABA y Provincia de Buenos Aires.",
    "lede": "Hacemos la sucesión para que los bienes queden a nombre de los herederos, o se puedan vender.",
    "card": "Declaratoria de herederos, inscripción y venta de bienes, partición.",
    "wa": "Hola, quiero hacer una consulta por una sucesión.",
    "casos": [
      "Sucesiones con o sin testamento.",
      "Inscripción de inmuebles y autos a nombre de los herederos.",
      "Venta de bienes de la sucesión.",
      "Desacuerdos entre herederos y partición.",
      "Herederos que viven lejos: el trámite se puede seguir a distancia.",
    ],
    "traer": [
      "Partida de defunción.",
      "Partidas que acrediten el parentesco: nacimiento, matrimonio.",
      "DNI de los herederos.",
      "Datos de los bienes: escrituras, títulos de autos, cuentas bancarias.",
      "El último domicilio de la persona fallecida.",
      "El testamento, si lo hay.",
    ],
    "plazos": [
      ("Juzgado", "Lo define el último domicilio", "La sucesión se inicia ante el juez del último domicilio de la persona fallecida.", ["CCyC art. 2336"]),
      ("Edicto", "30 días para presentarse", "Abierta la sucesión, se publica un edicto que cita a quienes se consideren con derecho a la herencia para que se presenten dentro de los 30 días.", ["CCyC art. 2340"]),
      ("Aceptación", "10 años para aceptar o renunciar", "El plazo es largo, pero demorar tiene costo: los bienes no se pueden vender y se acumulan impuestos y deudas.", ["CCyC art. 2288"]),
    ],
  },
]

# Notas: borradores de ejemplo, 2 por fuero. Cuerpo en HTML simple.
NOTAS = [
  {"fuero": "penal", "slug": "me-citaron-a-declarar-como-imputado", "min": 3,
   "title": "Me citaron a declarar como imputado. ¿Qué hago?",
   "desc": "Qué significa una citación como imputado, por qué no conviene ir sin abogado y qué hacer antes de la audiencia.",
   "body": """
<p>Una citación a declarar como imputado no es lo mismo que una citación como testigo. El testigo tiene la obligación de decir la verdad. El imputado, en cambio, tiene derecho a no declarar, y ese silencio no puede usarse en su contra. Lo dice la Constitución: nadie puede ser obligado a declarar contra sí mismo (art. 18).</p>
<h2>Leé bien la citación</h2>
<p>Fijate en tres datos: el número de causa, qué fiscalía o juzgado te cita y la fecha. Con eso, un abogado puede pedir acceso al expediente y saber de qué se te acusa antes de que vayas.</p>
<h2>No vayas solo</h2>
<p>Tenés derecho a elegir un abogado de confianza. Si no lo tenés, te van a asignar un defensor oficial. Lo importante es que quien te defienda haya visto la causa antes de que digas algo. A veces conviene declarar, a veces conviene presentar un escrito y a veces conviene no declarar. Eso se decide con el expediente en la mano.</p>
<h2>Mientras tanto</h2>
<ul>
<li>No borres mensajes, fotos ni audios relacionados con el hecho.</li>
<li>No hables del tema con la otra parte ni lo publiques en redes.</li>
<li>Anotá lo que recuerdes, con fechas y nombres, para la consulta.</li>
</ul>
"""},
  {"fuero": "penal", "slug": "detuvieron-a-un-familiar", "min": 3,
   "title": "Detuvieron a un familiar: los primeros pasos",
   "desc": "Qué averiguar, a quién avisar y qué papeles juntar cuando detienen a alguien de tu familia.",
   "body": """
<p>Las primeras horas después de una detención son confusas. Hay cosas concretas que la familia puede hacer.</p>
<h2>Averiguá dónde está y quién ordenó la detención</h2>
<p>Preguntá en qué comisaría o dependencia está y qué fiscalía o juzgado interviene. Con el número de causa, el abogado puede presentarse.</p>
<h2>Abogado de confianza</h2>
<p>La persona detenida puede nombrar a un abogado de confianza. Si no lo hace, interviene un defensor oficial. En cualquiera de los dos casos, lo mejor es que no declare antes de hablar con su defensor.</p>
<h2>Juntá papeles que muestren arraigo</h2>
<p>Para pedir la excarcelación, el juez va a evaluar, entre otras cosas, si hay riesgo de que la persona se fugue o entorpezca la investigación. Ayuda mostrar que tiene domicilio fijo, trabajo y familia. Juntá:</p>
<ul>
<li>DNI de la persona detenida.</li>
<li>Algún comprobante de domicilio: un servicio, un contrato de alquiler.</li>
<li>Constancia de trabajo o recibos de sueldo.</li>
<li>Partidas de nacimiento de hijos a cargo, si los tiene.</li>
</ul>
<h2>Cuidado con lo que se habla</h2>
<p>Evitá hablar del hecho con terceros o en redes. Lo que se dice puede terminar en el expediente.</p>
"""},
  {"fuero": "laboral", "slug": "me-despidieron-que-revisar", "min": 4,
   "title": "Me despidieron: qué revisar en los primeros días",
   "desc": "Cómo te tienen que comunicar el despido, qué debería incluir la liquidación final y cuánto tiempo hay para pagarla.",
   "body": """
<p>Un despido llega casi siempre por telegrama o carta documento. Si te lo dijeron de palabra, conviene pedir por escrito que aclaren tu situación. Antes de mandar nada, consultá: lo que escribas queda como prueba.</p>
<h2>Plazo de pago</h2>
<p>Desde que termina la relación, el empleador tiene 4 días hábiles para pagar la liquidación final y las indemnizaciones (Ley de Contrato de Trabajo, arts. 128 y 255 bis).</p>
<h2>Qué suele incluir la liquidación</h2>
<ul>
<li>Los días trabajados del mes.</li>
<li>Vacaciones no gozadas y aguinaldo proporcionales.</li>
<li>Si el despido es sin causa: indemnización por antigüedad y, si no te dieron preaviso, la indemnización que lo reemplaza.</li>
</ul>
<p>Cada caso tiene sus particularidades: fecha de ingreso, sueldo real, horas extra, categoría. Ahí es donde aparecen las diferencias.</p>
<h2>Firmar el recibo no es renunciar</h2>
<p>Podés firmar el recibo y cobrar lo que te pagan. Si el pago es menor a lo que corresponde, se toma como pago a cuenta del total (LCT art. 260). Distinto es firmar un acuerdo: eso sí hacelo revisar antes.</p>
<h2>Cuánto tiempo hay para reclamar</h2>
<p>Los créditos laborales prescriben a los 2 años (LCT art. 256). Es un plazo razonable, pero la prueba se pierde con el tiempo: compañeros que se van, mensajes que se borran.</p>
"""},
  {"fuero": "laboral", "slug": "accidente-de-trabajo-comision-medica", "min": 4,
   "title": "Accidente de trabajo: cómo es el trámite con la ART",
   "desc": "Denuncia, atención médica, alta y comisión médica: los pasos de un accidente de trabajo y dónde conviene tener abogado.",
   "body": """
<p>Si te lastimaste trabajando, o yendo o volviendo del trabajo por el camino habitual, la cobertura está a cargo de la ART de tu empleador (Ley 24.557, art. 6).</p>
<h2>1. La denuncia</h2>
<p>El empleador tiene que denunciar el accidente a la ART. Si no lo hace, la podés hacer vos. Pedí siempre el número de siniestro.</p>
<h2>2. Atención y salario</h2>
<p>Mientras no podés trabajar, la ART se hace cargo de la atención médica y de pagar una prestación en lugar del sueldo.</p>
<h2>3. El alta y la incapacidad</h2>
<p>Cuando la ART te da el alta, puede ser con o sin incapacidad. Si quedaste con una secuela, o no estás de acuerdo con el alta o con el porcentaje, el caso pasa por la comisión médica.</p>
<h2>4. La comisión médica</h2>
<p>En CABA y en la Provincia de Buenos Aires hay que pasar primero por la comisión médica jurisdiccional, y para eso el abogado es obligatorio (Ley 27.348). Si el dictamen no te conforma, se puede recurrir. El plazo es corto, así que consultá apenas lo recibas.</p>
<h2>Cuánto tiempo hay</h2>
<p>Las acciones de la Ley de Riesgos del Trabajo prescriben a los 2 años (art. 44). Guardá todo: estudios, certificados, turnos, recetas.</p>
"""},
  {"fuero": "transito", "slug": "choque-que-hacer-los-primeros-dias", "min": 3,
   "title": "Tuve un choque: qué hacer los primeros días",
   "desc": "Qué datos tomar, cuándo avisar a tu seguro y qué no firmar después de un accidente de tránsito.",
   "body": """
<p>Lo primero es la salud. Si te duele algo, aunque parezca leve, andá a una guardia: esa constancia es la primera prueba de la lesión.</p>
<h2>Datos que conviene tener</h2>
<ul>
<li>Patente del otro vehículo, aseguradora y número de póliza.</li>
<li>Nombre, DNI y licencia de quien manejaba.</li>
<li>Fotos del lugar, de los vehículos y de la posición en que quedaron.</li>
<li>Nombre y teléfono de testigos.</li>
</ul>
<h2>Avisá a tu seguro</h2>
<p>Tenés que denunciar el siniestro a tu aseguradora dentro de los 3 días de ocurrido (Ley de Seguros 17.418, art. 46). Hacelo aunque no hayas tenido la culpa.</p>
<h2>No firmes sin leer</h2>
<p>Puede que la aseguradora del otro te ofrezca un acuerdo rápido. Antes de firmar, hacelo revisar: un acuerdo firmado puede cerrar el reclamo por las lesiones.</p>
<h2>Guardá comprobantes</h2>
<p>Remedios, traslados, kinesiología, estudios, días sin trabajar. Todo eso se reclama, y se prueba con papeles.</p>
"""},
  {"fuero": "transito", "slug": "cuanto-tiempo-para-reclamar-un-accidente", "min": 3,
   "title": "¿Cuánto tiempo tengo para reclamar un accidente de tránsito?",
   "desc": "Los plazos para reclamar daños por un accidente de tránsito y por qué no conviene esperar.",
   "body": """
<p>El plazo general para reclamar los daños de un accidente al responsable es de 3 años desde el hecho (Código Civil y Comercial, art. 2561).</p>
<h2>Si eras pasajero</h2>
<p>Si viajabas en un colectivo, un taxi, un remís u otro transporte, el reclamo contra la empresa de transporte tiene un plazo de 2 años (art. 2562).</p>
<h2>Antes del juicio, mediación</h2>
<p>Tanto en CABA como en la Provincia de Buenos Aires, antes de iniciar la demanda hay una mediación obligatoria. Muchos casos se cierran ahí, con un acuerdo con la aseguradora.</p>
<h2>Por qué no esperar al último año</h2>
<p>Los testigos se olvidan o se mudan. Las cámaras de la zona borran sus grabaciones. Las lesiones se documentan mejor cerca del hecho. El plazo es largo, pero el reclamo se arma mejor al principio.</p>
<p class="aside">Si el accidente fue yendo o volviendo del trabajo, puede corresponder además un reclamo a la ART. Son dos caminos distintos.</p>
"""},
  {"fuero": "familia", "slug": "cuota-alimentaria-desde-cuando", "min": 3,
   "title": "Cuota alimentaria: desde cuándo se debe",
   "desc": "Quiénes deben alimentos, hasta qué edad y desde cuándo se puede cobrar la cuota.",
   "body": """
<p>Los dos progenitores tienen la obligación de mantener a sus hijos, aunque no vivan con ellos (Código Civil y Comercial, art. 658).</p>
<h2>Hasta qué edad</h2>
<p>La obligación llega hasta los 21 años. Si el hijo estudia o se capacita y eso le impide mantenerse, puede seguir hasta los 25 (art. 663).</p>
<h2>Desde cuándo</h2>
<p>La cuota se debe desde el día de la demanda. También desde el día en que se reclamó de forma fehaciente, por ejemplo con una carta documento, siempre que la demanda se inicie dentro de los 6 meses de ese reclamo (art. 669).</p>
<p>En la práctica: si no se reclama, no se genera deuda hacia atrás. Por eso no conviene esperar a "ver si arreglamos".</p>
<h2>Mientras dura el juicio</h2>
<p>Se puede pedir una cuota provisoria para cubrir los gastos mientras se resuelve el monto definitivo (art. 544).</p>
"""},
  {"fuero": "familia", "slug": "divorcio-como-es-hoy", "min": 3,
   "title": "Divorcio: cómo es hoy",
   "desc": "No hace falta causa ni acuerdo. Qué es la propuesta reguladora y el plazo de la compensación económica.",
   "body": """
<p>Desde 2015, el divorcio no necesita causa. Lo pueden pedir los dos juntos o uno solo (Código Civil y Comercial, art. 437).</p>
<h2>La propuesta</h2>
<p>Quien pide el divorcio tiene que presentar una propuesta sobre sus efectos: la vivienda, los bienes, el cuidado de los hijos, la cuota (art. 438). Si la otra parte no está de acuerdo, el divorcio sale igual, y los puntos en desacuerdo se discuten aparte.</p>
<h2>Compensación económica</h2>
<p>Si el divorcio deja a uno de los dos en una situación económica claramente peor, por ejemplo porque dejó de trabajar para ocuparse de la casa o de los hijos, puede corresponder una compensación. Se pide dentro de los 6 meses de la sentencia de divorcio (art. 442). Pasado ese plazo, no se puede pedir.</p>
<h2>Qué traer a la consulta</h2>
<ul>
<li>Partida de matrimonio y de nacimiento de los hijos.</li>
<li>Datos de los bienes: escrituras, autos, cuentas.</li>
<li>Una idea de qué acuerdos ya existen, aunque sean de palabra.</li>
</ul>
"""},
  {"fuero": "sucesiones", "slug": "como-empieza-una-sucesion", "min": 3,
   "title": "Cómo empieza una sucesión y qué papeles juntar",
   "desc": "Dónde se inicia la sucesión, qué documentación hace falta y cuáles son los primeros pasos del trámite.",
   "body": """
<p>La sucesión es el trámite judicial que permite que los bienes de una persona fallecida pasen a nombre de sus herederos. Sin ella, no se puede vender ni inscribir nada.</p>
<h2>Dónde se inicia</h2>
<p>Ante el juez del último domicilio de la persona fallecida (Código Civil y Comercial, art. 2336). Los herederos pueden vivir en otro lado: el trámite se sigue igual.</p>
<h2>Papeles para empezar</h2>
<ul>
<li>Partida de defunción.</li>
<li>Partidas que acrediten el parentesco: nacimiento, matrimonio.</li>
<li>DNI de los herederos.</li>
<li>Datos de los bienes: escrituras, títulos de autos, cuentas.</li>
<li>Testamento, si existe.</li>
</ul>
<h2>Los primeros pasos</h2>
<p>Se presenta la demanda y el juzgado ordena publicar un edicto, que cita a quienes se consideren con derecho a la herencia para que se presenten dentro de los 30 días (art. 2340). Después se dicta la declaratoria de herederos y se inscriben los bienes.</p>
<p class="aside">Para aceptar o renunciar la herencia hay 10 años (art. 2288). Pero mientras la sucesión no se hace, los bienes quedan trabados.</p>
"""},
  {"fuero": "sucesiones", "slug": "deudas-de-quien-fallecio", "min": 3,
   "title": "¿Tengo que pagar las deudas de quien falleció?",
   "desc": "Hasta dónde responde un heredero por las deudas de la persona fallecida y cuándo puede tener que pagar con sus propios bienes.",
   "body": """
<p>En general, no con tu plata. El heredero responde por las deudas de la persona fallecida solo hasta el valor de los bienes que recibe de la herencia (Código Civil y Comercial, art. 2317).</p>
<h2>Un ejemplo</h2>
<p>Si la herencia vale un millón y las deudas son dos millones, el heredero no tiene que poner el millón que falta de su bolsillo.</p>
<h2>Cuándo sí se responde con bienes propios</h2>
<p>El Código prevé casos en que el heredero pierde ese límite (art. 2321). Por ejemplo, si un acreedor lo intima judicialmente a hacer el inventario de la herencia y no lo hace dentro de los 3 meses, o si oculta o vende bienes de la sucesión de forma indebida.</p>
<h2>Qué hacer</h2>
<ul>
<li>No pagues deudas de la persona fallecida con tu dinero antes de consultar.</li>
<li>Si te llega una intimación de un acreedor, consultá enseguida por el plazo de 3 meses.</li>
<li>Guardá los resúmenes y avisos de deuda que lleguen al domicilio.</li>
</ul>
"""},
]

FORM = "https://docs.google.com/forms/d/e/1FAIpQLScoIMrRjLfTHnq2oZt1l8ixjAKGJv8gy3UeQBbtg_SwzvR-KA/viewform"

# Calculadoras: constantes legales. Verificar cada semestre (marzo y septiembre).
# Res. SRT 39/2026 (RESOL-2026-39-APN-SRT#MCH, B.O. 02/09/2026), vigente 01/09/2026 a 28/02/2027.
# https://www.boletinoficial.gob.ar/detalleAviso/primera/346792/20260902
ART_PISO = {
  "norma": "Res. SRT 39/2026",
  "bo": "02/09/2026",
  "desde": "01/09/2026",
  "hasta": "28/02/2027",
  "piso_ilp": 114354110,          # art. 2: art. 14 ap. 2 a) y b) LRT, por el % de ILP; art. 3: art. 15 ap. 2 (total)
  "adic_parcial": 50824055,       # art. 1: art. 11 ap. 4 a) LRT (incapacidad > 50 % y < 66 %)
  "adic_total": 63530069,         # art. 1: art. 11 ap. 4 b) LRT (incapacidad total)
  "min_art3_total": 21656176,     # art. 4: mínimo del art. 3 Ley 26.773 en incapacidad total
}
