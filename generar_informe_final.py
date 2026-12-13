from pathlib import Path
from datetime import datetime
import os, csv, re, textwrap

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image as PDFImage, KeepTogether
)
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "INFORME_FINAL"
OUT.mkdir(exist_ok=True)
DOCX = OUT / "INFORME_TECNICO_ECOSORT_AI.docx"
PDF = OUT / "INFORME_TECNICO_ECOSORT_AI.pdf"

VERDE = "286447"
VERDE_CLARO = "E2EEE4"
GRIS = "F2F5F3"

def files_in(folder):
    p = BASE / folder
    if not p.exists():
        return []
    return [x for x in p.rglob("*") if x.is_file()
            and not any(z in x.parts for z in [".venv", "__pycache__"])]

def find_files(folder, suffixes):
    return [x for x in files_in(folder) if x.suffix.lower() in suffixes]

def read_text(path):
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""

def add_shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)

def set_cell_text(cell, text, bold=False, color="24352B", size=9):
    cell.text = str(text)
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = bold
            r.font.name = "Aptos"
            r.font.size = Pt(size)
            r.font.color.rgb = RGBColor.from_string(color)

def doc_heading(doc, text, level=1):
    p = doc.add_heading(text, level)
    for r in p.runs:
        r.font.color.rgb = RGBColor.from_string(VERDE)
        r.font.name = "Aptos Display"
    return p

def doc_para(doc, text, bold_start=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(6)
    if bold_start and text.startswith(bold_start):
        r = p.add_run(bold_start)
        r.bold = True
        p.add_run(text[len(bold_start):])
    else:
        p.add_run(text)
    return p

def doc_table(doc, rows, widths=None):
    t = doc.add_table(rows=0, cols=len(rows[0]))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for ci, val in enumerate(row):
            set_cell_text(cells[ci], val, bold=(ri == 0),
                          color="FFFFFF" if ri == 0 else "24352B",
                          size=8)
            if ri == 0:
                add_shade(cells[ci], VERDE)
            elif ri % 2 == 0:
                add_shade(cells[ci], GRIS)
            cells[ci].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    doc.add_paragraph()
    return t

def add_doc_image(doc, path, caption):
    try:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(path), width=Inches(5.7))
        c = doc.add_paragraph(caption)
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in c.runs:
            r.italic = True
            r.font.size = Pt(8)
            r.font.color.rgb = RGBColor(100, 110, 100)
    except Exception:
        pass

# WORD
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(.7)
sec.bottom_margin = Inches(.7)
sec.left_margin = Inches(.8)
sec.right_margin = Inches(.8)

styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(10)
styles["Normal"].font.color.rgb = RGBColor(36, 53, 43)

# PORTADA ÚNICA
for _ in range(2):
    doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("SENATI")
r.bold = True
r.font.size = Pt(28)
r.font.color.rgb = RGBColor.from_string(VERDE)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("INFORME TÉCNICO FINAL")
r.bold = True
r.font.size = Pt(23)
r.font.color.rgb = RGBColor.from_string(VERDE)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("ECOSORT AI")
r.bold = True
r.font.size = Pt(31)
r.font.color.rgb = RGBColor.from_string("244A35")

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Clasificación inteligente de residuos y estimación del peso del papel")
r.italic = True
r.font.size = Pt(14)

for _ in range(2):
    doc.add_paragraph()

cover = [
    ["DATOS ACADÉMICOS", "INFORMACIÓN"],
    ["Estudiante", "Maite Alina Oliveira Chujandama"],
    ["Carrera", "Ingeniería de Software con Inteligencia Artificial"],
    ["Semestre", "V semestre"],
    ["Proyecto", "EcoSort AI"],
    ["Institución", "SENATI"],
    ["Fecha", "13 de diciembre de 2026"],
]
doc_table(doc, cover)
p = doc.add_paragraph("INFORME INTEGRADO: TAREAS 01, 02, 03 Y 04")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in p.runs:
    r.bold = True
    r.font.color.rgb = RGBColor.from_string(VERDE)
doc.add_page_break()

doc_heading(doc, "ÍNDICE GENERAL")
for x in [
    "1. Introducción", "2. Objetivos", "3. Herramientas y entorno",
    "4. Tarea 01 – Estimación del peso del papel mediante regresión",
    "5. Tarea 02 – Clasificación inteligente de residuos",
    "6. Tarea 03 – Procesamiento de imágenes y visión artificial",
    "7. Tarea 04 – Integración de IA, TensorFlow Lite y TinyML",
    "8. Resultados generales", "9. Conclusiones", "10. Recomendaciones",
    "11. Anexos y evidencias del proyecto"
]:
    doc.add_paragraph(x, style="List Bullet")
doc.add_page_break()

doc_heading(doc, "1. INTRODUCCIÓN")
doc_para(doc,
    "EcoSort AI es un proyecto académico orientado a aplicar técnicas de inteligencia "
    "artificial al reconocimiento y análisis de residuos sólidos. El desarrollo integra "
    "modelos de aprendizaje automático, procesamiento de imágenes y herramientas de "
    "desarrollo de software para estimar el peso del papel y clasificar residuos en "
    "categorías como papel, plástico y cartón.")
doc_para(doc,
    "El presente documento reúne en un único informe el desarrollo de las cuatro tareas "
    "del proyecto. Se describen los objetivos, procedimientos, herramientas, resultados "
    "y evidencias disponibles en la estructura del proyecto.")

doc_heading(doc, "2. OBJETIVOS")
doc_heading(doc, "2.1 Objetivo general", 2)
doc_para(doc, "Desarrollar una solución académica que integre inteligencia artificial y visión "
    "artificial para estimar el peso del papel y clasificar residuos, evaluando modelos "
    "y explorando su ejecución optimizada.")
doc_heading(doc, "2.2 Objetivos específicos", 2)
for x in [
    "Preparar datos y entrenar un modelo de regresión para estimar el peso del papel.",
    "Construir un clasificador de imágenes para papel, plástico y cartón.",
    "Aplicar procesamiento de imágenes mediante OpenCV.",
    "Convertir y ejecutar modelos con TensorFlow Lite.",
    "Comparar resultados y documentar las pruebas realizadas.",
    "Organizar evidencias técnicas del desarrollo."
]:
    doc.add_paragraph(x, style="List Bullet")

doc_heading(doc, "3. HERRAMIENTAS Y ENTORNO")
doc_table(doc, [
    ["Herramienta", "Uso en el proyecto"],
    ["Python", "Lenguaje principal para scripts y experimentos."],
    ["TensorFlow / Keras", "Construcción, entrenamiento y evaluación de modelos."],
    ["NumPy y pandas", "Procesamiento y organización de datos."],
    ["Matplotlib", "Generación de gráficos de resultados."],
    ["Scikit-learn", "Separación de datos y métricas de evaluación."],
    ["OpenCV", "Carga, redimensionamiento y conversión de imágenes."],
    ["TensorFlow Lite", "Conversión y ejecución optimizada de modelos."],
    ["Flask / JavaScript", "Interfaz web para probar la clasificación."],
    ["Visual Studio Code", "Edición y ejecución del proyecto."]
])

# TAREA 1
doc_heading(doc, "4. TAREA 01 – ESTIMACIÓN DEL PESO DEL PAPEL MEDIANTE REGRESIÓN")
doc_heading(doc, "4.1 Descripción", 2)
doc_para(doc,
    "En esta tarea se desarrolló un modelo de regresión para estimar el peso de una hoja "
    "de papel a partir de su área en centímetros cuadrados. Se utilizó un conjunto de "
    "40 observaciones simuladas, con áreas entre 100 y 1000 cm².")
doc_heading(doc, "4.2 Preparación y entrenamiento", 2)
doc_para(doc,
    "Los datos se organizaron en un archivo CSV y se dividieron en conjuntos de "
    "entrenamiento y prueba en proporción 80/20: 32 registros para entrenamiento y "
    "8 para evaluación. Se empleó una red neuronal secuencial con una capa de "
    "normalización y una neurona de salida.")
doc_para(doc,
    "La relación utilizada para generar los datos fue peso (g) = área (cm²) × 0.008 "
    "+ ruido aleatorio. El coeficiente representa una referencia aproximada de "
    "gramaje de 80 g/m².")
doc_heading(doc, "4.3 Configuración y evaluación", 2)
doc_table(doc, [
    ["Parámetro", "Configuración"],
    ["Registros", "40 observaciones"],
    ["División", "80 % entrenamiento / 20 % prueba"],
    ["Semilla", "42"],
    ["Optimizador", "Adam"],
    ["Tasa de aprendizaje", "0.01"],
    ["Función de pérdida", "Error cuadrático medio (MSE)"],
    ["Épocas", "1000"],
    ["Lote", "8"]
])
doc_table(doc, [
    ["Métrica", "Resultado registrado"],
    ["MSE", "0.00055745"],
    ["RMSE", "0.02361 g"],
    ["R²", "0.99982"]
])
doc_heading(doc, "4.4 Predicciones de ejemplo", 2)
doc_table(doc, [
    ["Área (cm²)", "Peso estimado (g)"],
    ["150", "1.2074"],
    ["400", "3.2050"],
    ["850", "6.8008"]
])
doc_para(doc,
    "El modelo entrenado se guardó en Tarea01/modelo/peso_papel.keras. También se "
    "generaron archivos de resultados y gráficos para comparar valores reales y "
    "predichos, así como la evolución de la pérdida durante el entrenamiento.")
doc_heading(doc, "4.5 Archivos de la tarea", 2)
for x in [
    "Tarea01/tarea01.py y Tarea01/tarea01.ipynb",
    "Tarea01/datos/peso_papel.csv",
    "Tarea01/modelo/peso_papel.keras",
    "Archivos CSV de métricas, pruebas y predicciones",
    "Gráficos de real frente a predicción y pérdida"
]:
    doc.add_paragraph(x, style="List Bullet")

# TAREA 2
doc_heading(doc, "5. TAREA 02 – CLASIFICACIÓN INTELIGENTE DE RESIDUOS")
doc_heading(doc, "5.1 Descripción", 2)
doc_para(doc,
    "La segunda tarea se enfocó en la clasificación de imágenes de residuos en tres "
    "categorías: papel, plástico y cartón. Se preparó un conjunto de imágenes separado "
    "en entrenamiento y prueba, y se entrenaron modelos de aprendizaje profundo.")
doc_heading(doc, "5.2 Conjunto de datos", 2)
doc_table(doc, [
    ["Categoría", "Entrenamiento", "Prueba", "Total"],
    ["Papel", "15", "5", "20"],
    ["Plástico", "15", "5", "20"],
    ["Cartón", "15", "5", "20"],
    ["Total", "45", "15", "60"]
])
doc_heading(doc, "5.3 Entrenamiento y evaluación", 2)
doc_para(doc,
    "El modelo principal de evaluación registró 13 aciertos de 15 imágenes de prueba, "
    "equivalentes a una exactitud de 86.67 %. En pruebas comparativas se registraron "
    "también resultados distintos entre versiones, por lo que las métricas deben "
    "interpretarse en relación con el modelo y conjunto evaluado.")
doc_table(doc, [
    ["Evaluación", "Aciertos", "Total", "Exactitud"],
    ["Modelo principal", "13", "15", "86.67 %"],
    ["Modelo web comparado", "8", "15", "53.33 %"],
    ["Modelo mejorado comparado", "12", "15", "80.00 %"]
])
doc_heading(doc, "5.4 Aplicación web", 2)
doc_para(doc,
    "Se integró una interfaz de clasificación que permite cargar una imagen y obtener "
    "una categoría estimada. La aplicación utiliza Flask y componentes JavaScript para "
    "la presentación del resultado. Se configuró un umbral de confianza del 70 % para "
    "distinguir predicciones aceptadas de resultados inciertos.")
doc_para(doc,
    "Durante una prueba individual se registró una predicción de cartón con 99.33 % "
    "de confianza. Este resultado corresponde a una prueba concreta y no representa "
    "por sí solo la exactitud global del clasificador.")
doc_heading(doc, "5.5 Archivos de la tarea", 2)
for x in [
    "Tarea02/entrenar_modelo.py",
    "Tarea02/app.py y archivos de la aplicación web",
    "Tarea02/modelo/clasificador_residuos.keras",
    "Tarea02/modelo/clases.json",
    "Resultados, matriz de confusión y registros de entrenamiento"
]:
    doc.add_paragraph(x, style="List Bullet")

# TAREA 3
doc_heading(doc, "6. TAREA 03 – PROCESAMIENTO DE IMÁGENES Y VISIÓN ARTIFICIAL")
doc_heading(doc, "6.1 Descripción", 2)
doc_para(doc,
    "Esta tarea aplica técnicas de visión artificial para preparar imágenes de papel "
    "como entrada de un flujo de análisis. OpenCV permite cargar la fotografía, "
    "redimensionarla y convertirla a escala de grises, facilitando su procesamiento.")
doc_heading(doc, "6.2 Procedimiento", 2)
for x in [
    "Cargar una fotografía de papel desde la carpeta de imágenes.",
    "Validar que el archivo pueda abrirse correctamente.",
    "Redimensionar la imagen para mantener un formato uniforme.",
    "Convertir la imagen a escala de grises.",
    "Guardar la imagen procesada y documentar la salida.",
    "Relacionar la imagen con el modelo de estimación de peso desarrollado."
]:
    doc.add_paragraph(x, style="List Number")
doc_para(doc,
    "El área de papel se ingresa manualmente como dato de entrada. No se afirma que "
    "OpenCV detecte automáticamente el área física de la hoja.")
doc_heading(doc, "6.3 Archivos y evidencias", 2)
for x in [
    "Tarea03/tarea03.py o notebook de ejecución",
    "Carpeta de imágenes originales y procesadas",
    "Resultados generados por el procesamiento",
    "Capturas de ejecución disponibles"
]:
    doc.add_paragraph(x, style="List Bullet")

# TAREA 4
doc_heading(doc, "7. TAREA 04 – INTEGRACIÓN DE IA, TENSORFLOW LITE Y TINYML")
doc_heading(doc, "7.1 Descripción", 2)
doc_para(doc,
    "La cuarta tarea integra el modelo de estimación de peso con herramientas de "
    "optimización e inferencia. Se utiliza TensorFlow Lite para obtener una versión "
    "más compacta del modelo y comparar sus resultados con el modelo Keras original.")
doc_heading(doc, "7.2 Procesamiento y conversión", 2)
doc_para(doc,
    "El programa valida la imagen, la redimensiona a 640 × 480 píxeles y genera una "
    "versión en escala de grises. Posteriormente carga el modelo Keras de estimación "
    "y realiza la conversión a TensorFlow Lite aplicando optimización DEFAULT.")
doc_para(doc,
    "La superficie se proporciona manualmente y se valida dentro del rango de "
    "100 a 1000 cm². El programa utiliza ese valor para calcular la estimación; "
    "no realiza una medición automática del área.")
doc_heading(doc, "7.3 Comparación Keras y TensorFlow Lite", 2)
doc_table(doc, [
    ["Área (cm²)", "Keras (g)", "TFLite (g)", "Diferencia"],
    ["200", "1.6069", "1.6069", "Coincidente en el resultado mostrado"],
    ["500", "4.0041", "4.0041", "Coincidente en el resultado mostrado"],
    ["900", "7.2004", "7.2004", "0.000000477 g"]
])
doc_heading(doc, "7.4 Tamaño de los modelos", 2)
doc_table(doc, [
    ["Modelo", "Tamaño"],
    ["Keras", "18,105 bytes"],
    ["TensorFlow Lite", "1,124 bytes"],
    ["Reducción registrada", "93.79 %"]
])
doc_para(doc,
    "La reducción del tamaño facilita el almacenamiento y puede favorecer la ejecución "
    "en dispositivos con recursos limitados. La equivalencia de las predicciones "
    "observadas demuestra que, en las pruebas registradas, ambos modelos produjeron "
    "resultados prácticamente iguales.")
doc_heading(doc, "7.5 TinyML, Edge AI y Fog Computing", 2)
doc_para(doc,
    "TinyML consiste en ejecutar modelos de aprendizaje automático en dispositivos "
    "con recursos limitados. Edge AI procesa los datos cerca de donde se generan, "
    "reduciendo la dependencia de servicios remotos. Fog Computing distribuye el "
    "procesamiento entre dispositivos locales y nodos intermedios.")
doc_table(doc, [
    ["Tecnología", "Descripción"],
    ["Edge AI", "Procesamiento cercano al sensor o dispositivo que captura los datos."],
    ["Fog Computing", "Procesamiento distribuido entre dispositivos y nodos intermedios."],
    ["TinyML", "Modelos compactos que pueden ejecutarse en microcontroladores."]
])
doc_para(doc,
    "Como propuesta de despliegue se consideran plataformas como Arduino Nano 33 BLE "
    "Sense y Raspberry Pi. La documentación de esta posibilidad no implica que se "
    "haya realizado una implementación física en dichos dispositivos.")
doc_heading(doc, "7.6 Archivos de la tarea", 2)
for x in [
    "Tarea04/tarea04.py",
    "Modelo peso_papel.keras y conversión peso_papel.tflite",
    "Resultados de comparación de inferencias",
    "Imagen procesada y archivo de estimación",
    "Documentación de arquitectura y propuesta TinyML"
]:
    doc.add_paragraph(x, style="List Bullet")

doc_heading(doc, "8. RESULTADOS GENERALES")
doc_para(doc,
    "El proyecto permitió desarrollar un flujo que abarca preparación de datos, "
    "entrenamiento de modelos, clasificación de imágenes, procesamiento mediante "
    "visión artificial y conversión de modelos para inferencia optimizada. Los "
    "resultados cuantitativos consignados corresponden a las pruebas registradas "
    "en los archivos y actividades del proyecto.")
doc_table(doc, [
    ["Componente", "Resultado destacado"],
    ["Regresión de peso", "R² = 0.99982; RMSE = 0.02361 g"],
    ["Clasificación", "13 de 15 imágenes correctas; 86.67 %"],
    ["Procesamiento", "Carga, redimensionamiento y escala de grises"],
    ["Conversión TFLite", "18,105 bytes a 1,124 bytes"],
    ["Optimización", "Reducción de tamaño de 93.79 %"]
])

doc_heading(doc, "9. CONCLUSIONES")
for x in [
    "Se desarrolló un modelo de regresión capaz de estimar el peso del papel a partir del área ingresada.",
    "Se implementó un clasificador de residuos con las categorías papel, plástico y cartón.",
    "La aplicación web permitió probar el clasificador mediante carga de imágenes.",
    "OpenCV facilitó el procesamiento inicial de las fotografías utilizadas en el proyecto.",
    "TensorFlow Lite permitió obtener un modelo considerablemente más pequeño y mantener resultados de inferencia prácticamente equivalentes en las pruebas registradas.",
    "El proyecto permitió relacionar conceptos de aprendizaje automático, visión artificial, desarrollo de software y computación en el borde."
]:
    doc.add_paragraph(x, style="List Number")

doc_heading(doc, "10. RECOMENDACIONES")
for x in [
    "Ampliar y diversificar el conjunto de imágenes para mejorar la capacidad de generalización.",
    "Evaluar el clasificador con fotografías tomadas en distintas condiciones de iluminación y fondo.",
    "Mantener separados los conjuntos de entrenamiento y prueba para evitar contaminación de datos.",
    "Registrar cada experimento indicando versión del modelo, datos y métricas.",
    "Realizar pruebas de rendimiento en el dispositivo objetivo antes de afirmar que existe despliegue TinyML.",
    "Conservar capturas originales de cada ejecución como evidencia verificable."
]:
    doc.add_paragraph(x, style="List Number")

# ANEXOS: incluir imágenes reales encontradas
doc_heading(doc, "11. ANEXOS Y EVIDENCIAS DEL PROYECTO")
doc_para(doc,
    "En esta sección se incorporan imágenes disponibles en las carpetas Tarea01, "
    "Tarea02, Tarea03, Tarea04 y Evidencias. Las imágenes se incluyen como material "
    "documental; su presencia no sustituye la validación de la ejecución original.")
images = []
for folder in ["Evidencias", "Tarea01", "Tarea02", "Tarea03", "Tarea04"]:
    for f in find_files(folder, {".png", ".jpg", ".jpeg", ".bmp"}):
        if f not in images:
            images.append(f)

if not images:
    doc_para(doc, "No se encontraron imágenes compatibles en las carpetas revisadas. "
        "Se debe agregar las capturas originales de ejecución para completar este anexo.")
else:
    for i, f in enumerate(images[:35], 1):
        doc_heading(doc, f"Evidencia {i}: {f.relative_to(BASE)}", 2)
        add_doc_image(doc, f, f"Archivo original: {f.relative_to(BASE)}")

# Inventario de archivos
doc_heading(doc, "ANEXO B. INVENTARIO DE ARCHIVOS")
inventory = []
for folder in ["Tarea01", "Tarea02", "Tarea03", "Tarea04", "Evidencias"]:
    for f in files_in(folder):
        inventory.append([str(f.relative_to(BASE)), f"{f.stat().st_size:,} bytes"])
if inventory:
    doc_table(doc, [["Archivo", "Tamaño"]] + inventory[:100])

# Encabezado y pie
for section in doc.sections:
    header = section.header.paragraphs[0]
    header.text = "SENATI  |  INFORME TÉCNICO FINAL  |  ECOSORT AI"
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in header.runs:
        r.font.size = Pt(8)
        r.font.color.rgb = RGBColor.from_string(VERDE)
    footer = section.footer.paragraphs[0]
    footer.text = "EcoSort AI – Ingeniería de Software con Inteligencia Artificial"
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in footer.runs:
        r.font.size = Pt(8)

doc.save(DOCX)

# PDF generado desde el mismo contenido, con portada y secciones.
# Se usa el Word como fuente de texto para mantener una sola versión del informe.
from docx import Document as ReadDoc
rd = ReadDoc(DOCX)
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleGreen", parent=styles["Title"], fontName="Helvetica-Bold",
                          fontSize=23, leading=29, textColor=colors.HexColor("#286447"),
                          alignment=TA_CENTER, spaceAfter=16))
styles.add(ParagraphStyle(name="HGreen", parent=styles["Heading1"], fontName="Helvetica-Bold",
                          fontSize=15, leading=19, textColor=colors.HexColor("#286447"),
                          spaceBefore=12, spaceAfter=8))
styles.add(ParagraphStyle(name="H2Green", parent=styles["Heading2"], fontName="Helvetica-Bold",
                          fontSize=11, leading=14, textColor=colors.HexColor("#286447"),
                          spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyJ", parent=styles["BodyText"], fontName="Helvetica",
                          fontSize=8.5, leading=12, alignment=TA_JUSTIFY, spaceAfter=5))
story = []
for para in rd.paragraphs:
    txt = para.text.strip()
    if not txt:
        story.append(Spacer(1, 4))
        continue
    safe = txt.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    if "Heading 1" in para.style.name:
        story.append(Paragraph(safe, styles["HGreen"]))
    elif "Heading 2" in para.style.name:
        story.append(Paragraph(safe, styles["H2Green"]))
    elif para.alignment == WD_ALIGN_PARAGRAPH.CENTER and len(txt) < 120:
        story.append(Paragraph(safe, styles["TitleGreen"]))
    elif para.style.name.startswith("List"):
        story.append(Paragraph("• " + safe, styles["BodyJ"]))
    else:
        story.append(Paragraph(safe, styles["BodyJ"]))

for table in rd.tables:
    data = []
    for row in table.rows:
        data.append([c.text.replace("\n", " ") for c in row.cells])
    if data:
        t = Table(data, repeatRows=1, hAlign="CENTER")
        t.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#286447")),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),
            ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
            ("FONTNAME", (0,1), (-1,-1), "Helvetica"),
            ("FONTSIZE", (0,0), (-1,-1), 7),
            ("GRID", (0,0), (-1,-1), .35, colors.HexColor("#B9C9BE")),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F2F5F3")]),
            ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
            ("LEFTPADDING", (0,0), (-1,-1), 5),
            ("RIGHTPADDING", (0,0), (-1,-1), 5),
            ("TOPPADDING", (0,0), (-1,-1), 4),
            ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ]))
        story.extend([Spacer(1,5), t, Spacer(1,8)])

for f in images[:35]:
    try:
        im = PDFImage(str(f), width=15*cm, height=9*cm, kind="proportional")
        story.extend([Spacer(1,5), Paragraph(str(f.relative_to(BASE)), styles["BodyJ"]), im])
    except Exception:
        pass

def footer(canvas, document):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#286447"))
    canvas.drawCentredString(A4[0]/2, 1.1*cm, f"EcoSort AI  |  Página {document.page}")
    canvas.restoreState()

pdf = SimpleDocTemplate(str(PDF), pagesize=A4, rightMargin=1.7*cm,
                        leftMargin=1.7*cm, topMargin=1.8*cm, bottomMargin=1.8*cm)
pdf.build(story, onFirstPage=footer, onLaterPages=footer)

print("\nINFORME GENERADO")
print("Word:", DOCX)
print("PDF :", PDF)
print("Imágenes incorporadas:", min(len(images), 35))
print("Archivos inventariados:", len(inventory))
print("Revisa el anexo de evidencias para confirmar que las capturas sean las correctas.")

