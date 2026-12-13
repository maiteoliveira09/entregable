from pathlib import Path
import json
import tensorflow as tf
from tensorflow.keras import layers

ROOT = Path(__file__).resolve().parent
train_dir = ROOT / "dataset" / "train"
test_dir = ROOT / "dataset" / "test"
classes = ["papel", "plastico", "carton"]

for split, needed in [(train_dir, 15), (test_dir, 5)]:
    for c in classes:
        folder = split / c
        count = sum(1 for p in folder.iterdir()
                    if p.suffix.lower() in [".jpg", ".jpeg", ".png"])
        if count < needed:
            raise SystemExit(f"Faltan imágenes en {folder}: {count}/{needed}")

train = tf.keras.utils.image_dataset_from_directory(
    train_dir, image_size=(224, 224), batch_size=8,
    label_mode="categorical", class_names=classes, seed=42
)

test = tf.keras.utils.image_dataset_from_directory(
    test_dir, image_size=(224, 224), batch_size=5,
    label_mode="categorical", class_names=classes, shuffle=False
)

augment = tf.keras.Sequential([
    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.08),
    layers.RandomZoom(0.12),
    layers.RandomContrast(0.10)
])

base = tf.keras.applications.MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights="imagenet"
)
base.trainable = False

inputs = layers.Input(shape=(224, 224, 3))
x = augment(inputs)
x = tf.keras.applications.mobilenet_v2.preprocess_input(x)
x = base(x, training=False)
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dropout(0.35)(x)
x = layers.Dense(128, activation="relu")(x)
x = layers.Dropout(0.25)(x)
outputs = layers.Dense(3, activation="softmax")(x)

model = tf.keras.Model(inputs, outputs)

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.0005),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

print("\nETAPA 1: entrenamiento de la capa clasificadora")
model.fit(train, epochs=12, verbose=1)

print("\nETAPA 2: ajuste fino de MobileNetV2")
base.trainable = True

for layer in base.layers[:-30]:
    layer.trainable = False

for layer in base.layers:
    if isinstance(layer, layers.BatchNormalization):
        layer.trainable = False

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.00001),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

model.fit(train, epochs=8, verbose=1)

loss, acc = model.evaluate(test, verbose=0)
print(f"\nRESULTADO DE PRUEBA: accuracy={acc:.4f}; loss={loss:.4f}")

out = ROOT / "modelo" / "clasificador_residuos_mejorado_v3.keras"
model.save(out)
print(f"\nMODELO NUEVO GUARDADO: {out}")
