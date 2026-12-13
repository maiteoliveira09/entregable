from pathlib import Path
import csv
import os
import math

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, KeepTogether
)
from pypdf import PdfReader, PdfWriter

BASE = Path(__file__).resolve().parent
TAREA = BASE / "Tarea04"
PDF = BASE / "Informe_EcoSort.pdf"
ANEXO = BASE / "_anexo_tarea04_temporal.pdf"
UNIDO = BASE / "_informe_ecosort_temporal.pdf"

if not PDF.exists():
    raise FileNotFoundError(f"No se encontró el informe original: {PDF}")

for archivo in [
    TAREA / "peso_papel.keras",
    TAREA / "peso_papel.tflite",
    TAREA / "resultados" / "comparacion_modelos.csv",
    TAREA / "resultados" / "resultado_estimacion.txt",
]:
    if not archivo.exists():
        raise FileNotFoundError(f"Falta un archivo necesario: {archivo}")

VERDE = colors.HexColor("#286447")
VERDE_CLARO = colors.HexColor("#E2EEE4")
GRIS = colors.HexColor("#52635A")
NEGRO = colors.HexColor("#202820")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="PortadaEco", parent=styles["Title"], fontName="Helvetica-Bold",
    fontSize=21, leading=27, textColor=VERDE, alignment=TA_CENTER,
    spaceAfter=12
))
styles.add(ParagraphStyle(
    name="SubEco", parent=styles["Normal"], fontSize=11, leading=16,
    textColor=GRIS, alignment=TA_CENTER, spaceAfter=14
))
styles.add(ParagraphStyle(
    name="H1Eco", parent=styles["Heading1"], fontSize=15, leading=19,
    textColor=VERDE, spaceBefore=9, spaceAfter=8
))
styles.add(ParagraphStyle(
    name="H2Eco", parent=styles["Heading2"], fontSize=11, leading=14,
    textColor=VERDE, spaceBefore=7, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="BodyEco", parent=styles["BodyText"], fontSize=9, leading=13,
    textColor=NEGRO, alignment=TA_LEFT, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="SmallEco", parent=styles["BodyText"], fontSize=8, leading=10,
    textColor=GRIS, alignment=TA_CENTER
))

def P(text, style="BodyEco"):
    return Paragraph(text, styles[style])

def pie(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(VERDE)
    canvas.setLineWidth(0.6)
    canvas.line(18*mm, 15*mm, w-18*mm, 15*mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(GRIS)
    canvas.drawString(18*mm, 10*mm, "EcoSort AI | Anexo de la Tarea 4")
    canvas.drawRightString(w-18*mm, 10*mm, f"Página {doc.page}")
    canvas.restoreState()

story = []

# PORTADA DEL ANEXO
story += [
    Spacer(1, 17*mm),
    P("ECOSORT AI", "PortadaEco"),
    P("TAREA 04", "PortadaEco"),
    P("Integración de herramientas de inteligencia artificial en el desarrollo de software", "SubEco"),
    Spacer(1, 8*mm),
    P("<b>Informe técnico complementario</b>", "H1Eco"),
    P(
        "Esta sección incorpora la cuarta actividad del proyecto EcoSort AI. "
        "Se documenta la estimación del peso del papel mediante un modelo de "
        "aprendizaje automático y la comparación de su ejecución en Keras y "
        "TensorFlow Lite.",
        "BodyEco"
    ),
    P("1. Objetivo", "H1Eco"),
    P(
        "Implementar y evaluar un modelo de regresión para estimar el peso del "
        "papel a partir del área proporcionada, y convertir el modelo al formato "
        "TensorFlow Lite para analizar su uso en dispositivos con recursos limitados.",
        "BodyEco"
    ),
    P("2. Herramientas y tecnologías", "H1Eco"),
    P(
        "<b>Python:</b> lenguaje utilizado para desarrollar el procedimiento.<br/>"
        "<b>TensorFlow y Keras:</b> carga y ejecución del modelo de estimación.<br/>"
        "<b>TensorFlow Lite:</b> conversión y ejecución optimizada del modelo.<br/>"
        "<b>OpenCV:</b> procesamiento de la imagen, conversión a escala de grises "
        "y redimensionamiento.<br/>"
        "<b>CSV:</b> registro de los resultados de comparación.",
        "BodyEco"
    ),
    P("3. Procedimiento desarrollado", "H1Eco"),
    P(
        "Se utiliza una fotografía de papel como entrada. La imagen se procesa "
        "mediante redimensionamiento y conversión a escala de grises. El área "
        "del papel se introduce manualmente y se valida dentro del rango "
        "establecido por el programa. Posteriormente, el modelo Keras estima "
        "el peso y se compara el resultado con la inferencia del modelo "
        "convertido a TensorFlow Lite.",
        "BodyEco"
    ),
    P(
        "<b>Importante:</b> el área se ingresa manualmente; el sistema no realiza "
        "una detección automática del área mediante OpenCV.",
        "BodyEco"
    ),
    PageBreak()
]

# RESULTADOS
story += [
    P("4. Resultados y comparación de modelos", "H1Eco"),
    P(
        "Se compararon los tamaños de los modelos originales y convertidos. "
        "La conversión a TensorFlow Lite permite reducir el espacio requerido "
        "para almacenar el modelo.",
        "BodyEco"
    )
]

keras_size = (TAREA / "peso_papel.keras").stat().st_size
tflite_size = (TAREA / "peso_papel.tflite").stat().st_size
reduction = (1 - tflite_size / keras_size) * 100

model_table = [
    ["Indicador", "Keras", "TensorFlow Lite"],
    ["Archivo", "peso_papel.keras", "peso_papel.tflite"],
    ["Tamaño", f"{keras_size:,} bytes", f"{tflite_size:,} bytes"],
    ["Reducción de tamaño", "—", f"{reduction:.2f} %"]
]
t = Table(model_table, colWidths=[48*mm, 55*mm, 55*mm], repeatRows=1)
t.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), VERDE),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("BACKGROUND", (0,1), (-1,-1), colors.white),
    ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#B7C9BC")),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTNAME", (0,1), (-1,-1), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,-1), 8),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING", (0,0), (-1,-1), 6),
    ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 7),
    ("BOTTOMPADDING", (0,0), (-1,-1), 7),
]))
story += [t, Spacer(1, 8)]

# Tabla de comparación obtenida del CSV real
csv_path = TAREA / "resultados" / "comparacion_modelos.csv"
with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.reader(f))

story.append(P("4.1 Comparación de inferencias registrada", "H2Eco"))
if rows:
    clean = []
    for row in rows:
        clean.append([str(x)[:45] for x in row])
    col_count = max(len(r) for r in clean)
    clean = [r + [""] * (col_count-len(r)) for r in clean]
    widths = [160*mm/col_count] * col_count
    tab = Table(clean, colWidths=widths, repeatRows=1)
    tab.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), VERDE),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#B7C9BC")),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,-1), 7),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, VERDE_CLARO]),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ]))
    story.append(tab)
else:
    story.append(P("El archivo CSV no contiene filas de datos.", "BodyEco"))

story += [
    Spacer(1, 8),
    P("4.2 Archivo de resultados de ejecución", "H2Eco")
]
txt_path = TAREA / "resultados" / "resultado_estimacion.txt"
txt = txt_path.read_text(encoding="utf-8-sig", errors="replace").strip()
if txt:
    txt = txt.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    story.append(P(txt.replace("\n", "<br/>"), "BodyEco"))
else:
    story.append(P("El archivo de resultados está vacío.", "BodyEco"))

story += [
    P("5. Análisis", "H1Eco"),
    P(
        f"El modelo TensorFlow Lite ocupa {tflite_size:,} bytes frente a "
        f"{keras_size:,} bytes del modelo Keras, lo que representa una "
        f"reducción aproximada del {reduction:.2f} %. Esta reducción favorece "
        "el almacenamiento y despliegue en entornos con memoria limitada. "
        "La comparación de inferencias se registra en el archivo CSV generado "
        "por el programa.",
        "BodyEco"
    ),
    P("6. Aplicación de conceptos", "H1Eco"),
    P(
        "<b>TinyML:</b> enfoque que permite ejecutar modelos de aprendizaje "
        "automático en dispositivos con recursos limitados.<br/>"
        "<b>Edge AI:</b> ejecución de inferencias cerca del lugar donde se "
        "generan los datos, reduciendo la dependencia de servicios remotos.<br/>"
        "<b>Fog Computing:</b> arquitectura que distribuye parte del "
        "procesamiento entre dispositivos cercanos y recursos intermedios.",
        "BodyEco"
    ),
    PageBreak()
]

# EVIDENCIAS VISUALES
story += [
    P("7. Evidencias del procesamiento", "H1Eco"),
    P(
        "Las siguientes imágenes corresponden a los archivos existentes en "
        "Tarea04/imagenes y documentan las etapas del procesamiento.",
        "BodyEco"
    )
]

evidencias = [
    ("original.jpg", "Imagen original de entrada"),
    ("papel.jpg", "Fotografía del papel utilizada"),
    ("redimensionada.jpg", "Imagen redimensionada"),
    ("escala_grises.jpg", "Conversión a escala de grises"),
    ("resultado.jpg", "Resultado visual generado")
]


from reportlab.lib.utils import ImageReader

for filename, caption in evidencias:
    path = TAREA / "imagenes" / filename
    if not path.exists():
        continue

    reader = ImageReader(str(path))
    iw, ih = reader.getSize()
    max_w, max_h = 76*mm, 48*mm
    scale = min(max_w / iw, max_h / ih)
    img = Image(str(path), width=iw*scale, height=ih*scale)

    grid = Table(
        [[img, P(caption, "SmallEco")]],
        colWidths=[80*mm, 80*mm]
    )
    grid.setStyle(TableStyle([
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("ALIGN", (0,0), (0,0), "CENTER"),
        ("LEFTPADDING", (0,0), (-1,-1), 4),
        ("RIGHTPADDING", (0,0), (-1,-1), 4),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ]))
    story.append(grid)
    story.append(Spacer(1, 5))

story += [
    P("8. Archivos generados", "H1Eco"),
    P(
        "La implementación y sus resultados se encuentran organizados en "
        "la carpeta Tarea04:<br/>"
        "• tarea04.py: código fuente del procedimiento.<br/>"
        "• peso_papel.keras: modelo Keras.<br/>"
        "• peso_papel.tflite: modelo convertido.<br/>"
        "• resultados/comparacion_modelos.csv: comparación de inferencias.<br/>"
        "• resultados/resultado_estimacion.txt: salida de ejecución.<br/>"
        "• imagenes/: evidencias del procesamiento.",
        "BodyEco"
    ),
    P("9. Conclusiones", "H1Eco"),
    P(
        "Se integraron herramientas de inteligencia artificial y procesamiento "
        "de imágenes para desarrollar una estimación del peso del papel. "
        "La conversión del modelo a TensorFlow Lite redujo considerablemente "
        "su tamaño, mostrando una alternativa para su despliegue en dispositivos "
        "con recursos limitados. La actividad permitió relacionar el desarrollo "
        "de modelos de aprendizaje automático con conceptos de TinyML y Edge AI. "
        "La estimación depende del área ingresada manualmente y de los datos "
        "aprendidos por el modelo.",
        "BodyEco"
    )
]

doc = SimpleDocTemplate(
    str(ANEXO), pagesize=A4,
    rightMargin=18*mm, leftMargin=18*mm,
    topMargin=18*mm, bottomMargin=22*mm,
    title="EcoSort AI - Tarea 4",
    author="Proyecto académico EcoSort AI"
)
doc.build(story, onFirstPage=pie, onLaterPages=pie)

# Integrar el anexo al PDF original sin reconstruir sus páginas.
with open(PDF, "rb") as source, open(ANEXO, "rb") as appendix:
    original_reader = PdfReader(source)
    appendix_reader = PdfReader(appendix)

    if original_reader.is_encrypted:
        raise RuntimeError("El PDF original está protegido con contraseña.")

    paginas_originales = len(original_reader.pages)
    paginas_anexo = len(appendix_reader.pages)

    writer = PdfWriter()
    for page in original_reader.pages:
        writer.add_page(page)
    for page in appendix_reader.pages:
        writer.add_page(page)

    with open(UNIDO, "wb") as output:
        writer.write(output)

# Verificar el PDF nuevo antes de reemplazar el original.
with open(UNIDO, "rb") as check:
    verificacion = PdfReader(check)
    paginas_finales = len(verificacion.pages)

if paginas_finales != paginas_originales + paginas_anexo:
    raise RuntimeError("La verificación de páginas no coincide. El original no se modificó.")

os.replace(UNIDO, PDF)
ANEXO.unlink(missing_ok=True)

print("\nINFORME ACTUALIZADO CORRECTAMENTE")
print(f"Archivo: {PDF}")
print(f"Páginas originales conservadas: {paginas_originales}")
print(f"Páginas agregadas de Tarea 4: {paginas_anexo}")
print(f"Total de páginas: {paginas_finales}")
print(f"Tamaño final: {PDF.stat().st_size:,} bytes")
