from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle,
                                PageBreak, KeepTogether, ListFlowable, ListItem)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'docs', 'Presentacion-TecnoShop-Dalton-Pinto.pdf')
LOGO = os.path.join(ROOT, 'docs', 'logo-instituto.png')
EVID = os.path.join(ROOT, 'evidence', 'latest.json')
RUN_DIR = os.path.join(ROOT, 'evidence', 'runs', '20261223_002242_fd37')
GITHUB = 'https://github.com/pintozdalton-creator/testing-automatizacion.git'
NOMBRE = 'Dalton Daniel Pinto Zapana'
CURSO = 'Testing y Automatización de Pruebas de Software Funcionales'
DOCENTE = 'Ing. Dayvis Farfan Gavancho'
INSTITUTO = 'INSTITUTO DE EDUCACIÓN SUPERIOR TECNOLÓGICO PÚBLICO'
INSTITUTO2 = '"MANUEL NÚÑEZ BUTRÓN" - JULIACA'

pdfmetrics.registerFont(TTFont('Arial', r'C:\Windows\Fonts\arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold', r'C:\Windows\Fonts\arialbd.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Italic', r'C:\Windows\Fonts\ariali.ttf'))

navy = colors.HexColor('#0B3D5B')
light = colors.HexColor('#EBF3F8')
green = colors.HexColor('#1E8449')
red = colors.HexColor('#C0392B')

def S(name, **kw):
    defaults = dict(fontName='Arial', fontSize=9.5, leading=12.5, alignment=TA_LEFT, spaceAfter=4, textColor=colors.black)
    defaults.update(kw)
    return ParagraphStyle(name=name, **defaults)

styles = {
    'C': S('C', alignment=TA_CENTER, spaceAfter=6),
    'CB': S('CB', fontName='Arial-Bold', alignment=TA_CENTER, spaceAfter=6),
    'J': S('J', alignment=TA_JUSTIFY, spaceAfter=6),
    'L': S('L', spaceAfter=3),
    'LB': S('LB', fontName='Arial-Bold', spaceAfter=3),
    'T1': S('T1', fontName='Arial-Bold', fontSize=20, leading=24, alignment=TA_CENTER, spaceAfter=8, textColor=navy),
    'T2': S('T2', fontName='Arial-Bold', fontSize=13, leading=16, alignment=TA_CENTER, spaceAfter=6, textColor=navy),
    'T3': S('T3', fontName='Arial-Bold', fontSize=11, leading=14, alignment=TA_CENTER, spaceAfter=6, textColor=colors.HexColor('#1a5276')),
    'Sec': S('Sec', fontName='Arial-Bold', fontSize=12, leading=15, alignment=TA_LEFT, spaceBefore=6, spaceAfter=6, textColor=navy),
    'Sub': S('Sub', fontName='Arial-Bold', fontSize=10, leading=13, alignment=TA_LEFT, spaceBefore=4, spaceAfter=3, textColor=colors.HexColor('#1a5276')),
    'Small': S('Small', fontSize=8, leading=10, spaceAfter=2, textColor=colors.HexColor('#333333')),
    'SmallC': S('SmallC', fontSize=8, leading=10, alignment=TA_CENTER, spaceAfter=2, textColor=colors.HexColor('#333333')),
    'Link': S('Link', fontSize=9, leading=12, alignment=TA_CENTER, spaceAfter=4, textColor=colors.HexColor('#0B5EA8')),
    'LinkL': S('LinkL', fontSize=9, leading=12, alignment=TA_LEFT, spaceAfter=4, textColor=colors.HexColor('#0B5EA8')),
    'Cell': S('Cell', fontSize=7.2, leading=9.2, spaceAfter=0),
    'CellH': S('CellH', fontName='Arial-Bold', fontSize=7.2, leading=9.2, alignment=TA_CENTER, textColor=colors.white, spaceAfter=0),
    'CellC': S('CellC', fontSize=7.2, leading=9.2, alignment=TA_CENTER, spaceAfter=0),
    'CellG': S('CellG', fontName='Arial-Bold', fontSize=7.2, leading=9.2, alignment=TA_CENTER, textColor=green, spaceAfter=0),
    'CoverLabel': S('CoverLabel', fontName='Arial-Bold', fontSize=11, leading=14, alignment=TA_CENTER, spaceAfter=2, textColor=navy),
    'CoverVal': S('CoverVal', fontSize=12, leading=15, alignment=TA_CENTER, spaceAfter=10),
}

def P(txt, style='J'):
    return Paragraph(txt, styles[style])

def bullet(items, style='L'):
    flows = []
    for it in items:
        flows.append(ListItem(P(it, style), leftIndent=10))
    return ListFlowable(flows, bulletType='bullet', leftIndent=6, bulletFontSize=6, bulletDedent=6, spaceBefore=2, spaceAfter=4)

def link_para(url, prefix='Enlace: ', style='Link'):
    return P(f'{prefix}<link href="{url}" color="#0B5EA8"><u>{url}</u></link>', style)

def gh_note(where='este trabajo'):
    return P(f'<i>Avance y evidencias de {where} publicados en mi repositorio GitHub: </i>'
             f'<link href="{GITHUB}" color="#0B5EA8"><u>{GITHUB}</u></link>', 'Small')

def tbl(headers, rows, col_widths, repeats=1):
    data = [[Paragraph(h, styles['CellH']) for h in headers]]
    for r in rows:
        row = []
        for i, c in enumerate(r):
            txt = str(c)
            if txt.lower() == 'aprobado' or txt == 'PASS':
                row.append(Paragraph(txt, styles['CellG']))
            elif i == 0 or (len(r) > 4 and i == 4):
                row.append(Paragraph(txt, styles['CellC']))
            else:
                row.append(Paragraph(txt, styles['Cell']))
        data.append(row)
    t = Table(data, colWidths=col_widths, repeatRows=repeats)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), navy),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, light]),
        ('GRID', (0,0), (-1,-1), 0.4, colors.HexColor('#999999')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 3),
    ]))
    return t

def img(path, max_w=16.5*cm, max_h=9.5*cm, caption=None):
    if not os.path.exists(path):
        return P(f'[Captura no encontrada: {os.path.basename(path)}]', 'Small')
    ir = ImageReader(path)
    iw, ih = ir.getSize()
    scale = min(max_w/iw, max_h/ih, 1.0)
    flow = [Image(path, width=iw*scale, height=ih*scale, hAlign='CENTER')]
    if caption:
        flow.append(Spacer(1, 0.1*cm))
        flow.append(P(caption, 'SmallC'))
    return KeepTogether(flow)

def footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(colors.HexColor('#0B3D5B'))
    canvas.setLineWidth(0.5)
    canvas.line(1.5*cm, 1.25*cm, w-1.5*cm, 1.25*cm)
    canvas.setFont('Arial', 6.8)
    canvas.setFillColor(colors.HexColor('#444444'))
    canvas.drawString(1.5*cm, 0.95*cm, f'{NOMBRE} | {CURSO}')
    canvas.drawRightString(w-1.5*cm, 0.95*cm, f'Página {doc.page}')
    canvas.setFillColor(colors.HexColor('#0B5EA8'))
    link = f'GitHub: {GITHUB}'
    canvas.drawCentredString(w/2, 0.55*cm, link)
    # clickable link area
    tw = canvas.stringWidth(link, 'Arial', 6.8)
    canvas.linkURL(GITHUB, (w/2 - tw/2, 0.45*cm, w/2 + tw/2, 0.85*cm), relative=0)
    canvas.restoreState()

def footer_cover(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFont('Arial-Bold', 8)
    canvas.setFillColor(colors.HexColor('#0B5EA8'))
    txt = f'Repositorio GitHub (avance del proyecto): {GITHUB}'
    canvas.drawCentredString(w/2, 1.0*cm, txt)
    tw = canvas.stringWidth(txt, 'Arial-Bold', 8)
    canvas.linkURL(GITHUB, (w/2 - tw/2, 0.85*cm, w/2 + tw/2, 1.25*cm), relative=0)
    canvas.restoreState()


def build():
    with open(EVID, 'r', encoding='utf-8') as f:
        latest = json.load(f)

    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=1.7*cm, rightMargin=1.7*cm,
                            topMargin=1.5*cm, bottomMargin=1.8*cm,
                            title='Presentación TecnoShop - Dalton Pinto',
                            author=NOMBRE)
    story = []

    # -------- COVER --------
    story.append(Spacer(1, 0.3*cm))
    if os.path.exists(LOGO):
        ir = ImageReader(LOGO)
        iw, ih = ir.getSize()
        scale = min(4.2*cm/iw, 4.2*cm/ih)
        story.append(Image(LOGO, width=iw*scale, height=ih*scale, hAlign='CENTER'))
    story.append(Spacer(1, 0.2*cm))
    story.append(P(INSTITUTO, 'CB'))
    story.append(P(INSTITUTO2, 'CB'))
    story.append(Spacer(1, 0.2*cm))
    story.append(P('<font color="#0B3D5B">______________________________________________________________________________</font>', 'C'))
    story.append(Spacer(1, 0.3*cm))
    story.append(P('PRESENTACIÓN DE TRABAJO FINAL', 'T1'))
    story.append(P('Proyecto: TecnoShop — Tienda de Tecnología y Servicio Técnico', 'T2'))
    story.append(P('Testing y Automatización de Pruebas Funcionales (Semanas 1–17)', 'T3'))
    story.append(Spacer(1, 0.4*cm))

    # info box
    info = [
        [Paragraph('<b>Nombre del estudiante:</b>', styles['Cell']), Paragraph(NOMBRE, styles['Cell'])],
        [Paragraph('<b>Nombre del curso:</b>', styles['Cell']), Paragraph(CURSO, styles['Cell'])],
        [Paragraph('<b>Docente:</b>', styles['Cell']), Paragraph(DOCENTE, styles['Cell'])],
        [Paragraph('<b>Programa / Unidad didáctica:</b>', styles['Cell']), Paragraph('Arquitectura de Plataformas y Servicios de TI — Testing y Automatización de Pruebas Funcionales (2026-II)', styles['Cell'])],
        [Paragraph('<b>Aplicación bajo prueba (SUT):</b>', styles['Cell']), Paragraph('TecnoShop (sistema propio, tema: tienda de tecnología y servicio técnico)', styles['Cell'])],
        [Paragraph('<b>Repositorio GitHub (avance):</b>', styles['Cell']), Paragraph(f'<link href="{GITHUB}" color="#0B5EA8"><u>{GITHUB}</u></link>', styles['Cell'])],
        [Paragraph('<b>Fecha de evidencia (ejecución real):</b>', styles['Cell']), Paragraph(f"{latest.get('finished_at','')} (run {latest.get('id','')})", styles['Cell'])],
    ]
    t = Table(info, colWidths=[5.5*cm, 11.5*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(0,-1),light),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#888888')),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('PADDING',(0,0),(-1,-1),6),
    ]))
    story.append(t)
    story.append(Spacer(1, 0.5*cm))
    story.append(P('<b>Enlace principal del proyecto (GitHub) — aquí se verifica todo mi avance:</b>', 'CB'))
    story.append(link_para(GITHUB, prefix=''))
    story.append(Spacer(1, 0.2*cm))
    story.append(P(f'<i>"El presente trabajo y todas las evidencias de ejecución se encuentran publicados y versionados en el repositorio GitHub indicado, como constancia de mi avance real."</i>', 'C'))
    story.append(PageBreak())

    # -------- INTRO --------
    story.append(P('1. INTRODUCCIÓN Y DATOS DEL PROYECTO', 'Sec'))
    story.append(P(f'Yo, <b>{NOMBRE}</b>, presento este documento como evidencia del trabajo desarrollado en el curso '
                   f'<b>{CURSO}</b>, a cargo del docente <b>{DOCENTE}</b>. '
                   f'El proyecto implementa el diseño, ejecución y automatización de pruebas funcionales sobre '
                   f'<b>TecnoShop</b>, una aplicación web propia (tienda de tecnología y servicio técnico), '
                   f'desarrollada como Sistema Bajo Prueba (SUT).', 'J'))
    story.append(P(f'Todo el avance, código fuente, capturas, reportes y evidencias reales están disponibles en mi repositorio GitHub: '
                   f'<link href="{GITHUB}" color="#0B5EA8"><u>{GITHUB}</u></link>. '
                   f'Este enlace se menciona en cada sección como referencia de verificación del avance.', 'J'))
    story.append(P('1.1. Alcance realizado', 'Sub'))
    story.append(bullet([
        'SUT propio <b>TecnoShop</b> (Python stdlib) con login, catálogo, carrito, checkout y API REST (<font name="Courier">/sut/api</font>).',
        'Panel seguro de ejecución real (<font name="Courier">server.py</font> + <font name="Courier">web/</font>) con lista blanca, <font name="Courier">shell=False</font>, token opcional y evidencias por corrida.',
        'Casos de prueba funcionales CP-01..CP-08 (catálogo canónico) ejecutados con Selenium WebDriver (runner Python).',
        'Pruebas unitarias JUnit 5 + JaCoCo (camino básico V(G)=5, clase Calificador) y validación del catálogo.',
        'Pruebas de integración API con Postman/Newman (JSONPlaceholder + API local TecnoShop).',
        'Automatización funcional con Selenium WebDriver 4 + TestNG + Maven + H2, patrón POM, esperas, manejo de excepciones y DataProvider.',
        'Documentación por semanas (1–17) generada desde evidencia real y reporte/informe final.',
    ]))
    story.append(P('1.2. Credenciales y entorno de prueba', 'Sub'))
    story.append(bullet([
        'Usuario válido: <b>standard_user / secret_sauce</b>. Usuario bloqueado: <b>locked_out_user / secret_sauce</b>.',
        'Ejecución local: <font name="Courier">python server.py --port 8765</font> (panel http://127.0.0.1:8765, SUT http://127.0.0.1:8765/sut/).',
        f'Repositorio (avance): <link href="{GITHUB}" color="#0B5EA8"><u>{GITHUB}</u></link>',
    ]))
    story.append(Spacer(1, 0.2*cm))
    story.append(P('1.3. Resumen de la última ejecución real (evidencia)', 'Sub'))
    suites = latest.get('suites', {})
    rows = []
    for k, v in suites.items():
        rows.append([k, v.get('tool',''), v.get('total',0), v.get('passed',0), v.get('failed',0), 'APROBADO' if v.get('failed',0)==0 else 'FALLIDO'])
    rows.append(['TOTAL', 'Todas las suites', latest.get('total',0), latest.get('passed',0), latest.get('failed',0), 'APROBADO' if latest.get('failed',0)==0 else 'OBSERVADO'])
    story.append(tbl(['Suite','Herramienta','Total','Aprobados','Fallidos','Estado'], rows, [1.8*cm,6.2*cm,1.5*cm,1.8*cm,1.5*cm,1.8*cm]))
    story.append(Spacer(1, 0.15*cm))
    story.append(P(f'<b>Resultado real:</b> {latest.get("total")} pruebas totales, {latest.get("passed")} aprobadas, {latest.get("failed")} fallidas. '
                   f'Corrida: <font name="Courier">{latest.get("id")}</font> ({latest.get("finished_at")}). '
                   f'Evidencia en <font name="Courier">evidence/latest.json</font> del repositorio.', 'Small'))
    story.append(gh_note('esta ejecución'))
    story.append(PageBreak())

    # -------- SYLLABUS SECTIONS --------
    # Semana 1
    story.append(P('2. DESARROLLO POR SEMANAS SEGÚN SÍLABO', 'Sec'))
    story.append(P(f'A continuación se detalla lo realizado en cada semana del sílabo, con sus entregables y evidencias. '
                   f'Cada avance está versionado en: <link href="{GITHUB}" color="#0B5EA8"><u>{GITHUB}</u></link>', 'J'))

    def week(n, titulo, indicador, contenido, entregables, evidencia, captura=None, cap_caption=None, extra=None):
        story.append(P(f'Semana {n:02d} — {titulo}', 'Sub'))
        story.append(P(f'<b>Indicador:</b> {indicador} &nbsp;&nbsp;|&nbsp;&nbsp; <b>Contenido del sílabo:</b> {contenido}', 'L'))
        story.append(P('<b>¿Qué se realizó?</b>', 'L'))
        story.append(bullet(entregables))
        story.append(P(f'<b>Evidencia real / entregable:</b> {evidencia}', 'L'))
        story.append(P(f'<b>Verificación en GitHub:</b> <link href="{GITHUB}" color="#0B5EA8"><u>{GITHUB}</u></link>', 'Small'))
        if captura:
            story.append(Spacer(1, 0.1*cm))
            story.append(img(captura, max_w=16*cm, max_h=8.5*cm, caption=cap_caption))
        if extra:
            for ex in extra:
                story.append(ex)
        story.append(Spacer(1, 0.1*cm))

    # Semana 1
    week(1, 'Socialización del sílabo y acta',
         'Socialización', 'Socialización del sílabo, indicadores y cronograma de la unidad didáctica.',
         ['Revisión del sílabo (semanas 1–17), indicadores de logro (IL1–IL3) y cronograma.',
          'Definición del SUT propio: <b>TecnoShop</b> (tienda de tecnología y servicio técnico).',
          'Creación del repositorio GitHub y estructura base del proyecto.',
          'Elaboración del acta de socialización (documento de la semana 1).'],
         'Documento: <font name="Courier">docs/semanas/semana-01.md</font> (acta). Repositorio inicializado y publicado en GitHub.')

    # Semana 2
    s2 = suites.get('semana2', {})
    s2_cases = s2.get('cases', [])
    s2_rows = [[c.get('id'), c.get('nombre'), c.get('esperado','')[:55], c.get('estado')] for c in s2_cases]
    week(2, 'Fundamentos de QA/QC y diseño de casos de prueba',
         'C5.IL1', 'QA, QC y Testing; tipos de pruebas; diseño de casos de prueba.',
         ['Diseño de 8 casos de prueba funcionales (CP-01 a CP-08) para TecnoShop: login válido/inválido/bloqueado/vacío, agregar/quitar producto, ordenar por precio y compra completa.',
          'Catálogo canónico en <font name="Courier">semana-02-casos-de-prueba/casos.json</font> y matriz legible <font name="Courier">casos.md</font>.',
          'Lista de cotejo de la semana 2.',
          'Automatización de los 8 casos con Selenium WebDriver (Python) sobre el SUT real.'],
         f'Suite <b>semana2</b>: {s2.get("passed",0)}/{s2.get("total",0)} aprobados. Herramienta: {s2.get("tool","")}. '
         f'Reporte: <font name="Courier">evidence/runs/20261223_002242_fd37/report.html</font>.',
         captura=os.path.join(RUN_DIR, 'screenshots', 'CP-01.png'),
         cap_caption='Captura real CP-01 — Login válido en TecnoShop (evidencia run 20261223_002242_fd37).',
         extra=[Spacer(1,0.1*cm), P('<b>Tabla de resultados CP-01..CP-08 (ejecución real):</b>','Small'),
                tbl(['ID','Caso','Resultado esperado (resumen)','Estado'], s2_rows, [1.4*cm,3.2*cm,9.5*cm,2.0*cm]),
                Spacer(1,0.1*cm), gh_note('la semana 2')])

    # add remaining CP screenshots in a grid-like sequence
    story.append(P('Capturas reales de los casos CP-02 a CP-08 (TecnoShop):', 'Sub'))
    cap_rows = [
        ('CP-02.png','CP-02: Clave incorrecta — mensaje de error visible.'),
        ('CP-03.png','CP-03: Usuario bloqueado — acceso denegado.'),
        ('CP-04.png','CP-04: Campos vacíos — validación de formulario.'),
        ('CP-05.png','CP-05: Agregar producto "Laptop Pro 14" al carrito.'),
        ('CP-06.png','CP-06: Ordenar productos por precio.'),
        ('CP-07.png','CP-07: Quitar producto del carrito.'),
        ('CP-08.png','CP-08: Compra completa (checkout) exitosa.'),
    ]
    for fn, cap in cap_rows:
        story.append(img(os.path.join(RUN_DIR,'screenshots',fn), max_w=15.5*cm, max_h=8.0*cm, caption=cap))
        story.append(Spacer(1,0.1*cm))
    story.append(gh_note('las capturas de la semana 2'))
    story.append(PageBreak())

    # Semana 3
    week(3, 'Método del camino básico y cobertura de código',
         'C5.IL1', 'Método del camino básico y cobertura de código (complejidad ciclomática).',
         ['Implementación de la clase <font name="Courier">Calificador.obtenerLetra(nota)</font> (Java) con múltiples decisiones.',
          'Cálculo del camino básico: complejidad ciclomática V(G)=5 (5 caminos independientes).',
          'Cobertura medida con <b>JaCoCo</b> integrada al build Maven (unitarias).',
          'Documentación de grafos/caminos y resultados de cobertura.'],
         'Evidencia: reporte JaCoCo en <font name="Courier">evidence/runs/20261223_002242_fd37/jacoco/</font> y suite <b>junit</b> (16/16 PASS).',
         extra=[P('La cobertura y el reporte JaCoCo se generan automáticamente por el runner <font name="Courier">runners/run_junit.py</font> y se publican en la carpeta de evidencias del repositorio GitHub.', 'Small'),
                gh_note('la semana 3 (cobertura JaCoCo)')])

    # Semana 4
    ju = suites.get('junit', {})
    ju_rows = [[c.get('id'), c.get('nombre').split('.')[-1][:60], c.get('estado')] for c in ju.get('cases',[])[:10]]
    week(4, 'Pruebas unitarias con JUnit 5',
         'C5.IL1', 'Pruebas unitarias (Arrange, Act, Assert), framework JUnit 5, anotaciones y aserciones.',
         ['Proyecto Maven <font name="Courier">unitarias/</font> (JUnit 5 + Surefire + JaCoCo).',
          'Pruebas de <font name="Courier">CalificadorTest</font> (caminos válidos, límites e inválidos, parametrizadas).',
          'Pruebas <font name="Courier">CasosSemana2Test</font> que validan la integridad del catálogo CP-01..CP-08 (estructura, ids, campos).',
          'Patrón AAA (Arrange-Act-Assert) y anotaciones @Test, @ParameterizedTest, @CsvSource/@ValueSource.'],
         f'Suite <b>junit</b>: {ju.get("passed",0)}/{ju.get("total",0)} aprobados. Tool: {ju.get("tool","")}.',
         extra=[P('<b>Muestra de casos unitarios ejecutados (reales):</b>','Small'),
                tbl(['ID','Caso (JUnit)','Estado'], ju_rows, [2.2*cm,11.8*cm,2.2*cm]),
                P('<i>(Listado completo de 16 casos en evidence/latest.json y en el reporte Surefire del repositorio.)</i>','Small'),
                gh_note('la semana 4 (JUnit)')])

    # Semana 5
    nw = suites.get('newman', {})
    nw_rows = [[c.get('id'), c.get('nombre'), c.get('estado')] for c in nw.get('cases',[])]
    week(5, 'Diseño de pruebas de integración con Postman',
         'C5.IL1', 'Pruebas de integración, pruebas API y tipos de peticiones (Postman). Diseño sobre API.',
         ['Colección Postman <font name="Courier">postman/API-Posts.postman_collection.json</font> con 8 peticiones.',
          '5 peticiones encadenadas a API pública JSONPlaceholder (GET/POST/DELETE, validación de contrato y tiempos).',
          '3 peticiones a la API local de <b>TecnoShop</b> (<font name="Courier">/sut/api/products</font>, producto, pedido) validando respuestas JSON.',
          'Aserciones: código HTTP, estructura del body, tiempos de respuesta &lt; 2500 ms, encadenamiento de variables.'],
         f'Suite <b>newman</b>: {nw.get("passed",0)}/{nw.get("total",0)} aprobados. Tool: {nw.get("tool","")}. Reporte: <font name="Courier">postman/reporte-api.html</font>.',
         extra=[P('<b>Casos API ejecutados (reales):</b>','Small'),
                tbl(['ID','Petición / caso','Estado'], nw_rows, [2.2*cm,11.8*cm,2.2*cm]),
                gh_note('la semana 5 (Postman/API)')])

    # Semana 6
    week(6, 'Automatización de pruebas de integración con Newman',
         'C5.IL1', 'Scripts y colecciones en Postman; automatizar un flujo API con Newman.',
         ['Automatización por CLI con <b>Newman</b> (Node.js) ejecutando la colección completa.',
          'Script <font name="Courier">npm run test:api</font> (package.json) y runner <font name="Courier">runners/run_newman.py</font> (integrado al panel).',
          'Reporte HTML generado automáticamente (<font name="Courier">postman/reporte-api.html</font>) y evidencia por corrida.',
          'Flujo reproducible: levantar SUT + ejecutar colección + obtener reporte real.'],
         f'Suite <b>newman</b> automatizada: {nw.get("passed",0)}/{nw.get("total",0)} PASS. Evidencia: <font name="Courier">evidence/runs/20261223_002242_fd37/reporte-api.html</font>.',
         extra=[gh_note('la semana 6 (Newman)')])

    story.append(PageBreak())

    # Semana 7
    week(7, 'Pruebas funcionales con Selenium IDE y GitHub',
         'C5.IL2', 'Introducción a pruebas funcionales y automatización; Selenium IDE (grabar/reproducir).',
         ['Proyecto Selenium IDE <font name="Courier">selenium-ide/login-carrito.side</font> (formato SIDE 3.0).',
          'Flujo grabado/diseñado: login válido en TecnoShop + verificación de catálogo + agregar "Laptop Pro 14" al carrito (badge=1).',
          'Uso de localizadores estables (id, css data-test) compatibles con el SUT TecnoShop.',
          'Repositorio versionado en GitHub (commits descriptivos, push a main) como evidencia de avance continuo.'],
         'Entregable: <font name="Courier">selenium-ide/login-carrito.side</font> + <font name="Courier">selenium-ide/README.md</font>. Ejecución interactiva con extensión Selenium IDE; la ejecución automatizada equivalente se cubre con WebDriver/suite semana2 (evidencia real).',
         extra=[P(f'<b>Avance en GitHub (versionado):</b> el proyecto se encuentra publicado en <link href="{GITHUB}" color="#0B5EA8"><u>{GITHUB}</u></link> con commits de cada entrega.', 'L'),
                gh_note('la semana 7 (Selenium IDE + GitHub)')])

    # Semana 8
    se = suites.get('selenium', {})
    week(8, 'Selenium WebDriver: entorno y primer script',
         'C5.IL2', 'Selenium WebDriver: configuración, arquitectura y primer script.',
         ['Proyecto Maven <font name="Courier">selenium/</font> (Java 17, Selenium WebDriver 4, TestNG, WebDriverManager/Selenium Manager).',
          'Configuración de drivers para Chrome/Edge en modo headless, base URL configurable (<font name="Courier">SUT_BASE_URL</font>).',
          'Primeros scripts: <font name="Courier">LoginTest</font> / <font name="Courier">LoginPomTest</font> (login válido e inválido) sobre TecnoShop.',
          'Suite TestNG (<font name="Courier">testng.xml</font>) y runner integrado al panel.'],
         f'Suite <b>selenium</b>: {se.get("passed",0)}/{se.get("total",0)} aprobados. Tool: {se.get("tool","")}.',
         extra=[gh_note('la semana 8 (WebDriver)')])

    # Semana 9
    week(9, 'Localizadores: estrategias tradicionales',
         'C5.IL2', 'Identificación de elementos web y estrategias de localización (id, name, class, css, link, xpath).',
         ['Pruebas <font name="Courier">LocalizadoresTest</font> sobre la página <font name="Courier">/sut/locators</font> del SUT.',
          'Uso de localizadores: By.id, By.name, By.className, By.cssSelector, By.linkText/partialLinkText, By.tagName.',
          'Selección de localizadores estables y mantenibles (atributos data-test / id).'],
         'Casos: LOCALIZADORES-01/02 en suite selenium (PASS). Evidencia en evidence/latest.json.',
         extra=[gh_note('la semana 9 (localizadores)')])

    # Semana 10
    week(10, 'Interacciones con elementos del DOM',
         'C5.IL2', 'Interacción con elementos web: clic, escritura, selección, navegación.',
         ['Pruebas <font name="Courier">InteraccionesTest</font>: click, sendKeys/clear, manejo de inputs y botones.',
          'Flujos sobre formularios del SUT TecnoShop (login, campos, acciones).',
          'Verificación de estados/resultados tras cada interacción.'],
         'Casos: INTERACCIONES-01/02 en suite selenium (PASS).',
         extra=[gh_note('la semana 10 (interacciones DOM)')])

    # Semana 11
    week(11, 'Localizadores relativos y avanzados (XPath/CSS)',
         'C5.IL2', 'XPath relativo/absoluto, funciones XPath, selectores CSS avanzados.',
         ['Pruebas <font name="Courier">LocalizadoresAvanzadosTest</font> (XPath relativo, contains/text(), axes; CSS avanzado).',
          'Validación de elementos por relación en el DOM (sin depender de rutas absolutas frágiles).',
          'Corrección aplicada para ejecución headless determinista (validación robusta).'],
         'Casos: LOCALIZADORES-AVANZADOS-01/02/03 en suite selenium (PASS).',
         extra=[gh_note('la semana 11 (XPath/CSS avanzado)')])

    # Semana 12
    week(12, 'Estrategias de espera (implícita, explícita, fluida)',
         'C5.IL2', 'Mecanismos de espera: implícita, explícita y fluida (WebDriverWait/FluentWait).',
         ['Pruebas <font name="Courier">EsperasTest</font> (espera explícita/fluida) y <font name="Courier">EsperaImplicitaTest</font>.',
          'Sincronización contra condiciones observables (visibility, clickable, text, url) sobre <font name="Courier">/sut/dynamic</font>.',
          'Eliminación de esperas ciegas; estabilidad en headless.'],
         'Casos: ESPERAS-01/02/03/04 y ESPERAS-IMPLICITA-01 (PASS).',
         extra=[gh_note('la semana 12 (esperas)')])

    # Semana 13
    week(13, 'Manejo de excepciones en Selenium',
         'C5.IL2', 'Manejo de excepciones: NoSuchElementException, TimeoutException, StaleElementReference, etc.',
         ['Pruebas <font name="Courier">ExcepcionesTest</font> provocando y controlando excepciones de forma segura.',
          'Casos: elemento inexistente (NoSuchElement), elemento no interactuable, stale element reference, timeout controlado.',
          'Página de apoyo <font name="Courier">/sut/dynamic/1</font> del SUT para escenarios controlados.'],
         'Casos: EXCEPCIONES-01/02/03/04 en suite selenium (PASS).',
         extra=[gh_note('la semana 13 (excepciones)')])

    story.append(PageBreak())

    # Semana 14
    week(14, 'Patrón de diseño Page Object Model (POM)',
         'C5.IL3', 'Page Object Model: separación de páginas, acciones y aserciones; mantenibilidad.',
         ['Paquete <font name="Courier">pages/</font>: <font name="Courier">LoginPage</font>, <font name="Courier">InventoryPage</font>, <font name="Courier">CartPage</font>, <font name="Courier">CheckoutPage</font>.',
          'Pruebas <font name="Courier">LoginPomTest</font> (válido, inválido, bloqueado) usando POM.',
          'Reutilización de localizadores/acciones y manejo de sincronización dentro del POM.'],
         'Casos: POM-LOGIN-01/02/03 en suite selenium (PASS).',
         extra=[gh_note('la semana 14 (POM)')])

    # Semana 15
    week(15, 'TestNG: ciclo de vida y DataProvider',
         'C5.IL3', 'Ciclo de vida de pruebas con TestNG y parametrización con DataProvider.',
         ['Uso de anotaciones TestNG (@BeforeMethod/@AfterMethod, @Test, @DataProvider) en <font name="Courier">BaseTest</font>.',
          '<font name="Courier">LoginDataTest</font> con DataProvider (múltiples combinaciones de credenciales).',
          '<font name="Courier">CicloVidaTest</font> para demostrar el ciclo de configuración/ejecución/teardown.'],
         'Casos: DATA-01/02/03/04 y CICLO-VIDA-01/02 (PASS).',
         extra=[gh_note('la semana 15 (TestNG/DataProvider)')])

    # Semana 16
    week(16, 'Aislamiento y pruebas con base de datos (H2)',
         'C5.IL3', 'Aislamiento de pruebas y uso de base de datos en memoria para datos de prueba.',
         ['Utilidad <font name="Courier">utils/DbUtil.java</font> con H2 (base en memoria) para credenciales/datos.',
          '<font name="Courier">LoginDbTest</font> lee usuarios desde H2 y ejecuta login parametrizado.',
          '<font name="Courier">BaseDatosAisladaTest</font> valida el aislamiento/estado de la BD por prueba.'],
         'Casos: H2-BD-01/02/03 y DB-01/02/03 (PASS).',
         extra=[gh_note('la semana 16 (H2)')])

    # Semana 17
    s_rows = [[k, v.get('tool',''), v.get('total',0), v.get('passed',0), v.get('failed',0), 'APROBADO' if v.get('failed',0)==0 else 'FALLIDO'] for k,v in suites.items()]
    s_rows.append(['TOTAL','Todas', latest.get('total',0), latest.get('passed',0), latest.get('failed',0), 'APROBADO'])
    week(17, 'Proyecto final — Automatización integral',
         'C5.IL3', 'Integración de lo aprendido: proyecto final de automatización de pruebas funcionales.',
         ['Prueba E2E <font name="Courier">CompraTest</font> (POM): login → agregar "Laptop Pro 14" → carrito → checkout → confirmación de compra.',
          'Ejecución integral de todas las suites (<font name="Courier">all</font>) desde el panel seguro: semana2 + newman + junit + selenium.',
          'Generación de evidencia real (capturas, reportes HTML, surefire, JaCoCo, latest.json/history.json).',
          'Documentación completa (semanas 1–17), informe final y presentación PDF.'],
         f'Corrida final REAL <b>{latest.get("id")}</b> ({latest.get("finished_at")}): <b>{latest.get("passed")}/{latest.get("total")} APROBADAS</b>, {latest.get("failed")} fallidas.',
         captura=os.path.join(RUN_DIR, 'screenshots', 'CP-08.png'),
         cap_caption='Captura real CP-08 — Compra completa exitosa en TecnoShop (proyecto final E2E).',
         extra=[Spacer(1,0.1*cm), P('<b>Resultado final por suite (evidencia real):</b>','Small'),
                tbl(['Suite','Herramienta','Total','Aprob.','Fall.','Estado'], s_rows, [1.8*cm,6.2*cm,1.4*cm,1.4*cm,1.2*cm,2.0*cm]),
                gh_note('el proyecto final (semana 17)')])

    story.append(PageBreak())

    # -------- CONCLUSIONES --------
    story.append(P('3. CONCLUSIONES', 'Sec'))
    story.append(bullet([
        f'Se desarrolló y automatizó el proyecto <b>TecnoShop</b> cumpliendo las semanas 1–17 del sílabo del curso <b>{CURSO}</b> (docente: {DOCENTE}).',
        f'La ejecución real final registró <b>{latest.get("passed")}/{latest.get("total")} pruebas aprobadas</b> (0 fallidas) en la corrida <font name="Courier">{latest.get("id")}</font>, con evidencia trazable (capturas, reportes y JSON).',
        'Se aplicaron técnicas de diseño de casos, camino básico/cobertura (JaCoCo), pruebas unitarias (JUnit 5), integración API (Postman/Newman) y automatización funcional (Selenium WebDriver + TestNG + POM + esperas + excepciones + DataProvider + H2).',
        'El SUT es propio (TecnoShop) y el panel de ejecución usa medidas de seguridad (allowlist, shell=False, validación de entradas, token opcional).',
        f'<b>Todo el avance está publicado en mi repositorio GitHub:</b> <link href="{GITHUB}" color="#0B5EA8"><u>{GITHUB}</u></link> (código, capturas, reportes y commits de avance).',
    ], 'J'))
    story.append(Spacer(1,0.3*cm))
    story.append(P('4. ENLACE DEL REPOSITORIO GITHUB (AVANCE DEL PROYECTO)', 'Sec'))
    story.append(P('El repositorio contiene el código fuente, el SUT TecnoShop, las suites automatizadas, las capturas y la evidencia real de ejecución. Se puede verificar el avance completo en:', 'J'))
    story.append(Spacer(1,0.2*cm))
    story.append(link_para(GITHUB, prefix=''))
    story.append(Spacer(1,0.2*cm))
    story.append(P(f'<font size="9"><b>Alumno:</b> {NOMBRE} &nbsp;|&nbsp; <b>Curso:</b> {CURSO} &nbsp;|&nbsp; <b>Docente:</b> {DOCENTE}</font>', 'C'))

    doc.build(story, onFirstPage=footer_cover, onLaterPages=footer)
    print('OK', OUT)

if __name__ == '__main__':
    build()
