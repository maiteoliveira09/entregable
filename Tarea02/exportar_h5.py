from pathlib import Path
import tensorflow as tf

raiz = Path(__file__).resolve().parent.parent
origen = raiz / "Tarea01" / "modelo" / "peso_papel.keras"
destino = raiz / "Tarea02" / "modelo" / "peso_papel.h5"

modelo = tf.keras.models.load_model(origen)
modelo.save(destino)

print("Modelo exportado correctamente:")
print(destino)
print("Tamaño:", destino.stat().st_size, "bytes")
