from pathlib import Path
import argparse
import cv2
import numpy as np
import pandas as pd
import tensorflow as tf

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent

parser = argparse.ArgumentParser(description="EcoSort AI - Estimación del peso del papel")
parser.add_argument("--area", type=float, required=True,
                    help="Área del papel en cm² (100 a 1000)")
parser.add_argument("--imagen", required=True, help="Ruta de la fotografía")
args = parser.parse_args()

# Validación del área
if not np.isfinite(args.area) or not 100 <= args.area <= 1000:
    raise SystemExit(
        "ERROR: El área debe ser un número válido entre 100 y 1000 cm²."
    )

# Lectura y procesamiento de imagen
img = cv2.imread(args.imagen)
if img is None:
    raise SystemExit("ERROR: No se pudo abrir la imagen indicada.")

outdir = ROOT / "resultados"
outdir.mkdir(exist_ok=True)

resized = cv2.resize(img, (640, 480))
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

cv2.imwrite(str(outdir / "papel_redimensionado.jpg"), resized)
cv2.imwrite(str(outdir / "papel_gris.jpg"), gray)

# Carga del modelo Keras
keras_path = PROJECT / "Tarea01" / "modelo" / "peso_papel.keras"
if not keras_path.exists():
    raise SystemExit("ERROR: No se encontró Tarea01/modelo/peso_papel.keras")

keras_model = tf.keras.models.load_model(keras_path, compile=False)

# Conversión optimizada a TensorFlow Lite
model_dir = ROOT / "modelo"
model_dir.mkdir(exist_ok=True)
tflite_path = model_dir / "peso_papel.tflite"

converter = tf.lite.TFLiteConverter.from_keras_model(keras_model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
tflite_path.write_bytes(converter.convert())

# Inferencia Keras
x = np.array([[args.area]], dtype=np.float32)
keras_pred = float(np.asarray(
    keras_model.predict(x, verbose=0)
).reshape(-1)[0])

# Inferencia TFLite
interpreter = tf.lite.Interpreter(model_path=str(tflite_path))
interpreter.allocate_tensors()

inp = interpreter.get_input_details()[0]
out = interpreter.get_output_details()[0]

tensor = x.astype(inp["dtype"]).reshape(inp["shape"])
interpreter.set_tensor(inp["index"], tensor)
interpreter.invoke()

tflite_pred = float(
    interpreter.get_tensor(out["index"]).reshape(-1)[0]
)

# Superponer predicción en la fotografía
label = f"Area: {args.area:.1f} cm2 | Peso: {tflite_pred:.4f} g"

cv2.putText(resized, label, (12, 35),
            cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 0, 0), 3, cv2.LINE_AA)
cv2.putText(resized, label, (12, 35),
            cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 1, cv2.LINE_AA)

cv2.imwrite(str(outdir / "resultado.jpg"), resized)
cv2.imwrite(str(outdir / "resultado_peso.jpg"), resized)

# Registrar comparación de inferencia
diferencia = abs(keras_pred - tflite_pred)

pd.DataFrame([{
    "area_cm2": args.area,
    "keras_g": keras_pred,
    "tflite_g": tflite_pred,
    "diferencia_g": diferencia
}]).to_csv(outdir / "comparacion_inferencia.csv", index=False)

# Registrar tamaños reales
sizes = {
    "peso_papel.keras": keras_path.stat().st_size,
    "peso_papel.tflite": tflite_path.stat().st_size
}

pd.DataFrame([
    {"archivo": nombre, "bytes": tamano, "KB": tamano / 1024}
    for nombre, tamano in sizes.items()
]).to_csv(outdir / "tamanos_modelos.csv", index=False)

print("\n=== ECOSORT AI: RESULTADO ===")
print(f"Área ingresada: {args.area:.1f} cm²")
print(f"Predicción Keras: {keras_pred:.6f} g")
print(f"Predicción TFLite: {tflite_pred:.6f} g")
print(f"Diferencia: {diferencia:.9f} g")
print("Tamaños (bytes):", sizes)
print("Imagen guardada:", outdir / "resultado.jpg")
print("Ejecución completada correctamente.")
