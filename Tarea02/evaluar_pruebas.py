from pathlib import Path
import numpy as np
import pandas as pd
import tensorflow as tf
import matplotlib.pyplot as plt
from PIL import Image
from sklearn.metrics import confusion_matrix, classification_report, ConfusionMatrixDisplay

ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "dataset" / "test"
MODEL_PATH = ROOT / "modelo" / "clasificador_residuos.keras"
CLASSES = ["papel", "plastico", "carton"]
EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

print("Cargando modelo...")
model = tf.keras.models.load_model(MODEL_PATH)

resultados = []

print("\nEvaluando imagenes de prueba...\n")

for clase_esperada in CLASSES:
    carpeta = DATASET / clase_esperada

    for archivo in sorted(carpeta.iterdir()):
        if archivo.suffix.lower() not in EXTENSIONS:
            continue

        try:
            imagen = Image.open(archivo).convert("RGB").resize((224, 224))
            datos = np.asarray(imagen, dtype=np.float32)[None, ...]

            probabilidades = model.predict(datos, verbose=0)[0]
            indice = int(np.argmax(probabilidades))
            clase_predicha = CLASSES[indice]
            confianza = float(probabilidades[indice]) * 100
            correcto = clase_esperada == clase_predicha

            estado = "Resultado incierto" if confianza < 70 else (
                "Correcto" if correcto else "Incorrecto"
            )

            resultados.append({
                "imagen": archivo.name,
                "clase_esperada": clase_esperada,
                "prediccion": clase_predicha,
                "confianza_porcentaje": round(confianza, 2),
                "resultado": estado,
                "acierto": int(correcto)
            })

            print(
                f"{archivo.name}: Esperado={clase_esperada} | "
                f"Prediccion={clase_predicha} | "
                f"Confianza={confianza:.2f}% | {estado}"
            )

        except Exception as error:
            print(f"Error al procesar {archivo.name}: {error}")

if not resultados:
    raise SystemExit("No se encontraron imagenes validas.")

df = pd.DataFrame(resultados)
salida = ROOT / "resultados"
salida.mkdir(exist_ok=True)

df.to_csv(salida / "pruebas_15.csv", index=False, encoding="utf-8-sig")

y_true = df["clase_esperada"]
y_pred = df["prediccion"]

matriz = confusion_matrix(y_true, y_pred, labels=CLASSES)
pd.DataFrame(matriz, index=CLASSES, columns=CLASSES).to_csv(
    salida / "matriz_confusion.csv", encoding="utf-8-sig"
)

fig, ax = plt.subplots(figsize=(7, 6))
display = ConfusionMatrixDisplay(
    confusion_matrix=matriz,
    display_labels=CLASSES
)
display.plot(ax=ax, cmap="Blues", values_format="d")
ax.set_title("Matriz de confusion - EcoSort AI")
plt.tight_layout()
fig.savefig(salida / "matriz_confusion.png", dpi=160)
plt.close(fig)

informe = classification_report(
    y_true, y_pred, labels=CLASSES, zero_division=0
)
(salida / "informe_clasificacion.txt").write_text(
    informe, encoding="utf-8"
)

total = len(df)
aciertos = int(df["acierto"].sum())
precision = aciertos / total * 100

print("\n========== RESULTADO FINAL ==========")
print("Imagenes evaluadas:", total)
print("Aciertos:", aciertos)
print("Errores:", total - aciertos)
print(f"Precision de clasificacion: {precision:.2f}%")
print("Archivos guardados en:", salida)
print("- pruebas_15.csv")
print("- matriz_confusion.csv")
print("- matriz_confusion.png")
print("- informe_clasificacion.txt")
