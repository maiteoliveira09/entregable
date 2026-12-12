from pathlib import Path
import nbformat as nbf

raiz = Path(__file__).resolve().parent
notebook = nbf.v4.new_notebook()

notebook.cells = [
    nbf.v4.new_markdown_cell(
        "# Exportación del modelo de peso del papel\n"
        "## EcoSort AI - Tarea 02\n\n"
        "Este notebook carga el modelo Keras entrenado en la Tarea 01 "
        "y lo exporta al formato HDF5 (.h5)."
    ),
    nbf.v4.new_code_cell(
        "from pathlib import Path\n"
        "import tensorflow as tf\n\n"
        "raiz = Path.cwd()\n"
        "origen = raiz / 'Tarea01' / 'modelo' / 'peso_papel.keras'\n"
        "destino = raiz / 'Tarea02' / 'modelo' / 'peso_papel.h5'\n\n"
        "print('Modelo de origen:', origen)\n"
        "print('Destino:', destino)"
    ),
    nbf.v4.new_code_cell(
        "modelo = tf.keras.models.load_model(origen)\n"
        "modelo.summary()"
    ),
    nbf.v4.new_code_cell(
        "modelo.save(destino)\n"
        "print('Exportación completada:', destino)\n"
        "print('Tamaño:', destino.stat().st_size, 'bytes')"
    ),
    nbf.v4.new_markdown_cell(
        "## Conclusión\n\n"
        "El modelo de regresión entrenado en la Tarea 01 fue exportado "
        "al formato HDF5 para facilitar su reutilización. "
        "El clasificador de residuos se conserva por separado."
    )
]

notebook.metadata = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    },
    "language_info": {"name": "python"}
}

salida = raiz / "exportacion.ipynb"
nbf.write(notebook, salida)
print("Notebook creado:", salida)
