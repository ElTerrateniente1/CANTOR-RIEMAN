from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, ListFlowable, ListItem, PageBreak

ss = getSampleStyleSheet()
H1 = ParagraphStyle('H1', parent=ss['Title'], fontSize=20, spaceAfter=6, textColor=colors.HexColor('#12355b'))
H2 = ParagraphStyle('H2', parent=ss['Heading2'], fontSize=14, spaceBefore=14, spaceAfter=6, textColor=colors.HexColor('#12355b'))
H3 = ParagraphStyle('H3', parent=ss['Heading3'], fontSize=11, spaceBefore=8, spaceAfter=3)
B = ParagraphStyle('B', parent=ss['BodyText'], fontSize=10, leading=14)
S = ParagraphStyle('S', parent=B, fontSize=9, textColor=colors.HexColor('#555555'))

def bl(items):
    return ListFlowable([ListItem(Paragraph(i, B), leftIndent=12) for i in items], bulletType='bullet', start='•', leftIndent=14)

def tabla(rows, widths):
    t = Table([[Paragraph(c, B) for c in r] for r in rows], colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dbe6f3')),
        ('GRID',(0,0),(-1,-1),0.4,colors.grey),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
    return t

E = []
E += [Paragraph('Guía de preparación: entrevista de ventas ejecutivas +Móvil (PH)', H1),
      Paragraph('Preparada para Kevin · Ventas en Propiedad Horizontal (PH), Panamá', S), Spacer(1,8)]

E += [Paragraph('Avisos y supuestos', H2), bl([
 'El repositorio <b>no contiene información sobre tus habilidades de ventas</b>: solo material sobre Cantor, Riemann, Cauchy y Weierstrass. Lo que se infiere (orden de ideas, uso de fuentes, guiones orales) es una inferencia débil y de otro ámbito.',
 '<b>PH = Propiedad Horizontal</b>: régimen legal panameño de edificios y residenciales (Ley 31 de 2010). Esto se confirma por conocimiento general; no se consultó ningún mapa.',
 'No se verificaron los productos, precios, coberturas ni políticas actuales de +Móvil. Confírmalos en su web oficial y con quien te contactó antes de citarlos.',
 'Se desconoce el formato exacto de tu entrevista (individual, grupal, con rol-play). Pregunta.'])]

E += [Paragraph('1. Qué implica vender en PH', H2), bl([
 'Venta residencial consultiva en edificios: stands en el lobby, activaciones, visitas puerta a puerta y referidos entre vecinos.',
 'Normalmente se requiere <b>permiso de la administración o junta directiva</b>. Respeta horarios, normas del edificio y la decisión de quien no quiere ser visitado.',
 'El cliente es una familia o persona sola. Decide rápido por precio, estabilidad del servicio e instalación sencilla.',
 'Se evalúa: descubrimiento de necesidades, propuesta de valor, manejo de objeciones, cierre, constancia y trato respetuoso.'])]

E += [Paragraph('2. Cómo vestir', H2), bl([
 '<b>Base:</b> camisa o polo de manga larga o corta limpia y planchada, pantalón de vestir oscuro, zapatos cerrados limpios. Una camisa de repuesto si hay trayecto largo.',
 '<b>Saco/corbata:</b> opcionales; en clima caluroso llévalos y decide al llegar. Mejor sobrevestido que informal.',
 '<b>Detalles:</b> barba y uñas cuidadas, poco perfume, sin accesorios llamativos, celular en silencio.',
 '<b>Si hay actividad en campo o stand:</b> pregunta si usan uniforme o camiseta de la marca; si no, mantén el estilo anterior con calzado cómodo.',
 'Llega 15 minutos antes. Lleva copias del CV, libreta y bolígrafo.'])]

E += [Paragraph('3. Preparación previa', H2), bl([
 'Investiga +Móvil: planes de internet, TV y móvil, cobertura, promociones, canales de atención y competidores (Tigo, Claro, otros). Cita un dato concreto verificado.',
 'Prepara <b>3 historias STAR</b> (Situación, Tarea, Acción, Resultado) con números reales. Una debe mostrar persuasión y otra resiliencia ante un "no".',
 'Ensaya en voz alta con alguien. Practica un pitch de 60 segundos de ti mismo y un "véndeme algo" de 2 minutos.',
 'Si no tienes experiencia en ventas, dilo con honestidad y apóyate en logros equivalentes (convencer, sostener un proyecto, atender público). No inventes cifras.'])]

E += [Paragraph('4. Preguntas probables y cómo responder', H2)]
qa = [['Pregunta','Cómo responder'],
['Cuéntame de ti.','60 segundos: quién eres, qué sabes hacer, por qué ventas. Sin historia de vida.'],
['¿Por qué +Móvil y por qué PH?','Un dato real de la empresa, y que te gusta el trato directo con familias y la meta clara.'],
['Tu mayor logro.','STAR con resultado medible.'],
['Tu mayor debilidad.','Una real, con lo que haces para corregirla.'],
['Véndeme este plan/celular.','Pregunta primero: ¿cuántas personas viven en casa? ¿qué proveedor tiene? ¿qué le falla? Luego beneficio, objeción y cierre.'],
['«Ya tengo Tigo/Claro/otro».','No hables mal del competidor. Pregunta qué le funciona y qué no; compara con hechos; ofrece comparar su factura sin compromiso.'],
['«Es muy caro».','Valida, pregunta contra qué compara, pasa de precio a valor (qué incluye, qué ahorra), ofrece alternativa de plan.'],
['«Lo consulto con mi pareja».','Pregunta qué duda concreta queda; propón una cita con ambos o un seguimiento con fecha.'],
['«No tengo tiempo».','Respeta; pide 2 minutos o deja tarjeta y agenda un momento mejor.'],
['¿Cómo cierras?','Cierre por alternativas: «¿Lo instalamos esta semana o la próxima?».'],
['¿Cómo trabajas con metas y comisión?','Disciplina diaria: contactos, citas, propuestas, cierres. Analiza tu embudo y ajusta.'],
['Si no cumples la meta del mes.','Revisas dónde se cae el embudo, pides retroalimentación y cambias una variable.'],
['Un «no» difícil.','Muestra aprendizaje y volver a intentar con respeto.'],
['Un cliente enojado.','Escuchar, no discutir, resolver o escalar, dar seguimiento.']]
E += [tabla(qa,[5.5*cm,12*cm])]

E += [Paragraph('5. Preguntas que debes hacer tú', H2), bl([
 '¿La prospección es propia o hay edificios/zonas asignadas?',
 '¿Cómo se gestionan los permisos con las administraciones de los PH?',
 '¿Cuál es la estructura de compensación (fijo, variable, comisión) y la meta mensual típica?',
 '¿Cómo es la capacitación y el acompañamiento inicial?',
 '¿Qué distingue a sus mejores ejecutivos?',
 '¿Cuáles son los siguientes pasos y los plazos?'])]
E += [Paragraph('Evita preguntar primero por vacaciones u horarios.', S)]

E += [Paragraph('6. Esquema de una venta en PH (para el rol-play)', H2)]
E += [tabla([['Etapa','Qué hacer'],
 ['1. Apertura','Saludo, nombre, motivo breve, pedir permiso: «¿Tiene dos minutos?».'],
 ['2. Descubrimiento','Preguntas: proveedor actual, número de personas, uso (streaming, trabajo, teléfonos), qué le molesta.'],
 ['3. Propuesta','Solo lo que resuelve lo que dijo; un beneficio por cada necesidad.'],
 ['4. Objeciones','Escuchar, validar, preguntar, responder con hechos.'],
 ['5. Cierre','Alternativas y siguiente paso concreto (datos, instalación, fecha).'],
 ['6. Seguimiento','Confirmar instalación, pedir referidos de vecinos.']],[4*cm,13.5*cm])]

E += [Paragraph('7. Durante la entrevista', H2), bl([
 'Habla con calma y seguridad, con contacto visual. Escucha más de lo que hablas.',
 'Cierra la entrevista como una venta: «¿Hay algo en mi perfil que le genere dudas para este puesto?».',
 'Envía un correo de agradecimiento en las 24 horas siguientes.'])]

E += [PageBreak(), Paragraph('8. Simulación de entrevista', H2),
 Paragraph('Formato: el entrevistador hace una pregunta a la vez; Kevin responde; luego se da una nota breve (qué funcionó y qué mejorar) y se sigue.', B), Spacer(1,6),
 Paragraph('<b>Pregunta 1 (abierta en el chat):</b> «Buenos días, Kevin. Cuéntame brevemente quién eres, qué experiencia tienes y por qué quieres vender servicios de +Móvil en edificios.»', B),
 Spacer(1,6), Paragraph('Espacio para tu respuesta y notas:', S)]
t = Table([['']]*9, colWidths=[17.5*cm], rowHeights=[0.9*cm]*9)
t.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,-1),0.3,colors.grey)]))
E += [t, Spacer(1,8), Paragraph('Siguientes preguntas de la simulación: debilidad, «véndeme este plan», «ya tengo otro proveedor», «es muy caro», «lo consulto», cierre, metas y tus preguntas.', S)]

SimpleDocTemplate('Guia_Entrevista_Ventas_PH.pdf', pagesize=letter, leftMargin=2*cm, rightMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm,
    title='Guía de entrevista de ventas +Móvil (PH)', author='Kevin').build(E)
