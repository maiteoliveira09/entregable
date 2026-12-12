from pathlib import Path
import requests

DESTINO = Path("Tarea02/dataset/entrenamiento_extra/plastico")
DESTINO.mkdir(parents=True, exist_ok=True)

BUSQUEDAS = [
    "plastic disposable cup",
    "plastic drinking cup",
    "plastic bucket",
    "plastic pail",
    "plastic containers recycling"
]

API = "https://commons.wikimedia.org/w/api.php"
SESION = requests.Session()
SESION.headers.update({"User-Agent": "EcoSortAI/1.0 (educational project)"})

contador = 1

for termino in BUSQUEDAS:
    parametros = {
        "action": "query",
        "generator": "search",
        "gsrsearch": f"filetype:bitmap {termino}",
        "gsrnamespace": 6,
        "gsrlimit": 10,
        "prop": "imageinfo",
        "iiprop": "url",
        "iiurlwidth": 500,
        "format": "json"
    }

    try:
        respuesta = SESION.get(API, params=parametros, timeout=30)
        respuesta.raise_for_status()
        paginas = respuesta.json().get("query", {}).get("pages", {})

        for pagina in paginas.values():
            info = pagina.get("imageinfo", [{}])[0]
            url = info.get("thumburl") or info.get("url")
            if not url:
                continue

            try:
                imagen = SESION.get(url, timeout=30)
                imagen.raise_for_status()

                if not imagen.headers.get("Content-Type", "").startswith("image/"):
                    continue

                extension = ".jpg"
                nombre = DESTINO / f"extra_{contador:02d}{extension}"
                nombre.write_bytes(imagen.content)
                print("Descargada:", nombre)
                contador += 1
            except Exception as error:
                print("No se pudo descargar:", error)

    except Exception as error:
        print("Error de búsqueda:", termino, error)

print(f"\nTotal descargado: {contador - 1}")
