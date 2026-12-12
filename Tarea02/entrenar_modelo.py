from pathlib import Path
import json, tensorflow as tf
from tensorflow.keras import layers
ROOT = Path(__file__).resolve().parent
train_dir, test_dir = ROOT/"dataset"/"train", ROOT/"dataset"/"test"
classes = ["papel", "plastico", "carton"]
for split in [train_dir, test_dir]:
    for c in classes:
        folder = split/c
        count = len(list(folder.glob("*.jpg"))) + len(list(folder.glob("*.jpeg"))) + len(list(folder.glob("*.png")))
        needed = 15 if split == train_dir else 5
        if count < needed:
            raise SystemExit(f"Faltan imágenes: {folder} tiene {count}; requiere al menos {needed}.")
train = tf.keras.utils.image_dataset_from_directory(
    train_dir, image_size=(224,224), batch_size=8, label_mode="categorical",
    class_names=classes, seed=42)
val = tf.keras.utils.image_dataset_from_directory(
    test_dir, image_size=(224,224), batch_size=5, label_mode="categorical",
    class_names=classes, shuffle=False)
augment = tf.keras.Sequential([layers.RandomFlip("horizontal"), layers.RandomRotation(0.08), layers.RandomZoom(0.1)])
base = tf.keras.applications.MobileNetV2(input_shape=(224,224,3), include_top=False, weights="imagenet")
base.trainable = False
inputs = layers.Input((224,224,3))
x = augment(inputs)
x = tf.keras.applications.mobilenet_v2.preprocess_input(x)
x = base(x, training=False)
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dropout(0.2)(x)
outputs = layers.Dense(3, activation="softmax")(x)
model = tf.keras.Model(inputs, outputs)
model.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])
model.fit(train, validation_data=val, epochs=8)
(ROOT/"modelo").mkdir(exist_ok=True)
model.save(ROOT/"modelo"/"clasificador_residuos.keras")
(ROOT/"modelo"/"clases.json").write_text(json.dumps(classes, ensure_ascii=False), encoding="utf-8")
loss, acc = model.evaluate(val, verbose=0)
print(f"Evaluación del conjunto de prueba: accuracy={acc:.4f}; loss={loss:.4f}")
