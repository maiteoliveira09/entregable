from pathlib import Path
import argparse, cv2, numpy as np, tensorflow as tf, pandas as pd
ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
p = argparse.ArgumentParser()
p.add_argument("--area", type=float, required=True, help="Área ingresada manualmente en cm²")
p.add_argument("--imagen", required=True)
args = p.parse_args()
if args.area <= 0: raise SystemExit("El área debe ser mayor que cero.")
img = cv2.imread(args.imagen)
if img is None: raise SystemExit("No se pudo abrir la imagen.")
outdir = ROOT/"resultados"; outdir.mkdir(exist_ok=True)
resized = cv2.resize(img, (640, 480))
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
cv2.imwrite(str(outdir/"papel_redimensionado.jpg"), resized)
cv2.imwrite(str(outdir/"papel_gris.jpg"), gray)
keras_path = PROJECT/"Tarea01"/"modelo"/"peso_papel.keras"
if not keras_path.exists(): raise SystemExit("Primero ejecuta Tarea01/tarea01.py")
keras_model = tf.keras.models.load_model(keras_path)
tflite_path = ROOT/"modelo"/"peso_papel.tflite"
ROOT.joinpath("modelo").mkdir(exist_ok=True)
converter = tf.lite.TFLiteConverter.from_keras_model(keras_model)
tflite_path.write_bytes(converter.convert())
x = np.array([[args.area]], dtype=np.float32)
keras_pred = float(keras_model.predict(x, verbose=0)[0][0])
interpreter = tf.lite.Interpreter(model_path=str(tflite_path))
interpreter.allocate_tensors()
inp, out = interpreter.get_input_details()[0], interpreter.get_output_details()[0]
interpreter.set_tensor(inp["index"], x)
interpreter.invoke()
tflite_pred = float(interpreter.get_tensor(out["index"])[0][0])
label = f"Area: {args.area:.1f} cm2 | Peso: {tflite_pred:.4f} g"
cv2.putText(resized, label, (12,35), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0,0,0), 3, cv2.LINE_AA)
cv2.putText(resized, label, (12,35), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255,255,255), 1, cv2.LINE_AA)
cv2.imwrite(str(outdir/"resultado_peso.jpg"), resized)
sizes = {"peso_papel.keras": keras_path.stat().st_size, "peso_papel.tflite": tflite_path.stat().st_size}
pd.DataFrame([{"area_cm2":args.area,"keras_g":keras_pred,"tflite_g":tflite_pred,
               "diferencia_g":abs(keras_pred-tflite_pred)}]).to_csv(outdir/"comparacion_inferencia.csv", index=False)
pd.DataFrame([{"archivo":k,"bytes":v,"KB":v/1024} for k,v in sizes.items()]).to_csv(outdir/"tamanos_modelos.csv", index=False)
print("Keras:", keras_pred, "g | TFLite:", tflite_pred, "g")
print("Diferencia:", abs(keras_pred-tflite_pred), "g")
print("Tamaños (bytes):", sizes)
