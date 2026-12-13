PROYECTO ECOSORT AI - SENATI
TAREA 4 - HT-04: VISION ARTIFICIAL E IA EN DISPOSITIVOS DE BAJO CONSUMO

ESTUDIANTE: Maite Alina Oliveira Chujandama
CARRERA: Ingenieria de Software con IA
SEMESTRE: V

1. REQUISITOS
- Python y entorno virtual activado.
- TensorFlow.
- TensorFlow Lite.
- OpenCV.
- NumPy.

2. ARCHIVOS PRINCIPALES
- tarea03.py: programa de procesamiento e inferencia.
- modelo/peso_papel.keras: modelo original Keras.
- modelo/peso_papel.tflite: modelo convertido a TensorFlow Lite.
- imagenes/papel.jpg: fotografia original.
- imagenes/papel_redimensionado.jpg: imagen de 640 x 480.
- imagenes/papel_gris.jpg: imagen en escala de grises.
- imagenes/resultado.jpg: resultado con prediccion.
- resultados/comparacion_tres_areas.csv: comparacion de tres areas.
- resultados/tamanos_modelos.csv: tamanos de los modelos.

3. EJECUCION
Desde la carpeta principal EcoSort_AI:

python .\Tarea03\tarea03.py --area 500 --imagen .\Tarea03\imagenes\papel.jpg

El area se ingresa manualmente en cm2. OpenCV procesa la fotografia, pero no detecta automaticamente el area del papel.

4. VALIDACION
El programa acepta areas entre 100 y 1000 cm2.
Pruebas realizadas:
- 50 cm2: rechazado correctamente.
- 1200 cm2: rechazado correctamente.
- 500 cm2: procesado correctamente.

5. COMPARACION DE MODELOS
Se compararon las predicciones Keras y TensorFlow Lite para:
- 200 cm2.
- 500 cm2.
- 900 cm2.

Tamanos registrados:
- Keras: 18,105 bytes.
- TensorFlow Lite: 1,124 bytes.
- Reduccion aproximada: 93.79 %.

6. CONSIDERACIONES
La estimacion del peso es experimental y utiliza el modelo de regresion entrenado previamente. No reemplaza una medicion con balanza.
La ejecucion se realizo localmente en una computadora. No se realizo despliegue fisico en Arduino ni Raspberry Pi.
La comparacion de estos dispositivos se documenta como propuesta de implementacion futura.

7. EJECUCION DE PRUEBAS INVALIDAS
python .\Tarea03\tarea03.py --area 50 --imagen .\Tarea03\imagenes\papel.jpg
python .\Tarea03\tarea03.py --area 1200 --imagen .\Tarea03\imagenes\papel.jpg

Ambas entradas deben mostrar un mensaje de error indicando el rango permitido.

PROYECTO ACADEMICO - SENATI
