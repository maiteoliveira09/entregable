HT-03 - Clasificador web.
Crea estas carpetas y coloca imágenes JPG/PNG reales, limpias y variadas:
dataset/train/{papel,plastico,carton}: al menos 15 por clase.
dataset/test/{papel,plastico,carton}: 5 por clase, separadas y nunca usadas para entrenar.
El entrenamiento exporta clasificador_residuos.keras y clases.json.
La aplicación web permite cargar imagen y muestra clase/confianza; bajo 70% indica Resultado incierto.
Para cumplir la separata, conserva evidencia de Teachable Machine y exportación TF.js
(model.json, metadata.json y pesos) si realizas ese flujo. Este proyecto ofrece una alternativa
Python/Keras para ejecutar localmente; no debe confundirse con una exportación TF.js.
