from pathlib import Path
import csv
import shutil
import cv2
import numpy as np
import tensorflow as tf

BASE = Path(__file__).resolve().parent
IMG = BASE / "imagenes"
RES = BASE / "resultados"
MODELO = BASE / "peso_papel.keras"
TFLITE = BASE / "peso_papel.tflite"

IMG.mkdir(exist_ok=True)
RES.mkdir(exist_ok=True)

print("\n======================================")
print("       ECOSORT AI - TAREA 04")
print("======================================")
print("OpenCV:", cv2.__version__)
print("NumPy:", np.__version__)
print("TensorFlow:", tf.__version__)

# 1. Procesamiento de imagen con OpenCV
foto = IMG / "papel.jpg"

if not foto.exists():
    print("\nERROR: No se encuentra imagenes/papel.jpg")
    print("Copia una fotografía de papel con ese nombre y vuelve a ejecutar.")
    raise SystemExit(1)

imagen = cv2.imread(str(foto))

if imagen is None:
    print("ERROR: No se pudo leer la fotografía.")
    raise SystemExit(1)

cv2.imwrite(str(IMG / "original.jpg"), imagen)

redimensionada = cv2.resize(imagen, (640, 480))
cv2.imwrite(str(IMG / "redimensionada.jpg"), redimensionada)

gris = cv2.cvtColor(redimensionada, cv2.COLOR_BGR2GRAY)
cv2.imwrite(str(IMG / "escala_grises.jpg"), gris)

print("\nHO-08: Procesamiento de imagen completado.")
print("Imagen original:", imagen.shape)
print("Imagen redimensionada:", redimensionada.shape)
print("Imagen en escala de grises:", gris.shape)

# 2. Cargar modelo Keras existente
if not MODELO.exists():
    print("ERROR: No se encuentra peso_papel.keras")
    raise SystemExit(1)

modelo = tf.keras.models.load_model(MODELO, compile=False)
print("\nModelo Keras cargado correctamente.")

# 3. Convertir modelo a TensorFlow Lite
convertidor = tf.lite.TFLiteConverter.from_keras_model(modelo)
convertidor.optimizations = [tf.lite.Optimize.DEFAULT]
modelo_tflite = convertidor.convert()

TFLITE.write_bytes(modelo_tflite)

tam_keras = MODELO.stat().st_size
tam_tflite = TFLITE.stat().st_size

print("\nHO-09: Conversión TensorFlow Lite completada.")
print(f"Tamaño Keras: {tam_keras:,} bytes")
print(f"Tamaño TFLite: {tam_tflite:,} bytes")

# 4. Preparar intérprete TFLite
interprete = tf.lite.Interpreter(model_path=str(TFLITE))
interprete.allocate_tensors()

entrada = interprete.get_input_details()[0]
salida = interprete.get_output_details()[0]

print("\nEntrada TFLite:", entrada["shape"], entrada["dtype"])
print("Salida TFLite:", salida["shape"], salida["dtype"])

def predecir_tflite(area):
    dato = np.array([[area]], dtype=np.float32)

    if np.issubdtype(entrada["dtype"], np.integer):
        escala, cero = entrada["quantization"]
        if escala:
            dato = np.round(dato / escala + cero)
        dato = dato.astype(entrada["dtype"])
    else:
        dato = dato.astype(entrada["dtype"])

    interprete.set_tensor(entrada["index"], dato)
    interprete.invoke()
    resultado = interprete.get_tensor(salida["index"])

    if np.issubdtype(salida["dtype"], np.integer):
        escala, cero = salida["quantization"]
        if escala:
            resultado = (resultado.astype(np.float32) - cero) * escala

    return float(np.asarray(resultado).reshape(-1)[0])

# 5. Comparación de tres áreas
areas = [200.0, 500.0, 900.0]
comparaciones = []

print("\nCOMPARACIÓN KERAS VS TENSORFLOW LITE")
print("--------------------------------------")

for area in areas:
    pred_keras = float(modelo.predict(
        np.array([[area]], dtype=np.float32), verbose=0
    ).reshape(-1)[0])

    pred_tflite = predecir_tflite(area)
    diferencia = abs(pred_keras - pred_tflite)

    comparaciones.append([
        area, pred_keras, pred_tflite, diferencia
    ])

    print(
        f"Área: {area:.0f} cm2 | "
        f"Keras: {pred_keras:.4f} g | "
        f"TFLite: {pred_tflite:.4f} g | "
        f"Diferencia: {diferencia:.6f} g"
    )

with open(RES / "comparacion_modelos.csv", "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow(["area_cm2", "peso_keras_g", "peso_tflite_g", "diferencia_g"])
    escritor.writerows(comparaciones)

# 6. Solicitar área y validar
print("\nESTIMACIÓN DE PESO DEL PAPEL")
print("Rango permitido: 100 a 1000 cm2")

try:
    area_usuario = float(input("Ingresa el área del papel en cm2: ").replace(",", "."))
except ValueError:
    print("ERROR: Ingresa un número válido.")
    raise SystemExit(1)

if not 100 <= area_usuario <= 1000:
    print("ERROR: El área debe estar entre 100 y 1000 cm2.")
    raise SystemExit(1)

peso = predecir_tflite(area_usuario)

# 7. Mostrar resultado sobre la imagen
resultado = redimensionada.copy()
texto = f"Area: {area_usuario:.1f} cm2  Peso estimado: {peso:.3f} g"

cv2.putText(
    resultado, texto, (15, 35),
    cv2.FONT_HERSHEY_SIMPLEX, 0.65,
    (0, 120, 0), 2, cv2.LINE_AA
)

cv2.imwrite(str(IMG / "resultado.jpg"), resultado)

with open(RES / "resultado_estimacion.txt", "w", encoding="utf-8") as archivo:
    archivo.write("ECOSORT AI - TAREA 04\n")
    archivo.write(f"Fecha: {__import__('datetime').datetime.now()}\n")
    archivo.write(f"Área ingresada: {area_usuario} cm2\n")
    archivo.write(f"Peso estimado: {peso:.4f} g\n")
    archivo.write("Área ingresada manualmente; no se mide automáticamente.\n")

print("\n======================================")
print("TAREA 04 EJECUTADA CORRECTAMENTE")
print(f"Área ingresada: {area_usuario:.2f} cm2")
print(f"Peso estimado: {peso:.4f} g")
print("Imagen resultado:", IMG / "resultado.jpg")
print("Comparación:", RES / "comparacion_modelos.csv")
print("======================================")
