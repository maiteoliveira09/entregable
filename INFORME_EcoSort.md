# INFORME TÉCNICO – EcoSort AI

## I. INFORMACIÓN GENERAL

- Apellidos y nombres: Maite Alina Oliveira Chujandama
- Carrera y semestre: Ingeniería de Software con Inteligencia Artificial / V
- Módulo y proyecto: PIAD-528 / EcoSort AI
- Fecha de elaboración: 13/12/2026

## II. DESARROLLO DEL PROYECTO

### TAREA 01 – HT-01 Y HT-02: PREPARACIÓN DE DATOS Y REGRESIÓN

**Planteamiento y objetivo**

Desarrollar un modelo de regresión capaz de estimar el peso de una pieza de papel a partir de su área, considerando un gramaje de referencia y datos de entrenamiento simulados.

**Planificación y recursos**

Se utilizaron Python, NumPy, Pandas, Matplotlib y TensorFlow/Keras, además de un conjunto de datos generado para fines académicos.

**Operaciones y ejecución**

Se generaron 40 registros reproducibles mediante una relación base entre el área y el peso:

Peso estimado = Área × 0,008

Se realizó la revisión de los datos, la división del conjunto en entrenamiento y prueba mediante una proporción de 80/20 y el entrenamiento de una red neuronal Sequential con una capa de normalización Rescaling y una capa Dense de salida.

**Resultados y evidencias**

Como evidencias de esta etapa se consideran el notebook, los gráficos, las predicciones y los registros de entrenamiento disponibles.

La evaluación del modelo se documenta mediante los resultados y las evidencias de ejecución disponibles. No se incorporan valores numéricos de métricas que no hayan sido verificados.

**Verificación y conclusiones**

El modelo permite demostrar el uso de regresión para estimar el peso a partir del área. Debido a que los datos son simulados, sus resultados tienen carácter académico y no representan un sistema de pesaje certificado.

### TAREA 02 – HT-03: CLASIFICACIÓN WEB DE RESIDUOS

**Planteamiento y objetivo**

Desarrollar una aplicación web que clasifique fotografías de residuos en tres categorías: papel, plástico y cartón, mostrando la clase predicha y el nivel de confianza.

**Planificación y recursos**

Se utilizaron Python, TensorFlow, Flask, navegador web, imágenes de las tres categorías y un modelo de clasificación de imágenes.

**Operaciones y ejecución**

Se organizó el conjunto de imágenes en las categorías correspondientes, con 15 imágenes de entrenamiento y 5 de prueba por clase. Se trabajó con el modelo de clasificación y su integración en la aplicación web.

También se realizó la exportación del modelo de imágenes a TensorFlow.js. Esta exportación es diferente de la conversión del modelo de regresión de peso a formato HDF5 (.h5), solicitada como parte de la actividad.

**Resultados y evidencias**

La evaluación registrada del modelo de clasificación obtuvo los siguientes resultados:

- Imágenes de prueba: 15.
- Predicciones correctas: 13.
- Predicciones incorrectas: 2.
- Exactitud registrada: aproximadamente 86,67 %.

La aplicación web también fue ejecutada y se comprobó la carga del modelo de Teachable Machine. En una prueba individual registrada se obtuvo la categoría cartón con una confianza de 99,33 %.

Como evidencias se consideran las capturas de la aplicación web, las pruebas de clasificación y los archivos de evaluación.

**Verificación y conclusiones**

La aplicación permite realizar una clasificación visual de residuos mediante una interfaz web. Los resultados muestran que el sistema funciona, aunque existen errores de clasificación que pueden reducirse mediante una mayor cantidad y variedad de imágenes de entrenamiento.

### TAREA 04 – HT-04: VISIÓN ARTIFICIAL E INFERENCIA LOCAL

**Planteamiento y objetivo**

Integrar OpenCV y TensorFlow Lite para procesar una fotografía de papel y estimar su peso utilizando el área ingresada manualmente por el usuario.

**Planificación y recursos**

Se utilizaron Python, OpenCV, NumPy, TensorFlow, TensorFlow Lite, una fotografía de papel y el modelo de regresión desarrollado en la Tarea 01.

**Operaciones y ejecución**

El programa `Tarea04/tarea04.py` realiza las siguientes operaciones:

1. Lee la fotografía de papel y comprueba que pueda abrirse correctamente.
2. Guarda una copia de la imagen original.
3. Redimensiona la fotografía a 640 × 480 píxeles.
4. Convierte la imagen a escala de grises.
5. Carga el modelo original `peso_papel.keras`.
6. Convierte el modelo a TensorFlow Lite utilizando la optimización DEFAULT.
7. Asigna los tensores y ejecuta la inferencia mediante el intérprete TensorFlow Lite.
8. Compara las predicciones de Keras y TensorFlow Lite para tres áreas.
9. Solicita al usuario el área del papel y valida que se encuentre entre 100 y 1000 cm².
10. Escribe la estimación del peso sobre la imagen procesada y guarda los resultados.

El área se introduce manualmente. OpenCV procesa la fotografía, pero no detecta automáticamente las dimensiones ni el área del papel.

**Resultados y evidencias**

Se comprobaron los siguientes tamaños de modelos:

| Modelo | Tamaño |
|---|---:|
| Keras | 18 105 bytes |
| TensorFlow Lite | 1 124 bytes |

La reducción aproximada del tamaño del archivo fue del 93,79 %.

Comparación de predicciones:

| Área | Predicción Keras | Predicción TFLite | Diferencia |
|---:|---:|---:|---:|
| 200 cm² | 1,6069 g | 1,6069 g | 0 g |
| 500 cm² | 4,0041 g | 4,0041 g | 0 g |
| 900 cm² | 7,2004 g | 7,2004 g | 0,000000477 g |

Para el área de 500 cm², el programa registró una estimación de 4,0041 g.

Los resultados se encuentran registrados en `Tarea04/resultados/comparacion_modelos.csv` y `Tarea04/resultados/resultado_estimacion.txt`.

**Arquitectura del sistema**

El funcionamiento propuesto comprende cuatro etapas:

1. Entrada: fotografía del papel y área ingresada manualmente.
2. Procesamiento local: lectura, redimensionamiento y conversión a escala de grises mediante OpenCV.
3. Inferencia: ejecución del modelo TensorFlow Lite.
4. Resultado: estimación del peso y generación de una imagen con el valor obtenido.

**TinyML, Edge Computing y Fog Computing**

TinyML permite ejecutar modelos de aprendizaje automático en dispositivos con recursos limitados. La conversión a TensorFlow Lite facilita el uso de modelos más ligeros en entornos de inferencia local.

Edge Computing consiste en procesar los datos cerca de donde se generan, evitando depender continuamente de servidores remotos. En este proyecto, el procesamiento y la inferencia se realizan localmente en una computadora.

Fog Computing incorpora una capa intermedia de procesamiento entre los dispositivos y la nube. Esta arquitectura puede coordinar diferentes dispositivos y procesar información dentro de una red local.

**Comparación de hardware**

Arduino Nano 33 BLE Sense es una plataforma basada en microcontrolador que integra sensores y conectividad Bluetooth Low Energy. Puede utilizarse para proyectos TinyML que requieran modelos pequeños y un consumo energético reducido.

Raspberry Pi es una computadora de placa única que permite ejecutar Linux, conectar cámaras y procesar imágenes con mayores recursos de memoria y procesamiento.

Arduino resulta apropiado para inferencias compactas de bajo consumo, mientras que Raspberry Pi ofrece mayor flexibilidad para aplicaciones de visión artificial y procesamiento local.

La implementación física en estas plataformas no se realizó. Su comparación corresponde a una propuesta de despliegue futuro.

**Verificación y conclusiones**

Se comprobó la ejecución del procesamiento de imágenes y la conversión del modelo a TensorFlow Lite. Las predicciones de ambos formatos presentaron diferencias prácticamente nulas para las tres áreas evaluadas.

La validación del programa establece un rango permitido de 100 a 1000 cm². La estimación es experimental y depende del modelo de regresión entrenado con datos simulados; por ello, no reemplaza una medición real mediante balanza.

## III. CONCLUSIONES GENERALES

El desarrollo de EcoSort AI permitió integrar diferentes herramientas de inteligencia artificial y programación para trabajar con datos, clasificación de imágenes y procesamiento local.

La primera tarea permitió desarrollar un modelo de regresión para estimar el peso a partir del área. La segunda incorporó un clasificador de residuos en una aplicación web, con las categorías papel, plástico y cartón. La cuarta tarea integró OpenCV y TensorFlow Lite para procesar imágenes y ejecutar inferencias localmente.

La conversión del modelo Keras a TensorFlow Lite permitió reducir aproximadamente un 93,79 % el tamaño del archivo, manteniendo predicciones prácticamente iguales en las tres áreas comparadas.

El proyecto demuestra la aplicación académica de herramientas de inteligencia artificial. Sin embargo, las estimaciones dependen de datos simulados y no constituyen mediciones certificadas. También queda como trabajo futuro implementar el sistema en un dispositivo físico de bajo consumo.

## IV. FUENTES Y APOYO

- Documentación oficial de Python.
- Documentación oficial de OpenCV.
- Documentación oficial de TensorFlow y TensorFlow Lite.
- Documentación de TensorFlow.js.
- Datos de regresión generados mediante simulación para fines académicos.
- Fotografías utilizadas durante las pruebas del proyecto.
- Herramientas de inteligencia artificial utilizadas como apoyo para la consulta técnica, revisión de código y organización de la documentación.
