from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

BASE = Path(__file__).resolve().parent
RES = BASE / "resultados"
OUT = BASE / "Informe_HT04.pdf"

W, H = A4
VERDE = colors.HexColor("#246B45")
VERDE_OSCURO = colors.HexColor("#174B32")
VERDE_CLARO = colors.HexColor("#EAF3ED")
GRIS = colors.HexColor("#5B655F")
NEGRO = colors.HexColor("#202820")
BORDE = colors.HexColor("#D8E3DC")
BLANCO = colors.white

styles = {
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=10.2,
        leading=15, textColor=NEGRO, alignment=TA_JUSTIFY, spaceAfter=8),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=8.5,
        leading=12, textColor=GRIS, alignment=TA_LEFT),
    "center": ParagraphStyle("center", fontName="Helvetica", fontSize=10,
        leading=15, textColor=GRIS, alignment=TA_CENTER),
    "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=10,
        leading=15, leftIndent=14, firstLineIndent=-9,
        textColor=NEGRO, spaceAfter=6),
    "table": ParagraphStyle("table", fontName="Helvetica", fontSize=8.5,
        leading=11, textColor=NEGRO, alignment=TA_LEFT),
    "tablehead": ParagraphStyle("tablehead", fontName="Helvetica-Bold",
        fontSize=8.5, leading=11, textColor=BLANCO, alignment=TA_CENTER),
}

c = canvas.Canvas(str(OUT), pagesize=A4)
c.setTitle("Informe HT-04 - Proyecto EcoSort AI")
c.setAuthor("Maite Alina Oliveira Chujandama")

def paragraph(text, x, y, width, style="body"):
    p = Paragraph(text, styles[style])
    _, height = p.wrap(width, H)
    p.drawOn(c, x, y-height)
    return y-height

def header(title, page):
    c.setFillColor(VERDE)
    c.rect(0, H-12, W, 12, fill=1, stroke=0)
    c.setFillColor(VERDE_OSCURO)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(48, H-38, "SENATI  |  INFORME HT-04  |  ECOSORT AI")
    c.setStrokeColor(BORDE)
    c.line(48, H-47, W-48, H-47)
    c.setFillColor(VERDE_OSCURO)
    c.setFont("Helvetica-Bold", 19)
    c.drawString(48, H-83, title)
    c.setStrokeColor(BORDE)
    c.line(48, 38, W-48, 38)
    c.setFillColor(GRIS)
    c.setFont("Helvetica", 8)
    c.drawString(48, 24, "PROYECTO ECOSORT AI  |  TALLER DE DESARROLLO DE APLICACIONES CON MACHINE LEARNING")
    c.drawRightString(W-48, 24, f"Página {page}")

def new_page(title, page):
    header(title, page)
    return H-112

def finish():
    c.showPage()

def bullet(text, x, y, width):
    return paragraph("• " + text, x, y, width, "bullet") - 3

def image_box(filename, x, y, maxw, maxh, caption):
    path = RES / filename
    if not path.exists():
        c.setStrokeColor(BORDE)
        c.rect(x, y-maxh, maxw, maxh, fill=0, stroke=1)
        paragraph("No se encontró el archivo: " + filename, x+10, y-20, maxw-20, "small")
        print("ADVERTENCIA: falta imagen", path)
        return
    img = ImageReader(str(path))
    iw, ih = img.getSize()
    scale = min(maxw/iw, maxh/ih)
    dw, dh = iw*scale, ih*scale
    dx = x+(maxw-dw)/2
    dy = y-maxh+(maxh-dh)/2
    c.setFillColor(colors.HexColor("#F8FAF8"))
    c.roundRect(x, y-maxh, maxw, maxh, 7, fill=1, stroke=0)
    c.drawImage(img, dx, dy, width=dw, height=dh, preserveAspectRatio=True, mask="auto")
    c.setFillColor(GRIS)
    c.setFont("Helvetica-Oblique", 8.5)
    c.drawCentredString(W/2, y-maxh-17, caption)

def draw_table(data, x, y, widths, header_row=True):
    converted = []
    for ri, row in enumerate(data):
        converted.append([
            Paragraph(str(v), styles["tablehead"] if header_row and ri == 0 else styles["table"])
            for v in row
        ])
    t = Table(converted, colWidths=widths, repeatRows=1 if header_row else 0)
    commands = [
        ("GRID", (0,0), (-1,-1), 0.5, BORDE),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("LEFTPADDING", (0,0), (-1,-1), 7),
        ("RIGHTPADDING", (0,0), (-1,-1), 7),
        ("TOPPADDING", (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
    ]
    if header_row:
        commands.append(("BACKGROUND", (0,0), (-1,0), VERDE))
        if len(data) > 1:
            commands.append(("ROWBACKGROUNDS", (0,1), (-1,-1), [BLANCO, VERDE_CLARO]))
    t.setStyle(TableStyle(commands))
    tw, th = t.wrapOn(c, W, H)
    t.drawOn(c, x, y-th)
    return y-th

# PÁGINA 1: CARÁTULA
c.setFillColor(BLANCO)
c.rect(0, 0, W, H, fill=1, stroke=0)
c.setFillColor(VERDE)
c.rect(0, H-15, W, 15, fill=1, stroke=0)
c.setStrokeColor(BORDE)
c.setLineWidth(1.2)
c.roundRect(34, 34, W-68, H-68, 12, fill=0, stroke=1)

c.setFillColor(VERDE_OSCURO)
c.setFont("Helvetica-Bold", 17)
c.drawCentredString(W/2, H-115, "SENATI")
c.setFillColor(GRIS)
c.setFont("Helvetica", 10)
c.drawCentredString(W/2, H-137, "SERVICIO NACIONAL DE ADIESTRAMIENTO EN TRABAJO INDUSTRIAL")

c.setStrokeColor(VERDE)
c.setLineWidth(2)
c.line(125, H-165, W-125, H-165)

c.setFillColor(VERDE)
c.setFont("Helvetica-Bold", 15)
c.drawCentredString(W/2, H-225, "INFORME 3")
c.setFillColor(VERDE_OSCURO)
c.setFont("Helvetica-Bold", 25)
c.drawCentredString(W/2, H-270, "PROYECTO")
c.drawCentredString(W/2, H-302, "ECOSORT AI")

c.setFillColor(GRIS)
c.setFont("Helvetica", 12)
c.drawCentredString(W/2, H-337, "Integración de OpenCV, TensorFlow y TensorFlow Lite")

c.setFillColor(VERDE_CLARO)
c.roundRect(78, 210, W-156, 205, 10, fill=1, stroke=0)
c.setFillColor(VERDE_OSCURO)
c.setFont("Helvetica-Bold", 10)
c.drawString(100, 385, "DATOS DEL ESTUDIANTE")
c.setStrokeColor(BORDE)
c.line(100, 374, W-100, 374)

details = [
    ("Estudiante", "Maite Alina Oliveira Chujandama"),
    ("Carrera", "Ingeniería de Software con Inteligencia Artificial"),
    ("Semestre", "V"),
    ("Curso", "Taller de Desarrollo de Aplicaciones con Machine Learning"),
    ("Fecha", "13 de diciembre de 2026"),
]
yy = 348
for label, value in details:
    c.setFillColor(GRIS)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(100, yy, label + ":")
    c.setFillColor(NEGRO)
    c.setFont("Helvetica", 9)
    c.drawString(185, yy, value)
    yy -= 29

c.setFillColor(VERDE)
c.roundRect(155, 125, W-310, 30, 15, fill=1, stroke=0)
c.setFillColor(BLANCO)
c.setFont("Helvetica-Bold", 9)
c.drawCentredString(W/2, 136, "PROYECTO ACADÉMICO")
c.setFillColor(GRIS)
c.setFont("Helvetica", 8)
c.drawCentredString(W/2, 72, "SENATI  •  V SEMESTRE  •  2026")
finish()

# PÁGINA 2
y = new_page("1. Introducción", 2)
y = paragraph(
    "EcoSort AI es un proyecto orientado al uso de inteligencia artificial para apoyar el análisis "
    "de residuos y la estimación del peso del papel. En esta tercera tarea se integran técnicas de "
    "procesamiento de imágenes y modelos de aprendizaje automático.", 48, y, W-96)
y = paragraph(
    "La solución utiliza OpenCV para preparar una imagen y TensorFlow Lite para ejecutar una versión "
    "ligera del modelo de estimación desarrollado anteriormente con TensorFlow y Keras. De esta manera, "
    "se relacionan las operaciones de visión por computadora con la ejecución de un modelo de regresión.", 48, y-8, W-96)
y = paragraph(
    "El programa recibe un área en centímetros cuadrados, procesa una imagen de papel y compara la "
    "predicción del modelo original con la del modelo convertido. Los resultados se almacenan en archivos "
    "para facilitar su revisión y documentar las pruebas realizadas.", 48, y-8, W-96)
y = paragraph("<b>Alcance de la práctica</b>", 48, y-15, W-96)
y = paragraph(
    "La ejecución y las pruebas de esta versión se realizan en una computadora. La implementación "
    "en microcontroladores o dispositivos embebidos se considera una posibilidad de trabajo futuro, "
    "no una función desplegada en esta entrega.", 48, y-5, W-96)
finish()

# PÁGINA 3
y = new_page("2. Objetivos del trabajo", 3)
y = paragraph("<b>Objetivo general</b>", 48, y, W-96)
y = paragraph(
    "Integrar herramientas de visión por computadora y aprendizaje automático para procesar una imagen "
    "y estimar el peso del papel mediante un modelo TensorFlow Lite.", 48, y-5, W-96)
y = paragraph("<b>Objetivos específicos</b>", 48, y-15, W-96)
items = [
    "Leer una imagen de papel mediante OpenCV.",
    "Redimensionar la imagen a 640 × 480 píxeles.",
    "Convertir la imagen a escala de grises.",
    "Cargar el modelo de regresión entrenado en la Tarea 1.",
    "Convertir el modelo Keras al formato TensorFlow Lite.",
    "Comparar las predicciones de ambos formatos.",
    "Registrar las diferencias y los tamaños de los modelos.",
    "Guardar imágenes procesadas y resultados en archivos.",
]
for item in items:
    y = bullet(item, 55, y-8, W-110)
finish()

# PÁGINA 4
y = new_page("3. Herramientas y tecnologías", 4)
tech = [
    ("Python", "Lenguaje utilizado para desarrollar y ejecutar el programa."),
    ("OpenCV", "Biblioteca para lectura, redimensionamiento y conversión de imágenes."),
    ("TensorFlow", "Framework utilizado para cargar y convertir el modelo."),
    ("Keras", "Interfaz utilizada para trabajar con el modelo de estimación original."),
    ("TensorFlow Lite", "Formato ligero utilizado para realizar inferencias locales."),
    ("NumPy", "Preparación de los valores numéricos de entrada."),
    ("Pandas", "Registro y exportación de los resultados en archivos CSV."),
]
data = [["Tecnología", "Función dentro del proyecto"]] + [[a,b] for a,b in tech]
y = draw_table(data, 48, y-5, [125, W-221])
y = paragraph(
    "Estas herramientas permiten integrar el procesamiento de imágenes con la inferencia de un "
    "modelo de aprendizaje automático. Cada biblioteca cumple una función dentro del flujo de trabajo "
    "y contribuye a generar resultados que pueden ser revisados posteriormente.", 48, y-24, W-96)
finish()

# PÁGINA 5
y = new_page("4. Metodología y funcionamiento", 5)
steps = [
    ("Entrada", "El usuario proporciona el área del papel y la ubicación de la imagen."),
    ("Lectura", "OpenCV abre la imagen y comprueba que pueda procesarse."),
    ("Preprocesamiento", "Se redimensiona a 640 × 480 píxeles y se convierte a escala de grises."),
    ("Modelo original", "Se carga peso_papel.keras desde la Tarea 1."),
    ("Conversión", "TensorFlow Lite genera el archivo peso_papel.tflite."),
    ("Inferencia", "Ambos modelos reciben el área como dato numérico de entrada."),
    ("Comparación", "El programa calcula la diferencia absoluta entre las predicciones."),
    ("Salida", "Se guardan imágenes, comparaciones y tamaños en la carpeta resultados."),
]
for name, desc in steps:
    y = paragraph(f"<b>{name}:</b> {desc}", 55, y-2, W-110, "body")
y = paragraph(
    "<b>Consideración importante:</b> el procesamiento de la imagen forma parte del flujo de visión "
    "por computadora; la estimación numérica se realiza con el área ingresada y el modelo de regresión. "
    "La imagen no se utiliza como entrada directa del modelo de peso.", 48, y-15, W-96)
finish()

# PÁGINA 6
y = new_page("5. Arquitectura del sistema", 6)
y = paragraph(
    "La arquitectura representa la secuencia de operaciones que realiza EcoSort AI desde la entrada "
    "del usuario hasta la generación de los archivos de salida. Se distinguen el procesamiento de "
    "imagen con OpenCV y la ruta de inferencia del modelo de regresión.", 48, y, W-96)
image_box("arquitectura.png", 58, y-20, W-116, 455,
          "Figura 1. Arquitectura del flujo de procesamiento de EcoSort AI.")
finish()

# PÁGINA 7
y = new_page("6. Procesamiento de imágenes con OpenCV", 7)
y = paragraph(
    "OpenCV se utiliza para leer la imagen seleccionada, generar una versión redimensionada y "
    "convertirla a escala de grises. Estas operaciones permiten preparar y visualizar distintas "
    "representaciones de la imagen original, además de obtener archivos de evidencia del procesamiento.",
    48, y, W-96)
image_box("papel_redimensionado.jpg", 65, y-20, W-130, 440,
          "Figura 2. Imagen de papel redimensionada a 640 × 480 píxeles.")
finish()

# PÁGINA 8
y = new_page("6.1. Conversión a escala de grises", 8)
y = paragraph(
    "La conversión a escala de grises transforma la imagen a una representación de intensidad, "
    "sin conservar la información de color. Esta operación es una etapa habitual del procesamiento "
    "digital de imágenes y permite observar la estructura visual del material.", 48, y, W-96)
image_box("papel_gris.jpg", 65, y-20, W-130, 440,
          "Figura 3. Imagen de papel convertida a escala de grises mediante OpenCV.")
finish()

# PÁGINA 9
y = new_page("7. Pruebas y comparación de predicciones", 9)
y = paragraph(
    "Se realizaron pruebas con diferentes áreas para comparar la salida del modelo Keras y la del "
    "modelo TensorFlow Lite. La diferencia absoluta permite observar qué tan cercanas son las dos "
    "inferencias.", 48, y, W-96)
data = [
    ["Área (cm²)", "Predicción Keras (g)", "Predicción TFLite (g)", "Diferencia (g)"],
    ["150", "1.207372", "1.207372", "0"],
    ["400", "3.205042", "3.205042", "0"],
    ["850", "6.800848", "6.800849", "0.0000004768"],
]
y = draw_table(data, 48, y-18, [85, 125, 135, 105])
y = paragraph(
    "En la prueba adicional con un área de 500 cm², el modelo Keras obtuvo 4.004110336 g y "
    "TensorFlow Lite obtuvo 4.004110336 g. La diferencia registrada fue de 0.0 g.", 48, y-25, W-96)
data2 = [
    ["Área (cm²)", "Keras (g)", "TFLite (g)", "Diferencia (g)"],
    ["500.0", "4.004110336303711", "4.004110336303711", "0.0"],
]
y = draw_table(data2, 48, y-15, [100, 145, 145, 100])
finish()

# PÁGINA 10
y = new_page("8. Tamaño de los modelos y resultado visual", 10)
y = paragraph(
    "La comparación del tamaño de los archivos permite observar el espacio que ocupa cada formato "
    "en disco. En esta prueba, el archivo convertido a TensorFlow Lite ocupa menos espacio que el "
    "modelo Keras original.", 48, y, W-96)
data = [
    ["Archivo", "Tamaño (bytes)", "Tamaño (KB)"],
    ["peso_papel.keras", "18,105", "17.68"],
    ["peso_papel.tflite", "1,124", "1.10"],
]
y = draw_table(data, 48, y-12, [190, 130, 130])
y = paragraph(
    "El archivo Keras registra 18,105 bytes, mientras que el archivo TensorFlow Lite registra "
    "1,124 bytes. Por tanto, el archivo TFLite generado presenta un tamaño considerablemente menor "
    "en esta comparación.", 48, y-22, W-96)
y = paragraph(
    "<b>Reducción del tamaño:</b> el modelo TensorFlow Lite ocupa 1,124 bytes "
    "frente a 18,105 bytes del modelo Keras. Esto representa una reducción aproximada "
    "del 93.79 %, facilitando su almacenamiento en dispositivos con recursos limitados.",
    48, y-12, W-96)
image_box("resultado.jpg", 70, y-18, W-140, 285,
          "Figura 4. Resultado visual de la estimación del peso del papel.")
finish()

# PÁGINA 11
y = new_page("9. Edge Computing, Fog Computing y TinyML", 11)
y = paragraph(
    "<b>Edge Computing.</b> Consiste en procesar los datos cerca del lugar donde se generan. "
    "En esta tarea, la inferencia se ejecuta localmente en la computadora, sin depender de un "
    "servicio remoto para obtener la predicción.", 48, y, W-96)
y = paragraph(
    "<b>Fog Computing.</b> Propone una capa intermedia para coordinar información de varios "
    "dispositivos antes de enviarla a la nube. En EcoSort AI se presenta como una posible ampliación, "
    "no como una infraestructura implementada en esta práctica.", 48, y-15, W-96)
y = paragraph(
    "<b>TinyML.</b> Busca ejecutar modelos de aprendizaje automático en dispositivos con recursos "
    "limitados. El modelo TensorFlow Lite es una base para explorar esa posibilidad, aunque esta "
    "práctica se ejecutó en una computadora y no en un microcontrolador.", 48, y-15, W-96)
finish()

# PÁGINA 12
y = new_page("10. Conclusiones, trabajo futuro y evidencias", 12)
conclusions = [
    "Se integró OpenCV para el procesamiento de la imagen del papel.",
    "Se convirtió el modelo Keras de la Tarea 1 a TensorFlow Lite.",
    "Las pruebas registraron predicciones iguales o con diferencias muy pequeñas.",
    "El archivo TensorFlow Lite generado ocupa menos espacio que el modelo Keras.",
    "Se guardaron resultados de inferencia, tamaños e imágenes procesadas.",
    "La ejecución local representa una aplicación de Edge Computing.",
]
for item in conclusions:
    y = bullet(item, 55, y-2, W-110)

y = paragraph("<b>Trabajo futuro</b>", 48, y-10, W-96)
y = paragraph(
    "Como ampliaciones se puede evaluar el despliegue del modelo en un dispositivo embebido "
    "compatible con TinyML y diseñar una capa Fog para reunir resultados de varios equipos. "
    "También se pueden ampliar las pruebas con más imágenes y distintos valores de área.", 48, y-5, W-96)

y = paragraph("<b>Evidencias y archivos del proyecto</b>", 48, y-12, W-96)
files = [
    "Tarea03/tarea03.py: programa principal de procesamiento e inferencia.",
    "Tarea03/modelo/peso_papel.tflite: modelo convertido.",
    "Tarea03/imagenes/papel.jpg: imagen de entrada.",
    "Tarea03/resultados/arquitectura.png: diagrama del sistema.",
    "Tarea03/resultados/papel_redimensionado.jpg: imagen redimensionada.",
    "Tarea03/resultados/papel_gris.jpg: imagen en escala de grises.",
    "Tarea03/resultados/resultado_peso.jpg: resultado visual.",
    "Tarea03/resultados/comparacion_tres_areas.csv: pruebas con tres áreas.",
    "Tarea03/resultados/comparacion_inferencia.csv: comparación de inferencia.",
    "Tarea03/resultados/tamanos_modelos.csv: tamaños de los modelos.",
    "Evidencias/Tarea03: carpeta de evidencias de ejecución.",
]
for item in files:
    y = bullet(item, 55, y-2, W-110)

finish()
c.save()

print("INFORME GENERADO CORRECTAMENTE")
print("Archivo:", OUT)
print("Páginas: 13")
print("Tamaño:", OUT.stat().st_size, "bytes")
print("Imágenes:")
for name in ["arquitectura.png", "papel_redimensionado.jpg", "papel_gris.jpg", "resultado.jpg"]:
    print(" -", name, "OK" if (RES/name).exists() else "FALTA")
