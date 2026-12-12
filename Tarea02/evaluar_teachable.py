from pathlib import Path
from flask import Flask, jsonify, send_from_directory

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
DATASET = ROOT / "dataset" / "test"
CLASSES = ["papel", "plastico", "carton"]

app = Flask(__name__, static_folder=str(WEB), static_url_path="/static")

@app.route("/")
def inicio():
    return send_from_directory(WEB, "evaluar_teachable.html")

@app.route("/api/imagenes")
def listar_imagenes():
    extensiones = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    datos = []
    for clase in CLASSES:
        carpeta = DATASET / clase
        for archivo in sorted(carpeta.iterdir()):
            if archivo.is_file() and archivo.suffix.lower() in extensiones:
                datos.append({
                    "archivo": archivo.name,
                    "esperada": clase,
                    "url": f"/dataset/{clase}/{archivo.name}"
                })
    return jsonify(datos)

@app.route("/dataset/<clase>/<path:nombre>")
def imagen_prueba(clase, nombre):
    if clase not in CLASSES:
        return "Clase no válida", 404
    return send_from_directory(DATASET / clase, nombre)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
