# INFORME TÉCNICO – EcoSort AI
## I. Información general
- Apellidos y nombres: [COMPLETAR]
- ID / bloque: [COMPLETAR]
- Instructor: [COMPLETAR]
- Centro de formación: [COMPLETAR]
- Carrera y semestre: Ingeniería de Software con Inteligencia Artificial / V
- Módulo y proyecto: PIAD-528 / EcoSort AI
- Fecha indicada en la separata: 06/12/2026

## II. Desarrollo

### Tarea 01 – HT-01 y HT-02: preparación de datos y regresión
**Planteamiento y objetivo.** Estimar el peso de piezas de papel de un mismo gramaje a partir del área en cm².
**Planificación y recursos.** Python, Google Colab o entorno local, NumPy, Pandas, Matplotlib, TensorFlow/Keras y datos simulados.
**Operaciones y ejecución.** Se generan 40 filas reproducibles con la relación base peso = área × 0,008 y ruido pequeño simulado. Se revisan faltantes, se divide 80/20 con semilla fija, se entrena Sequential con Rescaling y Dense(1), pérdida MSE.
**Resultados y evidencias.** Insertar capturas propias del notebook/script, gráficos, métricas MSE/RMSE/R² y tabla de tres predicciones generadas en `Tarea01/`.
**Verificación y conclusiones.** Interpretar las métricas obtenidas al ejecutar. El modelo es demostrativo y no es un sistema de pesaje certificado.

### Tarea 02 – HT-03: clasificación web de residuos
**Planteamiento y objetivo.** Clasificar imágenes en papel, plástico y cartón y mostrar clase y confianza.
**Planificación y recursos.** Fotografías reales propias, Python/TensorFlow, navegador y Flask. Reunir 15 imágenes de entrenamiento y 5 de prueba por clase.
**Operaciones y ejecución.** Documentar origen y distribución de imágenes, entrenamiento, exportación. La separata solicita además exportar el modelo de imágenes a TensorFlow.js y exportar el modelo de peso de Tarea 01 a HDF5 (.h5); son dos modelos diferentes.
**Resultados y evidencias.** Insertar evidencia real de entrenamiento, dos capturas de la web y tabla de 15 pruebas (clase esperada, predicción y confianza). Calcular aciertos/15 × 100 sin ocultar errores ni resultados inciertos.
**Verificación y conclusiones.** Informar precisión real, limitaciones del dataset y mejoras. No completar esta sección con resultados inventados.

### Tarea 03 – HT-04: visión artificial e inferencia local
**Planteamiento y objetivo.** Procesar una imagen de papel con OpenCV y estimar el peso usando el área ingresada manualmente y un modelo TFLite.
**Planificación y recursos.** Python, OpenCV, NumPy, TensorFlow, imagen propia y modelo de Tarea 01.
**Operaciones y ejecución.** Redimensionar, convertir a escala de grises, guardar ambas imágenes, convertir Keras a TFLite, asignar tensores e inferir. Integrar el área manual y escribir el peso estimado sobre la imagen. No afirmar detección automática del área.
**Resultados y evidencias.** Insertar tamaños de Keras/TFLite, tabla de tres áreas comparadas Keras/TFLite, imágenes procesadas y esquema cámara → procesamiento local → inferencia → resultado.
**Verificación y conclusiones.** Explicar TinyML, Edge Computing y Fog Computing. Arduino Nano 33 BLE Sense puede actuar como plataforma de sensores/inferencia TinyML; Raspberry Pi puede realizar procesamiento local de mayor capacidad. Si no hay hardware, describir despliegue propuesto, no ejecutado.

## III. Conclusiones generales
[Completar después de ejecutar las tres tareas y revisar las métricas reales.]

## IV. Fuentes y apoyo
Declarar que los datos de regresión son simulados, indicar la procedencia de las fotografías y declarar el apoyo de herramientas de IA utilizado.
