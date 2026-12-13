from pathlib import Path
import csv
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION

ROOT = Path(__file__).resolve().parent
RESULT = ROOT / "resultados"
DOC = ROOT / "Informe_Tarea03_EcoSort_AI.docx"

doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.7)
sec.bottom_margin = Inches(0.7)
sec.left_margin = Inches(0.8)
sec.right_margin = Inches(0.8)

styles = doc.styles
styles["Normal"].font.name = "Arial"
styles["Normal"].font.size = Pt(10)

def paragraph(text):
    doc.add_paragraph(text)

def add_image(filename, caption, width=5.8):
    path = RESULT / filename
    if path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(path), width=Inches(width))
        c = doc.add_paragraph(caption)
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER

def add_csv_table(filename, title):
    path = RESULT / filename
    if not path.exists():
        return
    doc.add_heading(title, level=2)
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        return
    table = doc.add_table(rows=1, cols=len(rows[0]))
    table.style = "Table Grid"
    for i, value in enumerate(rows[0]):
        table.rows[0].cells[i].text = value
    for row in rows[1:]:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value

# Portada
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("SENATI\n")
r.bold = True
r.font.size = Pt(20)
r = p.add_run("TAREA 3: INTEGRACIÓN DE OPENCV Y TENSORFLOW LITE\n")
r.bold = True
r.font.size = Pt(16)
p.add_run("\nProyecto: EcoSort AI\n")
p.add_run("Clasificación inteligente de residuos y estimación del peso del papel\n")
p.add_run("\nPrograma: Ingeniería de Software con Inteligencia Artificial\n")
p.add_run("Semestre: V\n")
p.add_run("Curso: Taller de Desarrollo de Aplicaciones con Machine Learning\n")
p.add_run("\nEstudiante: __________________________________\n")
p.add_run("Fecha: 13 de diciembre de 2026")

doc.add_page_break()

doc.add_heading("1. Introducción", level=1)
paragraph(
    "En esta tarea se integran herramientas de visión por computadora y aprendizaje "
    "automático en el proyecto EcoSort AI. Se utiliza OpenCV para procesar una imagen "
    "de papel y TensorFlow Lite para ejecutar localmente un modelo que estima su peso "
    "a partir de un área ingresada por el usuario."
)

doc.add_heading("2. Objetivos", level=1)
paragraph("Objetivo general: integrar OpenCV y TensorFlow Lite al flujo de estimación del peso del papel.")
for item in [
    "Leer y procesar una imagen mediante OpenCV.",
    "Redimensionar la imagen y convertirla a escala de grises.",
    "Convertir el modelo Keras de la Tarea 1 al formato TensorFlow Lite.",
    "Comparar las predicciones de Keras y TensorFlow Lite.",
    "Registrar los resultados y comparar el tamaño de ambos modelos."
]:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("3. Herramientas utilizadas", level=1)
for item in [
    "Python: lenguaje utilizado para desarrollar el programa.",
    "OpenCV: lectura, redimensionamiento y conversión de imágenes a escala de grises.",
    "TensorFlow y Keras: carga del modelo entrenado en la Tarea 1.",
    "TensorFlow Lite: conversión y ejecución del modelo ligero.",
    "NumPy: preparación de los datos de entrada.",
    "Pandas: generación de archivos CSV con los resultados."
]:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("4. Desarrollo de la solución", level=1)
paragraph(
    "El programa tarea03.py recibe el área del papel en centímetros cuadrados y la ruta "
    "de una imagen. OpenCV abre la imagen, la redimensiona a 640 × 480 píxeles y genera "
    "una versión en escala de grises. Después, el programa carga el modelo peso_papel.keras "
    "de la Tarea 1, lo convierte a TensorFlow Lite y ejecuta la inferencia con ambos modelos."
)
paragraph(
    "Finalmente, compara las predicciones, calcula la diferencia absoluta y guarda "
    "las imágenes procesadas y los resultados en archivos CSV dentro de la carpeta resultados."
)

doc.add_heading("5. Arquitectura del sistema", level=1)
add_image("arquitectura.png", "Figura 1. Diagrama de arquitectura del sistema EcoSort AI.")
paragraph(
    "El flujo inicia con el ingreso del área y la imagen. OpenCV procesa la imagen; "
    "Keras y TensorFlow Lite realizan la estimación; finalmente, se comparan los resultados "
    "y se guardan los archivos generados."
)

doc.add_heading("6. Pruebas y resultados", level=1)
paragraph(
    "Se realizaron pruebas con tres áreas diferentes. Los resultados registrados en "
    "comparacion_tres_areas.csv permiten observar la diferencia entre las predicciones "
    "del modelo Keras y TensorFlow Lite."
)
add_csv_table("comparacion_tres_areas.csv", "Tabla 1. Comparación de predicciones para tres áreas.")
add_csv_table("comparacion_inferencia.csv", "Tabla 2. Comparación de inferencia con un área de prueba.")
add_csv_table("tamanos_modelos.csv", "Tabla 3. Tamaño de los modelos.")

paragraph(
    "En la prueba con un área de 500 cm², ambos modelos produjeron una estimación de "
    "aproximadamente 4.0041 g y una diferencia registrada de 0.0 g. En las tres áreas "
    "de prueba, las diferencias registradas fueron nulas o muy pequeñas."
)
paragraph(
    "El archivo de tamaños registra 18,105 bytes para el modelo Keras y 1,124 bytes "
    "para el modelo TensorFlow Lite. Esto evidencia que la versión TensorFlow Lite ocupa "
    "menos espacio en disco en esta implementación."
)

doc.add_heading("7. Evidencias del procesamiento de imágenes", level=1)
add_image("papel_redimensionado.jpg", "Figura 2. Imagen redimensionada mediante OpenCV.")
add_image("papel_gris.jpg", "Figura 3. Imagen convertida a escala de grises.")
add_image("resultado_peso.jpg", "Figura 4. Imagen con el área y el peso estimado.")

doc.add_heading("8. Edge Computing, Fog Computing y TinyML", level=1)
doc.add_heading("8.1 Edge Computing", level=2)
paragraph(
    "Edge Computing consiste en procesar información cerca del lugar donde se genera. "
    "En este proyecto, la inferencia se ejecuta localmente en la computadora, sin depender "
    "de un servidor remoto para realizar la predicción."
)
doc.add_heading("8.2 Fog Computing", level=2)
paragraph(
    "Fog Computing propone una capa intermedia entre los dispositivos y la nube para "
    "coordinar o almacenar información de distintos equipos. En esta versión del proyecto "
    "se presenta como una posible ampliación; no se ha implementado una infraestructura Fog."
)
doc.add_heading("8.3 TinyML", level=2)
paragraph(
    "TinyML busca ejecutar modelos de aprendizaje automático en dispositivos con recursos "
    "limitados. TensorFlow Lite permite disponer de un modelo más ligero. En esta tarea se "
    "prueba en una computadora; su despliegue en un microcontrolador o dispositivo embebido "
    "queda como trabajo futuro."
)

doc.add_heading("9. Conclusiones", level=1)
for item in [
    "Se integró OpenCV para el procesamiento de imágenes del papel.",
    "Se convirtió el modelo Keras a TensorFlow Lite y se realizaron inferencias con ambos formatos.",
    "Las pruebas mostraron predicciones equivalentes o con diferencias muy pequeñas.",
    "El modelo TensorFlow Lite generado ocupa menos espacio que el modelo Keras original.",
    "El procesamiento local demuestra una aplicación de Edge Computing. La implementación en dispositivos TinyML y una arquitectura Fog quedan como posibles ampliaciones."
]:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("10. Archivos generados", level=1)
paragraph(
    "El desarrollo utiliza Tarea03/tarea03.py y genera los archivos de resultados en "
    "Tarea03/resultados: arquitectura.png, comparacion_inferencia.csv, "
    "comparacion_tres_areas.csv, tamanos_modelos.csv, papel_redimensionado.jpg, "
    "papel_gris.jpg y resultado_peso.jpg. El modelo convertido se almacena en "
    "Tarea03/modelo/peso_papel.tflite."
)

doc.add_heading("11. Referencia de ejecución", level=1)
p = doc.add_paragraph()
run = p.add_run(
    "python .\\Tarea03\\tarea03.py --area 500 --imagen .\\Tarea03\\imagenes\\papel.jpg"
)
run.font.name = "Consolas"
run.font.size = Pt(9)

doc.save(DOC)
print("INFORME CREADO:", DOC)
print("TAMAÑO:", DOC.stat().st_size, "bytes")
