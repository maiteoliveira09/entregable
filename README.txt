╔══════════════════════════════════════════════════════════════╗
║                         ECOSORT AI                           ║
║       SISTEMA INTELIGENTE DE CLASIFICACIÓN Y ANÁLISIS         ║
║                       DE RESIDUOS                            ║
╚══════════════════════════════════════════════════════════════╝

INFORMACIÓN DEL PROYECTO
Institución     : SENATI
Carrera         : Ingeniería de Software con Inteligencia Artificial
Semestre        : V
Proyecto        : EcoSort AI
Código          : PIAD-528
Fecha           : Diciembre de 2026

1. PRESENTACIÓN
EcoSort AI es un proyecto académico que integra inteligencia
artificial, aprendizaje automático y procesamiento digital de
imágenes para estimar el peso del papel y clasificar residuos
reciclables.

El proyecto comprende cuatro tareas de desarrollo que aplican
diferentes herramientas y tecnologías.

2. ORGANIZACIÓN DEL PROYECTO

EcoSort_AI/
├── Tarea01/
│   ├── tarea01.py
│   ├── tarea01.ipynb
│   ├── datos/
│   ├── modelo/
│   └── resultados CSV
├── Tarea02/
│   ├── app.py
│   ├── entrenar_modelo.py
│   ├── exportacion.ipynb
│   ├── dataset/
│   ├── modelo/
│   └── resultados/
├── Tarea03/
│   ├── tarea03.py
│   ├── modelo/
│   └── resultados/
├── Tarea04/
│   ├── tarea04.py
│   ├── README.txt
│   ├── imagenes/
│   ├── resultados/
│   ├── peso_papel.keras
│   └── peso_papel.tflite
├── Evidencias/
├── requirements.txt
├── README.txt
├── INFORME_EcoSort.md
└── Informe_EcoSort.pdf

3. DESARROLLO DE LAS TAREAS

TAREA 01 - REGRESIÓN DEL PESO DEL PAPEL
Objetivo:
Desarrollar un modelo de regresión para estimar el peso del
papel a partir de su área.

Actividades:
- Generación y preparación de datos.
- Entrenamiento del modelo.
- Evaluación de métricas.
- Predicciones y generación de resultados.

Archivos principales:
Tarea01/tarea01.py
Tarea01/tarea01.ipynb
Tarea01/modelo/peso_papel.keras

Ejecución:
python .\Tarea01\tarea01.py

Nota:
Los datos de entrenamiento son simulados.

TAREA 02 - CLASIFICACIÓN DE RESIDUOS
Objetivo:
Clasificar imágenes en tres categorías: papel, plástico y cartón.

Actividades:
- Organización del conjunto de imágenes.
- Preparación de datos de entrenamiento y prueba.
- Entrenamiento con TensorFlow y Keras.
- Evaluación del clasificador.
- Desarrollo de una aplicación web con Flask.
- Pruebas de clasificación y confianza.

Modelo utilizado por la aplicación:
Tarea02/modelo/clasificador_residuos.keras

Ejecución:
python .\Tarea02\app.py

Acceso local:
http://127.0.0.1:5000

Entrenamiento:
python .\Tarea02\entrenar_modelo.py

TAREA 03 - PROCESAMIENTO CON OPENCV Y TENSORFLOW LITE
Objetivo:
Procesar una imagen y comparar la inferencia de los modelos
Keras y TensorFlow Lite.

Actividades:
- Lectura y procesamiento de imágenes con OpenCV.
- Redimensionamiento y conversión a escala de grises.
- Carga del modelo de regresión.
- Conversión a TensorFlow Lite.
- Comparación de resultados y tamaños.

Ejecución de ejemplo:
python .\Tarea03\tarea03.py --area 250 --imagen .\Tarea03\imagenes\papel.jpg

Limitación:
El área se ingresa manualmente. OpenCV procesa la fotografía,
pero no detecta automáticamente el área del papel.

TAREA 04 - INTEGRACIÓN DE IA Y TINYML
Objetivo:
Integrar OpenCV y TensorFlow Lite para procesar una fotografía
de papel y estimar su peso mediante un modelo de regresión.

Actividades:
- Lectura y validación de la fotografía.
- Redimensionamiento a 640 x 480.
- Conversión a escala de grises.
- Conversión del modelo Keras a TensorFlow Lite.
- Comparación de inferencias.
- Registro de resultados y evidencias.

Archivos principales:
Tarea04/tarea04.py
Tarea04/peso_papel.keras
Tarea04/peso_papel.tflite
Tarea04/resultados/comparacion_modelos.csv
Tarea04/resultados/resultado_estimacion.txt

Ejecución:
python .\Tarea04\tarea04.py

Resultados registrados:
- Área de 200 cm2: 1.6069 g.
- Área de 500 cm2: 4.0041 g.
- Área de 900 cm2: 7.2004 g.
- Modelo Keras: 18,105 bytes.
- Modelo TensorFlow Lite: 1,124 bytes.
- Reducción aproximada: 93.79 %.

Conceptos:
TinyML: modelos de aprendizaje automático para dispositivos
con recursos limitados.
Edge Computing: procesamiento cerca de la fuente de datos.
Fog Computing: capa intermedia de procesamiento y coordinación.

Limitaciones:
- El área se ingresa manualmente.
- Los datos de entrenamiento son simulados.
- No se realizó implementación física en Arduino ni Raspberry Pi.
- La comparación de hardware es conceptual.

4. TECNOLOGÍAS UTILIZADAS

Lenguaje:
Python.

Inteligencia artificial:
TensorFlow, Keras, Scikit-learn y TensorFlow Lite.

Procesamiento:
OpenCV, NumPy, Pandas y Matplotlib.

Aplicación web:
Flask, HTML, CSS y JavaScript.

Entorno:
Visual Studio Code, Windows PowerShell y Jupyter Notebook.

5. INSTALACIÓN

Desde la carpeta raíz:

Crear entorno:
py -m venv .venv

Activar:
.\.venv\Scripts\Activate.ps1

Instalar dependencias:
python -m pip install -r requirements.txt

6. DOCUMENTACIÓN Y EVIDENCIAS

Los scripts, modelos y resultados se encuentran organizados
en las carpetas Tarea01, Tarea02, Tarea03 y Tarea04.

Las evidencias disponibles se encuentran en:
Evidencias/

El informe técnico integrado se encuentra en:
Informe_EcoSort.pdf

El informe contiene las cuatro tareas y tiene 35 páginas
según la última verificación realizada.

7. CONSIDERACIONES DEL PROYECTO

- La Tarea 01 utiliza datos simulados.
- La Tarea 02 clasifica papel, plástico y cartón.
- La aplicación Flask carga el modelo
  Tarea02/modelo/clasificador_residuos.keras.
- La exportación TensorFlow.js es un flujo independiente.
- Las tareas 03 y 04 requieren ingresar manualmente el área.
- OpenCV procesa imágenes, pero no realiza medición automática
  del área del papel.
- La implementación física en microcontroladores no se realizó.

8. RESULTADO FINAL

EcoSort AI integra cuatro actividades:

01. REGRESIÓN:
    Estimación del peso del papel.

02. CLASIFICACIÓN:
    Identificación de papel, plástico y cartón.

03. PROCESAMIENTO DE IMÁGENES:
    OpenCV y comparación de inferencia Keras/TFLite.

04. INTEGRACIÓN DE IA:
    TensorFlow Lite, TinyML, Edge Computing y Fog Computing.

El proyecto reúne código fuente, modelos, resultados,
evidencias y documentación técnica para su revisión académica.

                 ECOSORT AI - SENATI 2026
             INGENIERÍA DE SOFTWARE CON IA