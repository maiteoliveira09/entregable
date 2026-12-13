import json
from pathlib import Path
from IPython import get_ipython

ruta = Path("Tarea02/exportacion.ipynb")
notebook = json.loads(ruta.read_text(encoding="utf-8"))

ip = get_ipython()
if ip is None:
    from IPython.terminal.embed import InteractiveShellEmbed
    ip = InteractiveShellEmbed()

for i, celda in enumerate(notebook["cells"], 1):
    if celda["cell_type"] == "code":
        codigo = "".join(celda["source"])
        if codigo.strip():
            print(f"\nEjecutando celda {i}...")
            resultado = ip.run_cell(codigo)
            if resultado.error_before_exec or resultado.error_in_exec:
                raise RuntimeError(f"Error en la celda {i}. Se detuvo la ejecución.")

print("\nEjecución de celdas finalizada.")
