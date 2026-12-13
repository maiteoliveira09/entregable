from pathlib import Path
from flask import Flask, jsonify, send_from_directory
import tensorflow as tf
import numpy as np

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
DATASET = ROOT / "dataset" / "test"
MODEL_PATH = ROOT / "modelo" / "clasificador_residuos.keras"
CLASSES = ["papel", "plastico", "carton"]

app = Flask(__name__, static_folder=str(WEB), static_url_path="/static")
modelo = tf.keras.models.load_model(MODEL_PATH)

def predecir(ruta):
    imagen = tf.keras.utils.load_img(ruta, target_size=(224, 224))
    x = tf.keras.utils.img_to_array(imagen)
    x = np.expand_dims(x, axis=0)
    predicciones = modelo.predict(x, verbose=0)[0]
    indice = int(np.argmax(predicciones))
    return CLASSES[indice], float(predicciones[indice]) * 100

@app.route("/")
def inicio():
    return send_from_directory(WEB, "evaluar_keras.html")

@app.route("/api/evaluar")
def evaluar():
    resultados = []
    for clase in CLASSES:
        carpeta = DATASET / clase
        for archivo in sorted(carpeta.iterdir()):
            if archivo.suffix.lower() not in {".jpg", ".jpeg", ".png", ".bmp", ".webp"}:
                continue
            prediccion, confianza = predecir(archivo)
            resultados.append({
                "archivo": archivo.name,
                "esperada": clase,
                "prediccion": prediccion,
                "confianza": round(confianza, 2),
                "resultado": "Incierto" if confianza < 70 else ("Correcto" if prediccion == clase else "Incorrecto")
            })
    aciertos = sum(r["prediccion"] == r["esperada"] for r in resultados)
    return jsonify({
        "resultados": resultados,
        "total": len(resultados),
        "aciertos": aciertos,
        "exactitud": round(aciertos / len(resultados) * 100, 2) if resultados else 0
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=False)


