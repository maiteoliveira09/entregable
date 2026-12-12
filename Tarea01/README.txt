HT-01/HT-02. El script crea un CSV reproducible de 40 filas, divide 80/20 con semilla 42,
entrena una red Keras Sequential con Rescaling y Dense(1), calcula MSE/RMSE/R²,
genera gráficos, tres predicciones y guarda peso_papel.keras.
Aprendizaje supervisado: aprende con pares entrada-etiqueta (área, peso).
No supervisado: busca patrones/agrupaciones sin etiquetas proporcionadas.
CPU: tareas generales; GPU: entrenamiento paralelo; TPU: cargas TensorFlow grandes compatibles.
