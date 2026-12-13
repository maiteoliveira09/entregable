from pathlib import Path
import csv
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table,
    TableStyle, PageBreak
)
from xml.sax.saxutils import escape

base = Path("Tarea03")
out = base / "Presentacion_Tarea03_EcoSort_AI.pdf"
green = colors.HexColor("#24563D")
light = colors.HexColor("#E5F0E8")
dark = colors.HexColor("#24332A")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="SlideTitle", fontName="Helvetica-Bold",
    fontSize=25, leading=30, textColor=green,
    alignment=TA_CENTER, spaceAfter=18
))
styles.add(ParagraphStyle(
    name="SlideText", fontName="Helvetica",
    fontSize=15, leading=22, textColor=dark,
    spaceAfter=12
))
styles.add(ParagraphStyle(
    name="SmallText", fontName="Helvetica",
    fontSize=11, leading=15, textColor=dark
))
styles.add(ParagraphStyle(
    name="CenterText", fontName="Helvetica",
    fontSize=16, leading=23, alignment=TA_CENTER,
    textColor=dark
))

W, H = landscape(A4)
story = []

def title(text):
    story.append(Paragraph(escape(text), styles["SlideTitle"]))
    story.append(Spacer(1, 0.5*cm))

def text(texto):
    story.append(Paragraph(escape(texto), styles["SlideText"]))

def image(name, width=17*cm, height=9*cm):
    path = base / "resultados" / name
    if path.exists():
        story.append(Image(str(path), width=width, height=height,
                           kind="proportional", hAlign="CENTER"))

def csv_table(name):
    path = base / "resultados" / name
    if not path.exists():
        return
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        return
    data = [[Paragraph(escape(str(v)), styles["SmallText"]) for v in row]
            for row in rows]
    widths = [24*cm/len(rows[0])] * len(rows[0])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), light),
        ("TEXTCOLOR", (0,0), (-1,-1), dark),
        ("GRID", (0,0), (-1,-1), 0.7, colors.grey),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("TOPPADDING", (0,0), (-1,-1), 9),
        ("BOTTOMPADDING", (0,0), (-1,-1), 9),
    ]))
    story.append(t)

# DIAPOSITIVA 1: PORTADA
story.append(Spacer(1, 1.2*cm))
story.append(Paragraph("SENATI", styles["SlideTitle"]))
story.append(Spacer(1, 0.4*cm))
story.append(Paragraph("ECOSORT AI", styles["SlideTitle"]))
story.append(Paragraph(
    "Integración de OpenCV y TensorFlow Lite",
    styles["CenterText"]
))
story.append(Spacer(1, 1.2*cm))
story.append(Paragraph(
    "<b>Estudiante:</b> Maite Alina Oliveira Chujandama",
    styles["CenterText"]
))
story.append(Paragraph(
    "<b>Carrera:</b> Ingeniería de Software con Inteligencia Artificial",
    styles["CenterText"]
))
story.append(Paragraph(
    "<b>Semestre:</b> V",
    styles["CenterText"]
))
story.append(Paragraph(
    "<b>Curso:</b> Taller de Desarrollo de Aplicaciones con Machine Learning",
    styles["CenterText"]
))
story.append(Spacer(1, 0.8*cm))
story.append(Paragraph("13 de diciembre de 2026", styles["CenterText"]))
story.append(PageBreak())

# DIAPOSITIVA 2: OBJETIVO
title("1. Objetivo del proyecto")
text("Integrar procesamiento de imágenes y aprendizaje automático para estimar el peso del papel a partir de un área ingresada.")
text("Herramientas utilizadas:")
for item in [
    "Python para desarrollar el programa.",
    "OpenCV para leer, redimensionar y convertir imágenes a escala de grises.",
    "TensorFlow y Keras para cargar el modelo entrenado.",
    "TensorFlow Lite para ejecutar una versión ligera del modelo.",
    "NumPy y Pandas para preparar y registrar los resultados."
]:
    text("• " + item)
story.append(PageBreak())

# DIAPOSITIVA 3: FLUJO
title("2. Funcionamiento de EcoSort AI")
for item in [
    "1. El usuario ingresa el área del papel y selecciona una imagen.",
    "2. OpenCV lee la imagen, la redimensiona a 640 × 480 y genera una versión en escala de grises.",
    "3. El modelo Keras realiza la estimación del peso.",
    "4. El modelo convertido a TensorFlow Lite realiza la misma inferencia.",
    "5. El programa compara ambas predicciones y guarda los resultados."
]:
    text(item)
story.append(Spacer(1, 0.4*cm))
image("arquitectura.png", width=20*cm, height=9*cm)
story.append(PageBreak())

# DIAPOSITIVA 4: RESULTADOS
title("3. Resultados de las pruebas")
text("Prueba de inferencia con un área de 500 cm²:")
text("Predicción Keras: 4.0041 g")
text("Predicción TensorFlow Lite: 4.0041 g")
text("Diferencia entre predicciones: 0.0 g")
story.append(Spacer(1, 0.3*cm))
csv_table("comparacion_tres_areas.csv")
story.append(Spacer(1, 0.5*cm))
text("Comparación del tamaño de los modelos:")
csv_table("tamanos_modelos.csv")
story.append(PageBreak())

# DIAPOSITIVA 5: EVIDENCIAS
title("4. Procesamiento de imágenes")
image("papel_redimensionado.jpg", width=12*cm, height=7*cm)
story.append(Paragraph("Imagen redimensionada con OpenCV", styles["CenterText"]))
story.append(Spacer(1, 0.3*cm))
image("papel_gris.jpg", width=12*cm, height=7*cm)
story.append(Paragraph("Imagen convertida a escala de grises", styles["CenterText"]))
story.append(PageBreak())

# DIAPOSITIVA 6: RESULTADO Y CONCLUSIONES
title("5. Conclusiones")
image("resultado_peso.jpg", width=15*cm, height=8*cm)
for item in [
    "Se integró OpenCV para el procesamiento de imágenes.",
    "Se convirtió el modelo Keras a TensorFlow Lite.",
    "Las predicciones de ambos modelos fueron iguales o presentaron diferencias mínimas en las pruebas.",
    "TensorFlow Lite ocupa menos espacio que el modelo Keras original.",
    "La inferencia local representa una aplicación de Edge Computing. Fog Computing y TinyML quedan como posibles ampliaciones."
]:
    text("• " + item)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(green)
    canvas.setFont("Helvetica", 9)
    canvas.drawString(1.5*cm, 0.7*cm, "SENATI | Proyecto EcoSort AI")
    canvas.drawRightString(W-1.5*cm, 0.7*cm, f"Diapositiva {doc.page} de 6")
    canvas.restoreState()

pdf = SimpleDocTemplate(
    str(out), pagesize=landscape(A4),
    rightMargin=1.5*cm, leftMargin=1.5*cm,
    topMargin=1.2*cm, bottomMargin=1.5*cm
)
pdf.build(story, onFirstPage=footer, onLaterPages=footer)

print("PRESENTACION PDF CREADA:", out.resolve())
print("TAMAÑO:", out.stat().st_size, "bytes")
