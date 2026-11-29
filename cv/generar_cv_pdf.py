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
PROFILE = ('Profesional de reformas, edificación y mantenimiento con más de 20 años de trayectoria. '
           'Combina experiencia al frente de empresas propias con trabajo en compañías como Clece y SICE. '
           'Coordina equipos y subcontratas, prepara presupuestos y supervisa la ejecución, la calidad y los plazos. '
           'Aporta una sólida base en electricidad y mantenimiento, formación profesional superior e inglés alto.')
JOBS = [
 ('Fundador y director de obra', 'RemodelaT Venezuela', 'Abr 2025 – Actualidad', 'Venezuela', [
  'Dirige reformas de viviendas, apartamentos y locales comerciales con un equipo de 8 trabajadores.',
  'Gestiona clientes, presupuestos, materiales y seguimiento de obra, desde el diagnóstico hasta los acabados.',
  'Aplica el método técnico de RemodelaT: revisión previa, especificación de materiales y supervisión de la ejecución.']),
 ('Propietario y jefe de obra', 'Reformas Lanzarote', 'Dic 2022 – 2025', 'España', [
  'Gestionó la empresa y dirigió reformas: planificación, presupuestos, proveedores, clientes y administración.',
  'Coordinó equipos y subcontratas y controló compras, costes y plazos.']),
 ('Encargado de obra', 'Clece', 'Ene 2022 – Abr 2023', 'España', [
  'Supervisó trabajos y subcontratas; gestionó materiales y presupuestos, calidad y prevención de riesgos laborales.']),
 ('Encargado de obra', 'Reformas Varada', 'Feb 2021 – Dic 2021', 'España', [
  'Coordinó equipos de hasta 20 personas y subcontratas; realizó mediciones, replanteos y seguimiento diario.',
  'Atendió al cliente y preparó presupuestos, planos y diseños 3D; supervisó calidad, materiales y plazos.']),
 ('Encargado de obra de edificación', 'Clece', 'Sep 2019 – Oct 2020', 'España', [
  'Identificación de desperfectos sobre planos, coordinación de trabajadores y subcontratas, y control de calidad y materiales.']),
 ('Encargado de obra', 'Lanzarote Reformas y Instalaciones', 'Dic 2017 – Dic 2020', 'España', [
  'Liderazgo de equipos de reformas; mediciones, presupuestos, planificación de obra y proyectos 3D.']),
 ('Mantenimiento electromecánico', 'Apartamentos Arena Dorada', 'Jun 2019 – Oct 2019', 'España', [
  'Mantenimiento de instalaciones eléctricas, mecánicas y piscinas.']),
 ('Electricista industrial', 'SICE', 'Ene 2019 – Jun 2019', 'España', [
  'Instalación y reparación de alumbrado, cableado y cuadros eléctricos.']),
 ('Técnico y jefe de mantenimiento eléctrico industrial', 'FerroAtlántica', 'Ene 2018 – Jun 2018', 'España', []),
 ('Encargado de mantenimiento', 'Virgin Active / Nuffield Health', 'May 2014 – Oct 2017', 'Edimburgo, Reino Unido', [
  'Mantenimiento preventivo y correctivo de instalaciones deportivas: electricidad, ventilación, piscinas, bombas y sistemas de seguridad.',
  'Gestión de materiales y mantenimiento de motores y transformadores; experiencia en HVAC y energía solar fotovoltaica.']),
 ('Técnico de mantenimiento eléctrico', 'FerroAtlántica', 'Mar 2014 – Jun 2014', 'España', []),
 ('Director de ventas, importación y exportación', 'JDM Import', 'Dic 2006 – Actualidad', '', [
  'Gestión comercial, proveedores y preparación de vehículos para el mercado europeo.']),
 ('Albañil', 'Construcciones Joselanz', 'Ene 2008 – Ene 2010', '', []),
 ('Albañil', 'Construcciones LAN', 'Ene 2005 – Ene 2008', '', []),
]
EDUCATION = 'FP de Grado Superior en Electricidad y Electrónica · 2014–2017 | Curso de HVAC'
SKILLS = ('Dirección de obra y equipos · Presupuestos y control de costes · Planos y replanteos · Diseño 3D y AutoCAD · '
          'Control de calidad y PRL · Electricidad y fontanería · Mantenimiento electromecánico y climatización')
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
 'bullet': ParagraphStyle('bullet', fontName='Helvetica', fontSize=9.2, leading=12.1, textColor=ink, leftIndent=10, firstLineIndent=-9),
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
for j in JOBS[:6]: story.append(job(j))
story.append(PageBreak())
story += section('Experiencia profesional · continuación')
for j in JOBS[6:]: story.append(job(j, True))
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
</style></head><body><main class="page"><header><h1>''' + escape(NAME.upper()) + '</h1><strong>' + escape(ROLE) + '</strong><p>' + escape(CONTACT) + '</p><p><a href="https://remodelat.net">remodelat.net</a> · Reformas y mantenimiento</p></header><h2>PERFIL PROFESIONAL</h2><p>' + escape(PROFILE) + '</p><div class="strip"><span>20+ AÑOS · REFORMAS Y MANTENIMIENTO</span><span>EQUIPOS DE HASTA 20 PERSONAS</span><span>INGLÉS ALTO</span></div><h2>EXPERIENCIA PROFESIONAL</h2>' + ''.join(html_job(j) for j in JOBS[:6]) + '<div class="second"><h2>EXPERIENCIA PROFESIONAL · CONTINUACIÓN</h2>' + ''.join(html_job(j) for j in JOBS[6:]) + '<h2>FORMACIÓN</h2><p>' + escape(EDUCATION) + '</p><h2>COMPETENCIAS</h2><p>' + escape(SKILLS) + '</p><h2>IDIOMAS Y OTROS DATOS</h2><p>' + escape(EXTRA) + '</p></div></main></body></html>'
(BASE/'CV-Ruben-Romero-2026.html').write_text(html, encoding='utf-8')
print('Generados PDF, HTML y texto en', BASE)
