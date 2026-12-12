# Arquitectura EcoSort AI

## Flujo local
Camara o fotografia -> OpenCV -> ingreso manual del area en cm2 -> TensorFlow Lite -> peso estimado en gramos.

El area se introduce manualmente; no se detecta automaticamente.

## Edge Computing
Procesamiento local cerca de donde se generan los datos. EcoSort AI utiliza OpenCV y TensorFlow Lite en la computadora.

## Fog Computing
Una computadora intermedia puede recibir y organizar resultados de varias estaciones antes de enviarlos a la nube.

## Arduino Nano 33 BLE Sense
Se propone para recopilar datos de sensores y transmitir mediciones. No se ha probado fisicamente.

## Raspberry Pi
Se propone como estacion local para conectar una camara y ejecutar OpenCV y TensorFlow Lite.

## Implementacion
La practica se ejecuto en una computadora. Arduino y Raspberry Pi son propuestas futuras.
