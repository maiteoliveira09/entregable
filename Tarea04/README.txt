PROYECTO ECOSORT AI - SENATI
TAREA 04 - HT-04: VISION ARTIFICIAL E IA EN DISPOSITIVOS DE BAJO CONSUMO

ESTUDIANTE: Maite Alina Oliveira Chujandama
CARRERA: Ingenieria de Software con Inteligencia Artificial
SEMESTRE: V

1. OBJETIVO
Integrar OpenCV y TensorFlow Lite para procesar una fotografia de papel y estimar su peso utilizando un modelo de regresion ejecutado localmente.

2. ARQUITECTURA DEL SISTEMA
El funcionamiento propuesto sigue estas etapas:

1. ENTRADA:
   Fotografia del papel y area ingresada manualmente por el usuario.

2. PROCESAMIENTO LOCAL:
   OpenCV lee la fotografia, comprueba que sea valida, la redimensiona a 640 x 480 y genera una version en escala de grises.

3. INFERENCIA:
   TensorFlow Lite recibe el area ingresada y ejecuta el modelo de regresion convertido y optimizado.

4. RESULTADO:
   El programa muestra el peso estimado y guarda una imagen con el resultado superpuesto.

Flujo:
Fotografia + area manual
        |
        v
Procesamiento con OpenCV
        |
        v
Modelo TensorFlow Lite
        |
        v
Estimacion del peso
        |
        v
Imagen y archivos de resultados

3. CONCEPTO DE TINYML
TinyML consiste en ejecutar modelos de aprendizaje automatico en dispositivos con recursos limitados, como microcontroladores. Permite realizar inferencias cerca del lugar donde se generan los datos, reduciendo la necesidad de enviar informacion a servidores externos.

En EcoSort AI se utiliza TensorFlow Lite como alternativa ligera al modelo Keras original. La conversion reduce el tamano del archivo y facilita una posible implementacion futura en hardware de bajo consumo.

4. EDGE COMPUTING Y FOG COMPUTING
EDGE COMPUTING:
El procesamiento se realiza cerca de la fuente de datos. En este proyecto, la computadora ejecuta OpenCV y TensorFlow Lite localmente, sin depender de un servicio remoto para obtener la estimacion.

FOG COMPUTING:
Agrega una capa intermedia entre los dispositivos y la nube. Puede utilizar equipos cercanos, como una computadora de borde o una pasarela, para coordinar y procesar informacion de varios dispositivos.

DIFERENCIA:
Edge procesa directamente en el dispositivo o cerca de la fuente. Fog incorpora una capa intermedia que puede coordinar varios dispositivos y servicios locales.

5. COMPARACION DE HARDWARE

ARDUINO NANO 33 BLE SENSE:
- Microcontrolador de bajo consumo.
- Integra sensores y conectividad Bluetooth Low Energy.
- Tiene memoria y capacidad de procesamiento limitadas.
- Es adecuado para modelos TinyML pequenos y tareas de inferencia especificas.
- Requiere adaptar y comprobar que el modelo quepa en sus recursos disponibles.

RASPBERRY PI:
- Computadora de placa unica que ejecuta un sistema operativo Linux.
- Ofrece mayores recursos de memoria y procesamiento que un microcontrolador.
- Permite conectar camaras y ejecutar aplicaciones de vision artificial mas completas.
- Es adecuada para prototipos de procesamiento local y sistemas Edge.

CONCLUSION DE LA COMPARACION:
Arduino es una alternativa para inferencias compactas de bajo consumo. Raspberry Pi ofrece mayor flexibilidad para procesar imagenes y ejecutar aplicaciones completas. La eleccion depende del tamano del modelo, los recursos necesarios y el consumo energetico esperado.

6. RESULTADOS DE LA COMPARACION KERAS Y TENSORFLOW LITE

Area: 200 cm2
Keras: 1.6069 g
TensorFlow Lite: 1.6069 g
Diferencia: 0 g

Area: 500 cm2
Keras: 4.0041 g
TensorFlow Lite: 4.0041 g
Diferencia: 0 g

Area: 900 cm2
Keras: 7.2004 g
TensorFlow Lite: 7.2004 g
Diferencia aproximada: 0.000000477 g

Tamano del modelo Keras: 18,105 bytes.
Tamano del modelo TensorFlow Lite: 1,124 bytes.
Reduccion aproximada: 93.79 %.

7. VALIDACIONES
El programa acepta areas entre 100 y 1000 cm2.
Se comprobo el funcionamiento con un area de 500 cm2 y se obtuvo una estimacion de 4.0041 g.

Las entradas fuera del rango permitido deben rechazarse.

8. LIMITACIONES
- El area se ingresa manualmente; OpenCV no la detecta automaticamente.
- La estimacion depende del modelo de regresion utilizado.
- Los datos de entrenamiento son simulados.
- El peso estimado no reemplaza una medicion con balanza.
- No se realizo una implementacion fisica en Arduino ni Raspberry Pi. La comparacion de hardware es una propuesta de despliegue futuro.

9. ARCHIVOS DEL PROYECTO
- tarea04.py: programa principal.
- peso_papel.keras: modelo original.
- peso_papel.tflite: modelo convertido.
- imagenes/papel.jpg: fotografia de entrada.
- imagenes/original.jpg: fotografia leida por OpenCV.
- imagenes/redimensionada.jpg: imagen de 640 x 480.
- imagenes/escala_grises.jpg: imagen procesada en escala de grises.
- imagenes/resultado.jpg: resultado con estimacion superpuesta.
- resultados/comparacion_modelos.csv: comparacion de tres areas.
- resultados/resultado_estimacion.txt: resultado de la ejecucion.

10. EJECUCION
Desde la carpeta principal EcoSort_AI:

python .\Tarea04\tarea04.py

Cuando el programa lo solicite, ingresar un area entre 100 y 1000 cm2.

PROYECTO ACADEMICO - SENATI