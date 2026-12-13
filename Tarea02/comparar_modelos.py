
from pathlib import Path
import csv
import gc
import tensorflow as tf
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "dataset" / "test"
OUT = ROOT / "resultados"
OUT.mkdir(exist_ok=True)

clases = ["papel", "plastico", "carton"]

# Se excluyen las copias duplicadas y las versiones que no existen.
modelos = [
    "clasificador_residuos.keras",
    "clasificador_residuos_web.keras",
    "clasificador_residuos_mejorado.keras",
]

imagenes = []

for clase in clases:
    carpeta = DATA / clase

    if not carpeta.exists():
        raise FileNotFoundError(f"No existe la carpeta: {carpeta}")

    for archivo in sorted(carpeta.iterdir()):
        if archivo.suffix.lower() in [".jpg", ".jpeg", ".png"]:
            imagen = tf.keras.utils.load_img(
                archivo,
                target_size=(224, 224)
            )
            x = tf.keras.utils.img_to_array(imagen)
            imagenes.append(
                (archivo.name, clase, np.expand_dims(x, axis=0))
            )

if not imagenes:
    raise RuntimeError("No se encontraron imágenes de prueba.")

resumen = []
detalle = []

for nombre in modelos:
    ruta = ROOT / "modelo" / nombre

    if not ruta.exists():
        print(f"NO ENCONTRADO: {nombre}")
        continue

    print(f"\nEvaluando: {nombre}")

    tf.keras.backend.clear_session()
    modelo = tf.keras.models.load_model(ruta)

    aciertos = 0
    total = 0

    for archivo, clase_real, x in imagenes:
        prediccion = modelo.predict(x, verbose=0)[0]
        indice = int(np.argmax(prediccion))
        clase_predicha = clases[indice]
        confianza = float(prediccion[indice])

        correcto = clase_predicha == clase_real
        aciertos += int(correcto)
        total += 1

        detalle.append([
            nombre,
            archivo,
            clase_real,
            clase_predicha,
            round(confianza * 100, 2),
            "SI" if correcto else "NO"
        ])

    porcentaje = (aciertos / total) * 100

    resumen.append([
        nombre,
        aciertos,
        total,
        round(porcentaje, 2)
    ])

    print(f"Resultado: {aciertos}/{total} ({porcentaje:.2f} %)")

    del modelo
    gc.collect()

with open(
    OUT / "comparacion_modelos.csv",
    "w",
    newline="",
    encoding="utf-8"
) as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow([
        "modelo",
        "aciertos",
        "total",
        "precision_porcentaje"
    ])
    escritor.writerows(resumen)

with open(
    OUT / "comparacion_predicciones_modelos.csv",
    "w",
    newline="",
    encoding="utf-8"
) as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow([
        "modelo",
        "imagen",
        "clase_real",
        "clase_predicha",
        "confianza_porcentaje",
        "correcto"
    ])
    escritor.writerows(detalle)

print("\n--- COMPARACIÓN FINALIZADA ---")
print(f"Modelos evaluados: {len(resumen)}")
print(f"Imágenes evaluadas por modelo: {len(imagenes)}")
print(f"Resultados guardados en: {OUT}")
