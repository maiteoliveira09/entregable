from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# ==========================================
# 1. CONFIGURACION
# ==========================================

ROOT = Path(__file__).resolve().parent

(ROOT / "datos").mkdir(exist_ok=True)
(ROOT / "modelo").mkdir(exist_ok=True)
(ROOT / "graficos").mkdir(exist_ok=True)

SEED = 42
np.random.seed(SEED)
tf.keras.utils.set_random_seed(SEED)

rng = np.random.default_rng(SEED)

# ==========================================
# 2. GENERACION DE DATOS SIMULADOS
# ==========================================

# 40 observaciones de papel de 80 g/m2.
# Formula: peso = area * 0.008 + ruido pequeno.

area = np.linspace(100, 1000, 40)
ruido = rng.normal(0, 0.025, size=40)
peso = area * 0.008 + ruido

df = pd.DataFrame({
    "area_cm2": area,
    "peso_g": peso
})

csv_path = ROOT / "datos" / "peso_papel.csv"
df.to_csv(csv_path, index=False)

print("\n========== DATOS SIMULADOS ==========")
print("Cantidad de registros:", len(df))
print("Valores faltantes:", int(df.isna().sum().sum()))
print(df.describe().round(4))

# ==========================================
# 3. PREPARACION DE LOS DATOS
# ==========================================

X = df[["area_cm2"]].to_numpy(dtype=np.float32)
y = df[["peso_g"]].to_numpy(dtype=np.float32)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=SEED
)

print("\n========== DIVISION DE DATOS ==========")
print("Datos de entrenamiento:", len(X_train))
print("Datos de prueba:", len(X_test))

# ==========================================
# 4. CONSTRUCCION DEL MODELO
# ==========================================

model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(1,)),
    tf.keras.layers.Rescaling(1.0 / 1000.0),
    tf.keras.layers.Dense(1)
])

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.01),
    loss="mse",
    metrics=["mae"]
)

# ==========================================
# 5. ENTRENAMIENTO
# ==========================================

print("\n========== ENTRENAMIENTO ==========")

history = model.fit(
    X_train,
    y_train,
    epochs=1000,
    batch_size=8,
    verbose=0
)

print("Entrenamiento finalizado.")
print("Epocas ejecutadas:", len(history.history["loss"]))
print("Perdida final:", round(history.history["loss"][-1], 6))

# ==========================================
# 6. EVALUACION DEL MODELO
# ==========================================

pred = model.predict(X_test, verbose=0).ravel()

mse = mean_squared_error(y_test.ravel(), pred)
rmse = float(np.sqrt(mse))
r2 = r2_score(y_test.ravel(), pred)

print("\n========== METRICAS ==========")
print(f"MSE:  {mse:.6f}")
print(f"RMSE: {rmse:.6f} g")
print(f"R2:   {r2:.4f}")

# ==========================================
# 7. GUARDAR MODELO Y RESULTADOS
# ==========================================

model_path = ROOT / "modelo" / "peso_papel.keras"
model.save(model_path)

resultados = pd.DataFrame({
    "area_cm2": X_test.ravel(),
    "peso_real_g": y_test.ravel(),
    "peso_predicho_g": pred
})

resultados.to_csv(
    ROOT / "resultados_prueba.csv",
    index=False
)

metricas = pd.DataFrame([{
    "MSE": mse,
    "RMSE_g": rmse,
    "R2": r2
}])

metricas.to_csv(
    ROOT / "metricas.csv",
    index=False
)

# ==========================================
# 8. GRAFICO DE VALORES REALES Y PREDICCIONES
# ==========================================

plt.figure(figsize=(9, 5))

plt.scatter(
    df["area_cm2"],
    df["peso_g"],
    label="Datos simulados"
)

xx = np.linspace(
    100,
    1000,
    100,
    dtype=np.float32
).reshape(-1, 1)

yy = model.predict(xx, verbose=0)

plt.plot(
    xx,
    yy,
    color="red",
    label="Prediccion del modelo"
)

plt.xlabel("Area (cm2)")
plt.ylabel("Peso (g)")
plt.title("Prediccion del peso del papel")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    ROOT / "graficos" / "real_vs_prediccion.png",
    dpi=150
)

plt.close()

# ==========================================
# 9. GRAFICO DE PERDIDA
# ==========================================

plt.figure(figsize=(9, 5))

plt.plot(
    history.history["loss"],
    label="Entrenamiento"
)

plt.xlabel("Epocas")
plt.ylabel("Error MSE")
plt.title("Perdida durante el entrenamiento")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    ROOT / "graficos" / "perdida.png",
    dpi=150
)

plt.close()

# ==========================================
# 10. TRES PREDICCIONES
# ==========================================

nuevas = np.array(
    [[150], [400], [850]],
    dtype=np.float32
)

estimaciones = model.predict(
    nuevas,
    verbose=0
).ravel()

predicciones = pd.DataFrame({
    "area_cm2": nuevas.ravel(),
    "peso_estimado_g": estimaciones
})

predicciones.to_csv(
    ROOT / "tres_predicciones.csv",
    index=False
)

print("\n========== TRES PREDICCIONES ==========")

for a, p in zip(nuevas.ravel(), estimaciones):
    print(f"Area: {a:.0f} cm2 -> Peso estimado: {p:.4f} g")

# ==========================================
# 11. ARCHIVOS GENERADOS
# ==========================================

print("\n========== ARCHIVOS GENERADOS ==========")
print("Datos:", csv_path)
print("Modelo:", model_path)
print("Metricas:", ROOT / "metricas.csv")
print("Resultados:", ROOT / "resultados_prueba.csv")
print("Predicciones:", ROOT / "tres_predicciones.csv")
print("Graficos:", ROOT / "graficos")
print("\nTAREA 01 FINALIZADA.")
