#!/usr/bin/env python3
"""Genera el CV en PDF, HTML y texto desde un único contenido. Requiere reportlab."""
from html import escape
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable

BASE = Path(__file__).resolve().parent
NAME = 'Ruben Romero Ramos'
ROLE = 'ENCARGADO DE OBRA | JEFE DE OBRA'
CONTACT = 'Traslado previsto a Galicia · 660 324 404 · jdmimportuk@gmail.com'
PROFILE = ('Encargado y jefe de obra con trayectoria en reformas integrales, edificación y mantenimiento técnico. '
           'Experiencia como responsable de empresas propias y en equipos de Clece, SICE y Virgin Active / Nuffield Health. '
           'Aúna dirección de equipos y subcontratas, trato con clientes, presupuestos y planificación con una base práctica en '
           'electricidad, instalaciones y mantenimiento. Inglés alto y experiencia laboral en Edimburgo; traslado previsto a Galicia.')
JOBS = [
 ('Fundador y director de obra', 'RemodelaT Venezuela', 'Abr 2025 – Actualidad', 'Venezuela', [
  'Fundó la empresa y dirige la remodelación de viviendas, apartamentos y locales comerciales con un equipo de 8 trabajadores.',
  'Atiende a los clientes y gestiona presupuestos, planificación, materiales y seguimiento de los trabajos.',
  'Supervisa la ejecución y los acabados, con un método que incluye diagnóstico previo y selección de materiales según su uso.',
  'Actividad de la empresa en reformas integrales, cocinas, baños, revestimientos e instalaciones.']),
 ('Propietario y jefe de obra', 'Reformas Lanzarote', 'Dic 2022 – 2025', 'España', [
  'Retomó la actividad de su empresa mientras trabajaba en Clece; asumió la dirección de obra y la gestión del negocio.',
  'Planificó reformas, preparó presupuestos y gestionó la relación con clientes, proveedores y colaboradores.',
  'Coordinó los trabajos y realizó el seguimiento de materiales, costes, calidad y plazos.']),
 ('Encargado de obra', 'Clece', 'Ene 2022 – Abr 2023', 'España', [
  'Ejerció como encargado de obra; desde diciembre de 2022 compaginó el puesto con Reformas Lanzarote.']),
 ('Encargado de obra', 'Reformas Varada', 'Feb 2021 – Dic 2021', 'España', [
  'Coordinó trabajadores y subcontratas, con equipos de hasta 20 personas, y supervisó diariamente la ejecución.',
  'Trató directamente con clientes y preparó presupuestos y diseños adaptados a sus necesidades, con planos y visualizaciones 3D.',
  'Realizó replanteos y mediciones; controló la calidad, los plazos y el cumplimiento de la normativa de prevención de riesgos.',
  'Solicitó y comparó presupuestos de materiales, gestionó pedidos y efectuó reparaciones eléctricas generales.']),
 ('Encargado de obra de edificación', 'Clece', 'Sep 2019 – Oct 2020', 'España', [
  'Identificó y documentó desperfectos eléctricos y estructurales en una gran edificación, marcándolos en planos para su reparación.',
  'Gestionó subcontratas y trabajadores y efectuó el control diario de los trabajos y de su calidad.',
  'Preparó presupuestos, comparó precios de proveedores y realizó pedidos de material; supervisó plazos y normativa de PRL.',
  'Realizó reparaciones eléctricas generales y adaptó los trabajos a la normativa vigente.']),
 ('Encargado de obra', 'Lanzarote Reformas y Instalaciones', 'Dic 2017 – Dic 2020', 'España', [
  'Lideró equipos de obra y reformas, controlando el avance de los trabajos y el cumplimiento de los plazos.',
  'Tomó mediciones antes, durante y después de la ejecución; preparó presupuestos y estudió la planificación de cada obra.',
  'Interpretó y realizó planos y proyectos 3D para mostrar al cliente el resultado previsto.',
  'Gestionó el recuento, medición y compra de materiales a proveedores.']),
 ('Mantenimiento electromecánico', 'Apartamentos Arena Dorada', 'Jun 2019 – Oct 2019', 'España', [
  'Mantenimiento general y reparaciones de instalaciones eléctricas y mecánicas, sistemas del alojamiento y piscinas.']),
 ('Electricista industrial', 'SICE', 'Ene 2019 – Jun 2019', 'España', [
  'Sustituyó, reparó e instaló luminarias y farolas en Playa Honda; instaló y reparó cableado nuevo y existente.',
  'Revisó cuadros eléctricos.']),
 ('Técnico y jefe de mantenimiento eléctrico industrial', 'FerroAtlántica', 'Ene 2018 – Jun 2018', 'España', []),
 ('Encargado de mantenimiento', 'Virgin Active / Nuffield Health', 'May 2014 – Oct 2017', 'Edimburgo, Reino Unido', [
  'Realizó mantenimiento preventivo, reparación e instalación de equipos y sistemas eléctricos, mecánicos, de ventilación, automatización y alarmas.',
  'Mantuvo sistemas de agua y piscinas; realizó pruebas de funcionamiento y comprobó el cumplimiento de los requisitos de calidad del agua.',
  'Instaló y mantuvo motores y transformadores monofásicos y trifásicos, así como bombas de agua y presión.',
  'Trabajó con sistemas de climatización y refrigeración (HVAC) y energía solar fotovoltaica; realizó trabajos en altura.',
  'Gestionó pedidos y stock básico de materiales eléctricos, mecánicos y luminarias, cuidando la seguridad de empleados y clientes.']),
 ('Técnico de mantenimiento eléctrico', 'FerroAtlántica', 'Mar 2014 – Jun 2014', 'España', []),
 ('Director de ventas, importación y exportación', 'JDM Import', 'Dic 2006 – Actualidad', '', [
  'Busca clientes y proveedores y desarrolla la promoción comercial de la empresa.',
  'Localiza y adquiere vehículos en Japón mediante subastas o compra directa; gestiona su importación, preparación y venta en Europa.',
  'Adapta vehículos a la normativa europea, coordina su reparación y mantenimiento y gestiona el stock de vehículos, piezas y accesorios.']),
 ('Albañil', 'Construcciones Joselanz', 'Ene 2008 – Ene 2010', '', []),
 ('Albañil', 'Construcciones LAN', 'Ene 2005 – Ene 2008', '', []),
]
EDUCATION = 'FP de Grado Superior en Electricidad y Electrónica · 2014–2017 | Curso de HVAC'
SKILLS = ('Planificación y supervisión de obra · Coordinación de equipos y subcontratas · Mediciones, replanteos y planos · '
          'Presupuestos y compras · Diseño 3D y AutoCAD · Control de calidad y PRL · Instalaciones eléctricas y fontanería · '
          'Mantenimiento electromecánico, HVAC, piscinas y energía solar fotovoltaica · Microsoft Office')
EXTRA = ('Español nativo · Inglés alto (experiencia laboral en Edimburgo) · Carné B y vehículo propio · '
         'Nacionalidad española · Disponibilidad para traslado a Galicia y para viajar')

navy = colors.HexColor('#102a40'); ink = colors.HexColor('#243645'); muted = colors.HexColor('#5e7180')
teal = colors.HexColor('#007e82'); gold = colors.HexColor('#d39a45'); pale = colors.HexColor('#eef5f5')
styles = {
 'name': ParagraphStyle('name', fontName='Helvetica-Bold', fontSize=24, leading=27, textColor=colors.white),
 'role': ParagraphStyle('role', fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=colors.HexColor('#84dad4')),
 'contact': ParagraphStyle('contact', fontName='Helvetica', fontSize=9, leading=13, textColor=colors.white),
 'section': ParagraphStyle('section', fontName='Helvetica-Bold', fontSize=10.4, leading=13, textColor=teal, spaceBefore=6, spaceAfter=3),
 'body': ParagraphStyle('body', fontName='Helvetica', fontSize=9.5, leading=13, textColor=ink),
 'job': ParagraphStyle('job', fontName='Helvetica-Bold', fontSize=10, leading=12.2, textColor=navy),
 'date': ParagraphStyle('date', fontName='Helvetica-Bold', fontSize=8.4, leading=11, textColor=teal, alignment=TA_RIGHT),
 'meta': ParagraphStyle('meta', fontName='Helvetica', fontSize=9, leading=11, textColor=muted, spaceAfter=2),
 'bullet': ParagraphStyle('bullet', fontName='Helvetica', fontSize=9.8, leading=13.5, textColor=ink, leftIndent=10, firstLineIndent=-9),
 'summary': ParagraphStyle('summary', fontName='Helvetica-Bold', fontSize=9.2, leading=12, textColor=navy),
}
def p(text, style): return Paragraph(escape(text), styles[style])
def section(title):
 return [p(title.upper(), 'section'), HRFlowable(width='100%', thickness=.65, color=colors.HexColor('#d8e5e6'), spaceAfter=5)]
def job(j, compact=False):
 title, company, date, location, bullets = j
 head = Table([[p(title, 'job'), p(date.replace(' ', '\u00a0'), 'date')]], colWidths=[133*mm, 41*mm])
 head.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
 elements = [head, p(company + (' · ' + location if location else ''), 'meta')]
 elements += [p('•  ' + b, 'bullet') for b in bullets]
 elements += [Spacer(1, 5 if not compact else 3)]
 return KeepTogether(elements)

def page_canvas(canvas, doc):
 canvas.setStrokeColor(colors.HexColor('#d8e5e6')); canvas.line(18*mm, 13*mm, 192*mm, 13*mm)
 canvas.setFont('Helvetica', 8); canvas.setFillColor(muted)
 canvas.drawString(18*mm, 9*mm, 'RUBEN ROMERO RAMOS  /  CURRÍCULUM')
 canvas.drawRightString(192*mm, 9*mm, str(doc.page))

story = []
header = Table([[p(NAME.upper(), 'name')], [p(ROLE, 'role')], [p(CONTACT, 'contact')],
                [Paragraph('<link href="https://remodelat.net" color="white">remodelat.net</link>  |  Reformas y mantenimiento', styles['contact'])]], colWidths=[174*mm])
header.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),navy),('LEFTPADDING',(0,0),(-1,-1),14),('RIGHTPADDING',(0,0),(-1,-1),14),('TOPPADDING',(0,0),(0,0),12),('BOTTOMPADDING',(0,-1),(0,-1),12),('TOPPADDING',(0,1),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-2),1)]))
story += [header, Spacer(1, 5)] + section('Perfil profesional') + [p(PROFILE, 'body'), Spacer(1, 7)]
strip = Table([[p('20+ AÑOS  |  REFORMAS Y MANTENIMIENTO', 'summary'), p('EQUIPOS DE HASTA 20 PERSONAS', 'summary'), p('INGLÉS ALTO', 'summary')]], colWidths=[72*mm, 70*mm, 32*mm])
strip.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),pale),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
story += [strip] + section('Experiencia profesional')
for j in JOBS[:4]: story.append(job(j))
story.append(PageBreak())
story += section('Experiencia profesional · continuación')
for j in JOBS[4:9]: story.append(job(j))
story.append(PageBreak())
story += section('Experiencia profesional · continuación')
for j in JOBS[9:]: story.append(job(j))
story += section('Formación') + [p(EDUCATION, 'body')]
story += section('Competencias') + [p(SKILLS, 'body')]
story += section('Idiomas y otros datos') + [p(EXTRA, 'body')]
doc = SimpleDocTemplate(str(BASE/'CV-Ruben-Romero-2026.pdf'), pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=14*mm, bottomMargin=18*mm, title='Currículum — Ruben Romero Ramos', author=NAME)
doc.build(story, onFirstPage=page_canvas, onLaterPages=page_canvas)

lines = [NAME.upper(), ROLE, CONTACT, 'Web: https://remodelat.net', '', 'PERFIL PROFESIONAL', PROFILE, '', 'EXPERIENCIA PROFESIONAL']
for title, company, date, location, bullets in JOBS:
 lines += ['', f'{title} — {company} | {date}' + (f' | {location}' if location else '')]
 lines += ['- '+b for b in bullets]
lines += ['', 'FORMACIÓN', EDUCATION, '', 'COMPETENCIAS', SKILLS, '', 'IDIOMAS Y OTROS DATOS', EXTRA, '']
(BASE/'CV-Ruben-Romero-2026.txt').write_text('\n'.join(lines), encoding='utf-8')

def html_job(j):
 title, company, date, location, bullets = j
 bullets_html = '<ul>' + ''.join('<li>'+escape(b)+'</li>' for b in bullets) + '</ul>' if bullets else ''
 return f'<article><div class="job-head"><h3>{escape(title)}</h3><time>{escape(date)}</time></div><div class="meta">{escape(company)}{(" · " + escape(location)) if location else ""}</div>{bullets_html}</article>'
html = '''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>CV — Ruben Romero Ramos</title><style>
*{box-sizing:border-box}body{margin:0;background:#e8eef0;color:#243645;font:15px/1.45 Arial,sans-serif}.page{background:white;max-width:880px;margin:24px auto;padding:42px 52px;box-shadow:0 6px 24px #102a4018}header{background:#102a40;color:white;padding:25px 28px}h1{font-size:32px;line-height:1.1;margin:0 0 5px}header strong{color:#84dad4;letter-spacing:.08em;font-size:14px}header p{margin:8px 0 0}a{color:inherit}h2{font-size:14px;color:#007e82;letter-spacing:.08em;border-bottom:1px solid #d8e5e6;padding-bottom:6px;margin:22px 0 9px}p{margin:0}.strip{background:#eef5f5;display:flex;justify-content:space-between;gap:15px;padding:12px 14px;margin-top:14px;color:#102a40;font-weight:bold;font-size:12px}.job-head{display:flex;gap:16px;justify-content:space-between;align-items:baseline}h3{font-size:15px;color:#102a40;margin:0}time{color:#007e82;font-size:13px;font-weight:bold;white-space:nowrap}.meta{font-size:13px;color:#5e7180}article{margin:0 0 13px;break-inside:avoid}ul{padding-left:18px;margin:3px 0 0}li{margin:2px 0}.second{border-top:1px solid #e1e9e9;margin-top:18px}@media(max-width:600px){.page{margin:0;padding:20px}.strip{flex-direction:column}.job-head{display:block}}@media print{body{background:white}.page{max-width:none;margin:0;box-shadow:none;padding:0}header{-webkit-print-color-adjust:exact;print-color-adjust:exact}.second{break-before:page;border:0}.strip{-webkit-print-color-adjust:exact;print-color-adjust:exact} @page{size:A4;margin:15mm}}
</style></head><body><main class="page"><header><h1>''' + escape(NAME.upper()) + '</h1><strong>' + escape(ROLE) + '</strong><p>' + escape(CONTACT) + '</p><p><a href="https://remodelat.net">remodelat.net</a> · Reformas y mantenimiento</p></header><h2>PERFIL PROFESIONAL</h2><p>' + escape(PROFILE) + '</p><div class="strip"><span>20+ AÑOS · REFORMAS Y MANTENIMIENTO</span><span>EQUIPOS DE HASTA 20 PERSONAS</span><span>INGLÉS ALTO</span></div><h2>EXPERIENCIA PROFESIONAL</h2>' + ''.join(html_job(j) for j in JOBS[:4]) + '<div class="second"><h2>EXPERIENCIA PROFESIONAL · CONTINUACIÓN</h2>' + ''.join(html_job(j) for j in JOBS[4:]) + '<h2>FORMACIÓN</h2><p>' + escape(EDUCATION) + '</p><h2>COMPETENCIAS</h2><p>' + escape(SKILLS) + '</p><h2>IDIOMAS Y OTROS DATOS</h2><p>' + escape(EXTRA) + '</p></div></main></body></html>'
(BASE/'CV-Ruben-Romero-2026.html').write_text(html, encoding='utf-8')
print('Generados PDF, HTML y texto en', BASE)
