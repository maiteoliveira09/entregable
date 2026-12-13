# EcoSort AI - Arquitectura

OpenCV procesa la imagen, TensorFlow/Keras realiza la predicción y TensorFlow Lite ejecuta la inferencia local.

## Componentes
- OpenCV: lectura, redimensionamiento y escala de grises.
- TensorFlow/Keras: modelo original.
- TensorFlow Lite: inferencia local.
- Pandas: resultados CSV.

## Edge Computing
Procesamiento local en la computadora.

## Fog Computing
Capa intermedia propuesta para centralizar resultados de varios dispositivos. No implementada.

## TinyML
Uso de modelos ligeros en dispositivos de recursos limitados. La ejecución actual es en PC.

## Flujo
Usuario -> Imagen y área -> OpenCV -> Keras y TFLite -> Comparación -> Resultados.

## Conclusión
EcoSort AI integra procesamiento de imágenes y modelos ligeros para estimar el peso del papel localmente.
