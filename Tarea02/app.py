from pathlib import Path
import json
import base64
import io
import numpy as np
import tensorflow as tf
from flask import Flask, request, render_template
from PIL import Image

ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "modelo" / "clasificador_residuos.keras"
CLASSES = ROOT / "modelo" / "clases.json"

app = Flask(__name__, template_folder="web", static_folder="web",
            static_url_path="/static")

model = None
classes = None

def cargar_modelo():
    global model, classes
    if model is None:
        model = tf.keras.models.load_model(MODEL)
        classes = json.loads(CLASSES.read_text(encoding="utf-8"))

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    confidence = None
    image_data = None

    if request.method == "POST":
        archivo = request.files.get("foto")

        if not archivo or not archivo.filename:
            return "Selecciona una fotografía.", 400

        try:
            imagen = Image.open(archivo.stream).convert("RGB")
            buffer = io.BytesIO()
            imagen.save(buffer, format="JPEG")
            image_data = base64.b64encode(buffer.getvalue()).decode("utf-8")

            imagen_modelo = imagen.resize((224, 224))
            datos = np.asarray(imagen_modelo, dtype=np.float32)[None, ...]

            cargar_modelo()
            probabilidades = model.predict(datos, verbose=0)[0]
            indice = int(np.argmax(probabilidades))
            confidence = round(float(probabilidades[indice]) * 100, 2)

            result = classes[indice] if confidence >= 70 else "Resultado incierto"

        except Exception as error:
            return f"No se pudo procesar la imagen: {error}", 400

    return render_template(
        "index.html",
        result=result,
        confidence=confidence,
        image_data=image_data
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
