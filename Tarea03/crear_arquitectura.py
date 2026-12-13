import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from pathlib import Path

fig, ax = plt.subplots(figsize=(14, 8))
ax.set_xlim(0, 14)
ax.set_ylim(0, 8)
ax.axis("off")

nodes = {
    "usuario": (5.2, 6.8, 3.6, 0.7, "USUARIO\nImagen JPG + área (cm²)"),
    "opencv": (0.5, 4.8, 3.5, 1.0, "OPENCV\nLectura · Redimensionamiento\nEscala de grises"),
    "keras": (5.2, 4.8, 3.6, 1.0, "TENSORFLOW / KERAS\nModelo de regresión\nPredicción de referencia"),
    "tflite": (10, 4.8, 3.5, 1.0, "TENSORFLOW LITE\nModelo convertido\nInferencia local"),
    "compare": (4.5, 2.7, 5, 0.9, "COMPARACIÓN DE PREDICCIONES\nDiferencia entre Keras y TFLite"),
    "result": (4.5, 0.7, 5, 0.9, "RESULTADOS\nImagen procesada · Archivos CSV"),
}

for x, y, w, h, label in nodes.values():
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.08",
                                facecolor="#e2eee4",edgecolor="#286447",linewidth=2))
    ax.text(x+w/2,y+h/2,label,ha="center",va="center",fontsize=10,weight="bold")

def arrow(a,b):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="->",mutation_scale=18,
                                 linewidth=1.8,color="#286447"))

arrow((7,6.8),(7,5.9))
arrow((5.3,6.8),(2.3,5.9))
arrow((8.7,5.3),(10,5.3))
arrow((7,4.8),(7,3.6))
arrow((11.7,4.8),(9.5,3.6))
arrow((7,2.7),(7,1.6))
arrow((2.3,4.8),(4.5,1.2))

ax.text(7,7.8,"ECOSORT AI – ARQUITECTURA DEL SISTEMA",
        ha="center",fontsize=16,weight="bold")
ax.text(7,0.15,"Edge: procesamiento local | Fog y TinyML: posibilidades de ampliación",
        ha="center",fontsize=9)

salida = Path("Tarea03/resultados/arquitectura.png")
salida.parent.mkdir(parents=True,exist_ok=True)
plt.savefig(salida,dpi=180,bbox_inches="tight")
plt.close()
print("DIAGRAMA GENERADO:",salida.resolve())
