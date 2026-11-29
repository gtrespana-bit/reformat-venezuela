#!/usr/bin/env python3
"""Genera el PDF profesional del CV de Ruben Romero Ramos con ReportLab."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, HRFlowable,
                                Table, TableStyle, KeepTogether)

OUT = "cv/CV-Ruben-Romero-2026.pdf"

NAVY = HexColor("#111827")
ACCENT = HexColor("#0e7490")
GRAY = HexColor("#4b5563")
LIGHT = HexColor("#d1d5db")

styles = {
    "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=NAVY),
    "subtitle": ParagraphStyle("subtitle", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=ACCENT, spaceBefore=2),
    "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=9.5, leading=12, textColor=GRAY, spaceBefore=4),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=ACCENT, spaceBefore=8, spaceAfter=4),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.3, leading=12.2, textColor=NAVY, alignment=TA_JUSTIFY),
    "job_title": ParagraphStyle("job_title", fontName="Helvetica-Bold", fontSize=9.8, leading=12, textColor=NAVY),
    "job_dates": ParagraphStyle("job_dates", fontName="Helvetica", fontSize=8.5, leading=11, textColor=GRAY, alignment=2),
    "job_company": ParagraphStyle("job_company", fontName="Helvetica-Oblique", fontSize=9, leading=11, textColor=GRAY, spaceAfter=1),
    "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.2, leading=11.6, textColor=NAVY, leftIndent=12, bulletIndent=2, spaceBefore=0.5, alignment=TA_JUSTIFY),
    "footer": ParagraphStyle("footer", fontName="Helvetica", fontSize=8, leading=10, textColor=HexColor("#9ca3af"), alignment=1, spaceBefore=12),
}

def section(title):
    return [Paragraph(title.upper(), styles["h2"]),
            HRFlowable(width="100%", thickness=0.7, color=LIGHT, spaceAfter=7)]

def job(title, dates, company, bullets):
    dates_nb = dates.replace(" – ", " – ").replace(" ", "&nbsp;")
    flow = [Table([[Paragraph(title, styles["job_title"]), Paragraph(dates_nb, styles["job_dates"])]],
                  colWidths=[12.3 * cm, 4.7 * cm]),
            Paragraph(company, styles["job_company"])]
    for b in bullets:
        flow.append(Paragraph(b, styles["bullet"], bulletText="•"))
    flow.append(Spacer(1, 3))
    return flow

story = []

# Cabecera
story.append(Paragraph("RUBEN ROMERO RAMOS", styles["name"]))
story.append(Paragraph("Encargado de Obra / Jefe de Obra — Reformas y Mantenimiento", styles["subtitle"]))
story.append(Paragraph("Galicia, España &nbsp;·&nbsp; jdmimportuk@gmail.com &nbsp;·&nbsp; 660 324 404", styles["contact"]))
story.append(HRFlowable(width="100%", thickness=2.2, color=ACCENT, spaceBefore=8, spaceAfter=2))

# Perfil
story += section("Perfil profesional")
story.append(Paragraph(
    "Encargado y jefe de obra con más de 20 años de experiencia en construcción, reformas y mantenimiento, "
    "especializado en remodelaciones integrales de viviendas y locales comerciales de alto estándar. Experiencia en "
    "dirección técnica de obra, gestión y coordinación de equipos de hasta 20 personas, presupuestos, diseño 3D, "
    "control de calidad y cumplimiento de la normativa de prevención de riesgos laborales (PRL). Trayectoria como "
    "empleado en grandes empresas de ingeniería y servicios (Clece, SICE, FerroAtlántica) y como empresario "
    "autónomo en España y Venezuela, donde ha dirigido su propia empresa de reformas con equipos de 8 trabajadores. "
    "Formación de FP Superior en Electricidad y Electrónica y sólida base técnica en instalaciones eléctricas, "
    "fontanería, mantenimiento electromecánico y climatización. En búsqueda de nuevas oportunidades en Galicia como "
    "encargado/jefe de obra o técnico de mantenimiento.", styles["body"]))

# Experiencia
story += section("Experiencia laboral")

story += job("Fundador y Director de Obra — RemodelaT Venezuela", "Abr 2025 – Actualidad",
    "Empresa propia de remodelaciones · Venezuela",
    ["Dirección integral de remodelaciones de casas, apartamentos y locales comerciales con equipo propio de 8 trabajadores.",
     "Trato directo con el cliente: presupuestos, diseño y seguimiento de cada proyecto.",
     "Coordinación de gremios y subcontratas, control de calidad, plazos y compras de materiales.",
     "Aplicación de método técnico de estándar europeo: diagnóstico previo, especificación de materiales, supervisión directa y garantía documentada."])

story += job("Propietario y Jefe de Obra — Reformas Lanzarote", "Dic 2022 – 2025",
    "Lanzarote Reformas y Instalaciones · Empresa propia · España",
    ["Gestión integral de la empresa: dirección de obra, presupuestos, clientes, proveedores y administración.",
     "Planificación y ejecución de reformas integrales con equipos propios y subcontratas.",
     "Control de costes, mediciones, compras de materiales y cumplimiento de plazos."])

story += job("Encargado de Obra — Clece (Grupo ACS)", "Ene 2022 – Abr 2023",
    "Ingeniería y servicios · España",
    ["Gestión de subcontratas y trabajadores de obra; control diario de los trabajos realizados.",
     "Control de calidad, pedidos de material, presupuestos y cumplimiento de la normativa PRL.",
     "Reparaciones eléctricas generales y adaptación a la normativa vigente."])

story += job("Encargado de Obra — Reformas Varada", "Feb 2021 – Dic 2021",
    "Construcción y reformas · España",
    ["Trato directo con el cliente final: presupuestos y diseño adaptados a sus necesidades, con diseño 3D renderizado.",
     "Coordinación de subcontratas y equipos de hasta 20 personas; control diario de trabajos.",
     "Replanteo y mediciones, control de calidad, pedidos de material y cumplimiento de la normativa PRL.",
     "Reparaciones eléctricas generales y cumplimiento de los plazos acordados."])

story += job("Encargado de Obra de Edificación — Clece (Grupo ACS)", "Sep 2019 – Oct 2020",
    "Ingeniería y servicios · España",
    ["Realización de partidas de desperfectos en edificación grande; marcado en planos para su posterior arreglo (eléctrico y estructural).",
     "Gestión de subcontratas y trabajadores; control diario, calidad y pedidos de material.",
     "Presupuestos, contraste de precios con proveedores y cumplimiento de PRL y plazos."])

story += job("Mantenimiento Electromecánico — Apartamentos Arena Dorada", "Jun 2019 – Oct 2019",
    "Alojamiento turístico · España",
    ["Mantenimiento general de instalaciones: eléctricas, mecánicas, sistemas y mantenimiento de piscinas.",
     "Reparaciones de cualquier tipo."])

story += job("Electricista Industrial — SICE", "Ene 2019 – Jun 2019",
    "Ingeniería · España",
    ["Sustitución, reparación e instalación de luminarias y farolas; instalación y revisión de cableado nuevo y existente.",
     "Revisión de cuadros eléctricos."])

story += job("Técnico y Jefe de Mantenimiento Eléctrico Industrial — FerroAtlántica", "Ene 2018 – Jun 2018",
    "Industria · España",
    ["Mantenimiento eléctrico industrial en planta."])

story += job("Encargado Sector Mantenimiento — Virgin Active / Nuffield Health", "May 2014 – Oct 2017",
    "Instalaciones deportivas · España",
    ["Mantenimiento, reparación e instalación de todo el equipo y sistemas: eléctrico, mecánico, ascensores, ventilación, sistema automatizado y alarmas.",
     "Mantenimiento preventivo y correctivo; sistemas de agua, piscinas y ventilación.",
     "Instalación y mantenimiento de motores y transformadores monofásicos y trifásicos.",
     "Experiencia en sistemas de energía solar fotovoltaica; curso de HVAC (calefacción, ventilación, aire acondicionado y refrigeración).",
     "Mantenimiento e instalación de bombas de agua y presión; trabajos en alturas.",
     "Gestión de pedidos de materiales y stock básico (eléctricos, mecánicos, luminarias)."])

story += job("Técnico de Mantenimiento Eléctrico — FerroAtlántica", "Mar 2014 – Jun 2014",
    "Industria · España",
    ["Mantenimiento eléctrico industrial."])

story += job("Director de Ventas — Exportación/Importación de Vehículos — JDM Import", "Dic 2006 – Actualidad",
    "Automoción · España",
    ["Búsqueda de nuevos clientes y proveedores; trabajos de publicidad online y personal.",
     "Importación, venta y preparación de vehículos japoneses para venta en Europa; búsqueda en subastas y compra directa en Japón.",
     "Adaptación de vehículos a normativas europeas; reparación y mantenimiento con control de calidad.",
     "Gestión de stock de vehículos, piezas y accesorios."])

story += job("Albañil — Construcciones Joselanz", "Ene 2008 – Ene 2010", "", [])
story += job("Albañil — Construcciones LAN", "Ene 2005 – Ene 2008", "", [])

# Formación
story += section("Formación")
story += job("Formación Profesional de Grado Superior — Electricidad y Electrónica", "2014 – 2017", "", [])

# Habilidades
story += section("Habilidades técnicas")
skills = ["Dirección y gestión de obra", "Presupuestos y control presupuestario", "Diseño 3D y AutoCAD",
          "Interpretación de planos y replanteo", "Control de calidad", "Prevención de riesgos laborales (PRL)",
          "Instalaciones eléctricas", "Fontanería", "Mantenimiento electromecánico", "Sistemas HVAC y climatización",
          "Energía solar fotovoltaica", "Alarmas y sistemas de seguridad", "Microsoft Office"]
half = (len(skills) + 1) // 2
left = [Paragraph(s, styles["bullet"], bulletText="•") for s in skills[:half]]
right = [Paragraph(s, styles["bullet"], bulletText="•") for s in skills[half:]]
t = Table([[left, right]], colWidths=[8.5 * cm, 8.5 * cm])
t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                       ("RIGHTPADDING", (0, 0), (-1, -1), 6)]))
story.append(t)

# Idiomas + Otros datos
story += section("Idiomas y otros datos")
lang = [Paragraph("<b>Idiomas</b>", styles["body"]),
        Paragraph("Español: nativo<br/>Inglés: alto (residencia y experiencia laboral en Edimburgo, Reino Unido)", styles["body"])]
other = [Paragraph("<b>Otros datos</b>", styles["body"]),
         Paragraph("Permiso de conducir B · Vehículo propio<br/>Nacionalidad española · Permiso de trabajo en la UE<br/>"
                   "Experiencia como autónomo/empresario<br/>Disponibilidad para cambio de residencia (Galicia) y para viajar", styles["body"])]
t2 = Table([[lang, other]], colWidths=[8.5 * cm, 8.5 * cm])
t2.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 6)]))
story.append(t2)

story.append(Paragraph("CV actualizado — Noviembre 2026", styles["footer"]))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm,
                        topMargin=1.4 * cm, bottomMargin=1.4 * cm,
                        title="CV — Ruben Romero Ramos", author="Ruben Romero Ramos")
doc.build(story)
print("PDF generado:", OUT)
