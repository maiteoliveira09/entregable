from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
EVI = ROOT / "Evidencias" / "Tarea02"
OUT = BASE / "Informe_2_EcoSort_AI_FINAL.pdf"

W, H = A4
VERDE = colors.HexColor("#246B45")
OSCURO = colors.HexColor("#174B32")
CLARO = colors.HexColor("#EAF3ED")
GRIS = colors.HexColor("#5B655F")
NEGRO = colors.HexColor("#202820")
BORDE = colors.HexColor("#D8E3DC")
BLANCO = colors.white

styles = {
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5,
        leading=14, textColor=NEGRO, alignment=TA_JUSTIFY, spaceAfter=7),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=8,
        leading=11, textColor=GRIS),
    "center": ParagraphStyle("center", fontName="Helvetica", fontSize=9,
        leading=13, textColor=GRIS, alignment=TA_CENTER),
    "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.5,
        leading=14, leftIndent=14, firstLineIndent=-9,
        textColor=NEGRO, spaceAfter=5),
    "table": ParagraphStyle("table", fontName="Helvetica", fontSize=7.7,
        leading=9.5, textColor=NEGRO),
    "tablehead": ParagraphStyle("tablehead", fontName="Helvetica-Bold",
        fontSize=7.7, leading=9.5, textColor=BLANCO, alignment=TA_CENTER),
}

c = canvas.Canvas(str(OUT), pagesize=A4)
c.setTitle("Informe 2 - Clasificación de residuos - EcoSort AI")
c.setAuthor("Maite Alina Oliveira Chujandama")

def paragraph(text, x, y, width, style="body"):
    p = Paragraph(text, styles[style])
    _, height = p.wrap(width, H)
    p.drawOn(c, x, y-height)
    return y-height

def header(title, page):
    c.setFillColor(VERDE)
    c.rect(0, H-12, W, 12, fill=1, stroke=0)
    c.setFillColor(OSCURO)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(48, H-38, "SENATI  |  INFORME 2  |  ECOSORT AI")
    c.setStrokeColor(BORDE)
    c.line(48, H-47, W-48, H-47)
    c.setFillColor(OSCURO)
    c.setFont("Helvetica-Bold", 17)
    c.drawString(48, H-82, title)
    c.setStrokeColor(BORDE)
    c.line(48, 38, W-48, 38)
    c.setFillColor(GRIS)
    c.setFont("Helvetica", 7.5)
    c.drawString(48, 24, "PROYECTO ECOSORT AI  |  TALLER DE DESARROLLO DE APLICACIONES CON MACHINE LEARNING")
    c.drawRightString(W-48, 24, f"Página {page}")

def new_page(title, page):
    header(title, page)
    return H-108

def finish():
    c.showPage()

def bullet(text, x, y, width):
    return paragraph("• " + text, x, y, width, "bullet") - 2

def image_box(filename, x, y, maxw, maxh, caption):
    path = EVI / filename
    if not path.exists():
        raise FileNotFoundError(f"Falta evidencia: {path}")
    img = ImageReader(str(path))
    iw, ih = img.getSize()
    scale = min(maxw/iw, maxh/ih)
    dw, dh = iw*scale, ih*scale
    dx = x+(maxw-dw)/2
    dy = y-maxh+(maxh-dh)/2
    c.setFillColor(colors.HexColor("#F8FAF8"))
    c.roundRect(x, y-maxh, maxw, maxh, 7, fill=1, stroke=0)
    c.drawImage(img, dx, dy, width=dw, height=dh,
                preserveAspectRatio=True, mask="auto")
    c.setFillColor(GRIS)
    c.setFont("Helvetica-Oblique", 8)
    c.drawCentredString(W/2, y-maxh-15, caption)

def draw_table(data, x, y, widths):
    converted = []
    for ri, row in enumerate(data):
        converted.append([
            Paragraph(str(v), styles["tablehead"] if ri == 0 else styles["table"])
            for v in row
        ])
    t = Table(converted, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 0.5, BORDE),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("LEFTPADDING", (0,0), (-1,-1), 5),
        ("RIGHTPADDING", (0,0), (-1,-1), 5),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("BACKGROUND", (0,0), (-1,0), VERDE),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [BLANCO, CLARO]),
    ]))
    tw, th = t.wrapOn(c, W, H)
    t.drawOn(c, x, y-th)
    return y-th

# PÁGINA 1: PORTADA
c.setFillColor(BLANCO)
c.rect(0, 0, W, H, fill=1, stroke=0)
c.setFillColor(VERDE)
c.rect(0, H-15, W, 15, fill=1, stroke=0)
c.setStrokeColor(BORDE)
c.setLineWidth(1.2)
c.roundRect(34, 34, W-68, H-68, 12, fill=0, stroke=1)

c.setFillColor(OSCURO)
c.setFont("Helvetica-Bold", 17)
c.drawCentredString(W/2, H-115, "SENATI")
c.setFillColor(GRIS)
c.setFont("Helvetica", 9)
c.drawCentredString(W/2, H-137, "SERVICIO NACIONAL DE ADIESTRAMIENTO EN TRABAJO INDUSTRIAL")
c.setStrokeColor(VERDE)
c.setLineWidth(2)
c.line(125, H-165, W-125, H-165)

c.setFillColor(VERDE)
c.setFont("Helvetica-Bold", 15)
c.drawCentredString(W/2, H-225, "INFORME 2")
c.setFillColor(OSCURO)
c.setFont("Helvetica-Bold", 25)
c.drawCentredString(W/2, H-270, "PROYECTO")
c.drawCentredString(W/2, H-302, "ECOSORT AI")
c.setFillColor(GRIS)
c.setFont("Helvetica", 11)
c.drawCentredString(W/2, H-337, "Clasificación de residuos mediante Machine Learning")

c.setFillColor(CLARO)
c.roundRect(72, 195, W-144, 225, 10, fill=1, stroke=0)
c.setFillColor(OSCURO)
c.setFont("Helvetica-Bold", 10)
c.drawString(94, 390, "DATOS DEL ESTUDIANTE")
c.setStrokeColor(BORDE)
c.line(94, 378, W-94, 378)

datos = [
    ("Estudiante", "Maite Alina Oliveira Chujandama"),
    ("Carrera", "Ingeniería de Software con Inteligencia Artificial"),
    ("Semestre", "V"),
    ("Curso", "Taller de Desarrollo de Aplicaciones con Machine Learning"),
    ("Programa", "PIAD-528"),
    ("Fecha", "13 de diciembre de 2026"),
]
yy = 352
for label, value in datos:
    c.setFillColor(GRIS)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(94, yy, label + ":")
    c.setFillColor(NEGRO)
    c.setFont("Helvetica", 8.5)
    c.drawString(178, yy, value)
    yy -= 27

c.setFillColor(VERDE)
c.roundRect(155, 115, W-310, 30, 15, fill=1, stroke=0)
c.setFillColor(BLANCO)
c.setFont("Helvetica-Bold", 9)
c.drawCentredString(W/2, 126, "PROYECTO ACADÉMICO")
c.setFillColor(GRIS)
c.setFont("Helvetica", 8)
c.drawCentredString(W/2, 72, "SENATI  •  V SEMESTRE  •  2026")
finish()

# PÁGINA 2
y = new_page("1. Introducción y planteamiento", 2)
y = paragraph(
    "EcoSort AI es un proyecto académico que aplica técnicas de inteligencia artificial "
    "para apoyar la identificación de residuos. En esta segunda tarea se desarrolla un "
    "clasificador de imágenes capaz de reconocer tres categorías: papel, plástico y cartón.",
    48, y, W-96)
y = paragraph(
    "La clasificación automática puede ayudar a organizar los residuos y facilitar su "
    "separación. Para ello, el sistema analiza una imagen y calcula las probabilidades "
    "asociadas a las clases disponibles. La aplicación presenta la categoría con mayor "
    "probabilidad y un porcentaje de confianza.", 48, y-7, W-96)
y = paragraph("<b>Objetivo general</b>", 48, y-12, W-96)
y = paragraph(
    "Desarrollar e integrar un modelo de clasificación de imágenes en una aplicación web "
    "para identificar residuos de papel, plástico y cartón mediante herramientas de "
    "Machine Learning y visión por computadora.", 48, y-5, W-96)
y = paragraph("<b>Objetivos específicos</b>", 48, y-10, W-96)
for item in [
    "Organizar un conjunto de imágenes en tres categorías.",
    "Entrenar y evaluar un modelo de clasificación.",
    "Comparar versiones del modelo y seleccionar la de mejor resultado.",
    "Integrar el modelo en una aplicación web.",
    "Evaluar las predicciones mediante imágenes de prueba.",
    "Documentar los resultados y las evidencias obtenidas."
]:
    y = bullet(item, 55, y-4, W-110)
finish()

# PÁGINA 3
y = new_page("2. Datos y preparación del conjunto", 3)
y = paragraph(
    "Para el entrenamiento se organizaron las imágenes en carpetas independientes "
    "correspondientes a papel, plástico y cartón. El conjunto se dividió en datos de "
    "entrenamiento y datos de prueba, manteniendo las imágenes de prueba separadas "
    "durante el entrenamiento.", 48, y, W-96)
tabla = [
    ["Categoría", "Entrenamiento", "Prueba", "Total"],
    ["Papel", "15", "5", "20"],
    ["Plástico", "15", "5", "20"],
    ["Cartón", "15", "5", "20"],
    ["Total", "45", "15", "60"],
]
y = draw_table(tabla, 48, y-15, [145, 110, 100, 100])
y = paragraph(
    "El conjunto utilizado contiene 60 imágenes: 45 para entrenamiento y 15 para "
    "evaluación. Esta distribución permite comprobar el comportamiento del modelo con "
    "imágenes que no se utilizaron para ajustar sus parámetros.", 48, y-22, W-96)
y = paragraph("<b>Preparación realizada</b>", 48, y-12, W-96)
for item in [
    "Separación de las imágenes por categoría.",
    "Verificación de las cantidades de entrenamiento y prueba.",
    "Uso de las imágenes de prueba para medir el rendimiento.",
    "Organización de los archivos para facilitar su evaluación."
]:
    y = bullet(item, 55, y-4, W-110)
finish()

# PÁGINA 4
y = new_page("3. Herramientas y metodología", 4)
herramientas = [
    ["Herramienta", "Uso dentro del proyecto"],
    ["Python", "Desarrollo de scripts y evaluación del modelo."],
    ["TensorFlow / Keras", "Entrenamiento, carga y evaluación del clasificador."],
    ["MobileNetV2", "Modelo base utilizado mediante transferencia de aprendizaje."],
    ["TensorFlow.js", "Integración del modelo en el entorno web."],
    ["Flask", "Ejecución de la aplicación web desde Python."],
    ["Teachable Machine", "Herramienta utilizada para realizar pruebas comparativas."],
]
y = draw_table(herramientas, 48, y-5, [130, W-226])
y = paragraph(
    "Se utilizó MobileNetV2 como modelo base de transferencia de aprendizaje. "
    "Inicialmente se mantuvieron congeladas sus capas y se entrenó una nueva capa "
    "clasificadora para las tres categorías. Posteriormente se realizó un ajuste fino "
    "de algunas capas para adaptar el modelo al conjunto de imágenes del proyecto.",
    48, y-20, W-96)
y = paragraph(
    "Se compararon diferentes versiones del clasificador y se seleccionó "
    "clasificador_residuos_mejorado_v2.keras por obtener el mejor resultado registrado "
    "en las 15 imágenes de prueba: 13 aciertos.", 48, y-8, W-96)
finish()

# PÁGINA 5
y = new_page("4. Aplicación web y clasificación", 5)
y = paragraph(
    "El modelo seleccionado se integró en una aplicación web que permite cargar una "
    "imagen para obtener una predicción. La aplicación presenta la categoría estimada "
    "y el porcentaje de confianza correspondiente.", 48, y, W-96)
y = paragraph(
    "La aplicación utiliza un umbral de confianza del 70 %. Cuando la confianza no "
    "alcanza ese valor, se muestra el mensaje «Resultado incierto». Esta condición "
    "permite advertir al usuario cuando la predicción no tiene suficiente seguridad.",
    48, y-8, W-96)
y = paragraph("<b>Flujo general de funcionamiento</b>", 48, y-14, W-96)
for item in [
    "El usuario selecciona una imagen de residuo.",
    "La aplicación prepara la imagen para el modelo.",
    "El clasificador calcula las probabilidades de las tres categorías.",
    "Se identifica la categoría con mayor probabilidad.",
    "Se muestra la predicción y su nivel de confianza.",
    "Si la confianza es inferior al 70 %, se indica un resultado incierto."
]:
    y = bullet(item, 55, y-5, W-110)
y = paragraph(
    "La integración permite utilizar el modelo desde una interfaz web, acercando "
    "la clasificación automática a una experiencia de uso sencilla.", 48, y-8, W-96)
finish()

# PÁGINA 6
y = new_page("5. Evidencia de clasificación con Python", 6)
image_box("evidencia python-papel.png", 58, y-18, W-116, 440,
          "Figura 1. Evidencia de clasificación de papel mediante Python.")
finish()

# PÁGINA 7
y = new_page("6. Comparación con Teachable Machine", 7)
image_box("evidencia teachable-plastico.png", 58, y-18, W-116, 440,
          "Figura 2. Evidencia de clasificación de plástico con Teachable Machine.")
finish()

# PÁGINA 8
y = new_page("7. Evaluación y resultados", 8)
y = paragraph(
    "El modelo seleccionado se evaluó con las 15 imágenes reservadas para prueba. "
    "Se registraron 13 predicciones correctas y 2 predicciones incorrectas, lo que "
    "representa una exactitud de 86.67 %.", 48, y, W-96)
resumen = [
    ["Indicador", "Resultado"],
    ["Imágenes evaluadas", "15"],
    ["Predicciones correctas", "13"],
    ["Predicciones incorrectas", "2"],
    ["Exactitud", "86.67 %"],
    ["Umbral de confianza de la aplicación", "70 %"],
]
y = draw_table(resumen, 48, y-12, [260, 180])
y = paragraph(
    "La imagen papel16.jpg fue clasificada como papel con 54.16 % de confianza. "
    "Aunque la clase predicha coincide con la esperada, la aplicación la presenta "
    "como resultado incierto debido a que no alcanza el umbral del 70 %.", 48, y-18, W-96)
y = paragraph(
    "Los dos errores registrados corresponden a papel18.jpg y papel19.jpg, que fueron "
    "clasificadas como cartón. Ambos casos muestran que el modelo todavía tiene "
    "dificultades para distinguir algunas imágenes de papel de la categoría cartón.",
    48, y-8, W-96)
finish()

# PÁGINA 9
y = new_page("8. Matriz de confusión y análisis", 9)
image_box("matriz_confusion.png", 65, y-15, W-130, 385,
          "Figura 3. Matriz de confusión del clasificador EcoSort AI.")
finish()

# PÁGINA 10
y = new_page("9. Evidencia del informe de clasificación", 10)
image_box("informe_clasificacion.txt.png", 65, y-12, W-130, 300,
          "Figura 4. Evidencia del informe de clasificación.")
finish()

# PÁGINA 11
y = new_page("10. Formatos de exportación y mejoras", 11)
y = paragraph(
    "<b>Formato HDF5 (.h5).</b> Es un formato utilizado para guardar modelos de "
    "Keras y facilitar su carga y utilización desde Python. Permite conservar la "
    "estructura y los parámetros del modelo.", 48, y, W-96)
y = paragraph(
    "<b>TensorFlow.js.</b> Permite ejecutar modelos de aprendizaje automático en "
    "aplicaciones web mediante JavaScript. La exportación utiliza archivos como "
    "model.json y archivos de pesos para cargar el modelo desde el navegador.",
    48, y-12, W-96)
tabla = [
    ["Característica", "HDF5 (.h5)", "TensorFlow.js"],
    ["Entorno", "Python y Keras", "JavaScript y navegador"],
    ["Archivos", "Un archivo de modelo", "model.json y archivos de pesos"],
    ["Uso", "Guardar y cargar modelos", "Ejecutar modelos en aplicaciones web"],
    ["Integración", "Aplicaciones Python", "Aplicaciones web"],
]
y = draw_table(tabla, 48, y-12, [105, 155, 180])
y = paragraph("<b>Mejoras propuestas</b>", 48, y-18, W-96)
for item in [
    "Ampliar el conjunto de imágenes de papel y cartón.",
    "Incorporar fotografías con distintos fondos, iluminación y perspectivas.",
    "Continuar evaluando el modelo con imágenes independientes.",
    "Revisar los casos de baja confianza antes de mostrar una clasificación definitiva."
]:
    y = bullet(item, 55, y-4, W-110)
finish()


# PÁGINA 12
y = new_page("11. Conclusiones", 12)
y = paragraph(
    "El desarrollo de EcoSort AI permitió aplicar técnicas de Machine Learning "
    "para reconocer residuos de papel, plástico y cartón mediante imágenes.",
    48, y, W-96)
for item in [
    "Se desarrolló un clasificador para papel, plástico y cartón.",
    "Se organizó un conjunto de 60 imágenes, con 45 para entrenamiento y 15 para prueba.",
    "Se integró el modelo seleccionado en una aplicación web.",
    "La evaluación registró 13 aciertos de 15 imágenes, equivalente a 86.67 %.",
    "La aplicación utiliza un umbral de confianza del 70 % para advertir resultados inciertos.",
    "Los errores observados indican que es necesario ampliar las imágenes de papel."
]:
    y = bullet(item, 55, y-8, W-110)
finish()

c.save()

from pypdf import PdfReader
pdf = PdfReader(str(OUT))
imagenes = sum(len(p.images) for p in pdf.pages)

print("\nINFORME 2 GENERADO")
print("Archivo:", OUT)
print("Páginas:", len(pdf.pages))
print("Imágenes incorporadas:", imagenes)
print("Tamaño:", OUT.stat().st_size, "bytes")
print("VERIFICACIÓN:", "CORRECTA" if len(pdf.pages) == 12 and imagenes >= 4 else "REVISAR")

