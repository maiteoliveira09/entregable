from pathlib import Path
from PIL import Image, ImageDraw
import math

carpeta = Path("Tarea02/dataset/entrenamiento_extra/plastico")
archivos = sorted(carpeta.glob("*.jpg"))

ancho, alto = 180, 150
columnas = 5
filas = math.ceil(len(archivos) / columnas)

hoja = Image.new("RGB", (columnas * ancho, filas * alto), "white")
dibujo = ImageDraw.Draw(hoja)

for i, archivo in enumerate(archivos):
    try:
        imagen = Image.open(archivo).convert("RGB")
        imagen.thumbnail((ancho - 10, alto - 35))
        x = (i % columnas) * ancho
        y = (i // columnas) * alto
        hoja.paste(imagen, (x + (ancho - imagen.width)//2, y + 5))
        dibujo.text((x + 5, y + alto - 25), archivo.name, fill="black")
    except Exception as e:
        print("Imagen inválida:", archivo.name, e)

salida = carpeta / "vista_previa.jpg"
hoja.save(salida)
print("Vista previa creada:", salida.resolve())
