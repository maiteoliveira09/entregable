from pathlib import Path
from docx import Document
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak
)
from xml.sax.saxutils import escape

base = Path("Tarea03")
docx_path = base / "Informe_Tarea03_EcoSort_AI.docx"
pdf_path = base / "Informe_Tarea03_EcoSort_AI.pdf"
doc = Document(docx_path)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="Portada", parent=styles["Title"],
    fontName="Helvetica-Bold", fontSize=17,
    leading=22, alignment=TA_CENTER, spaceAfter=18
))
styles.add(ParagraphStyle(
    name="TextoInforme", parent=styles["BodyText"],
    fontName="Helvetica", fontSize=9.5,
    leading=14, alignment=4, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="TituloSeccion", parent=styles["Heading1"],
    fontName="Helvetica-Bold", fontSize=13,
    leading=17, textColor=colors.HexColor("#24563D"),
    spaceBefore=12, spaceAfter=8
))
styles.add(ParagraphStyle(
    name="Subtitulo", parent=styles["Heading2"],
    fontName="Helvetica-Bold", fontSize=11,
    leading=14, textColor=colors.HexColor("#24563D"),
    spaceBefore=8, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="PieImagen", parent=styles["BodyText"],
    fontSize=8, leading=10, alignment=TA_CENTER,
    textColor=colors.HexColor("#555555"), spaceAfter=10
))

story = []

# Portada
story.append(Spacer(1, 2*cm))
story.append(Paragraph("SENATI", styles["Portada"]))
story.append(Paragraph(
    "TAREA 3: INTEGRACIÓN DE OPENCV Y TENSORFLOW LITE",
    styles["Portada"]
))
story.append(Spacer(1, 1*cm))
story.append(Paragraph("<b>Proyecto: EcoSort AI</b>", styles["TextoInforme"]))
story.append(Paragraph(
    "Clasificación inteligente de residuos y estimación del peso del papel",
    styles["TextoInforme"]
))
story.append(Spacer(1, 1*cm))
story.append(Paragraph(
    "Programa: Ingeniería de Software con Inteligencia Artificial",
    styles["TextoInforme"]
))
story.append(Paragraph("Semestre: V", styles["TextoInforme"]))
story.append(Paragraph(
    "Curso: Taller de Desarrollo de Aplicaciones con Machine Learning",
    styles["TextoInforme"]
))
story.append(Spacer(1, 1*cm))
story.append(Paragraph("Estudiante: ______________________________", styles["TextoInforme"]))
story.append(Paragraph("Fecha: 13 de diciembre de 2026", styles["TextoInforme"]))
story.append(PageBreak())

# Texto del Word
for p in doc.paragraphs:
    txt = p.text.strip()
    if not txt:
        continue
    safe = escape(txt).replace("\n", "<br/>")
    style_name = p.style.name if p.style else ""
    if style_name.startswith("Heading 1"):
        story.append(Paragraph(safe, styles["TituloSeccion"]))
    elif style_name.startswith("Heading 2"):
        story.append(Paragraph(safe, styles["Subtitulo"]))
    elif txt == "SENATI" or txt.startswith("TAREA 3:"):
        continue
    else:
        story.append(Paragraph(safe, styles["TextoInforme"]))

# Tablas del Word
for index, table in enumerate(doc.tables, start=1):
    story.append(Spacer(1, 8))
    data = []
    for row in table.rows:
        data.append([Paragraph(escape(cell.text).replace("\n", "<br/>"),
                               styles["TextoInforme"]) for cell in row.cells])
    if data:
        widths = [16.8*cm / len(data[0])] * len(data[0])
        t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
        t.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#DCE9DF")),
            ("TEXTCOLOR", (0,0), (-1,-1), colors.black),
            ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("LEFTPADDING", (0,0), (-1,-1), 5),
            ("RIGHTPADDING", (0,0), (-1,-1), 5),
            ("TOPPADDING", (0,0), (-1,-1), 5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ]))
        story.append(t)
        story.append(Spacer(1, 10))

# Evidencias visuales del proyecto
story.append(Paragraph("Evidencias visuales", styles["TituloSeccion"]))
images = [
    ("arquitectura.png", "Figura 1. Arquitectura del sistema."),
    ("papel_redimensionado.jpg", "Figura 2. Imagen redimensionada con OpenCV."),
    ("papel_gris.jpg", "Figura 3. Imagen convertida a escala de grises."),
    ("resultado_peso.jpg", "Figura 4. Resultado de la estimación del peso.")
]
for filename, caption in images:
    path = base / "resultados" / filename
    if path.exists():
        story.append(Image(str(path), width=15*cm, height=8.5*cm,
                           kind="proportional", hAlign="CENTER"))
        story.append(Paragraph(caption, styles["PieImagen"]))

def footer(canvas, document):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(2*cm, 1.2*cm, "EcoSort AI - Tarea 3")
    canvas.drawRightString(19*cm, 1.2*cm, f"Página {document.page}")
    canvas.restoreState()

pdf = SimpleDocTemplate(
    str(pdf_path), pagesize=A4,
    rightMargin=2*cm, leftMargin=2*cm,
    topMargin=1.8*cm, bottomMargin=2*cm,
    title="Informe Tarea 3 - EcoSort AI",
    author="SENATI"
)
pdf.build(story, onFirstPage=footer, onLaterPages=footer)

print("PDF CREADO:", pdf_path.resolve())
print("TAMAÑO:", pdf_path.stat().st_size, "bytes")
