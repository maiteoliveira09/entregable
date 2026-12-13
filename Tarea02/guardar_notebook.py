import nbformat
from nbclient import NotebookClient
from pathlib import Path

ruta = Path("Tarea02/exportacion.ipynb")
nb = nbformat.read(ruta, as_version=4)

cliente = NotebookClient(
    nb,
    timeout=600,
    kernel_name="python3",
    resources={"metadata": {"path": str(Path.cwd())}}
)

cliente.execute()
nbformat.write(nb, ruta)

print("\nNOTEBOOK EJECUTADO Y GUARDADO CORRECTAMENTE.")
