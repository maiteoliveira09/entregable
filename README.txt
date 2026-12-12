EcoSort AI - PIAD-528 - Ingeniería de Software con Inteligencia Artificial
Entrega organizada según la separata: Tarea01 (HT-01/HT-02), Tarea02 (HT-03), Tarea03 (HT-04).

IMPORTANTE:
- Los datos de Tarea01 son simulados y el script los genera de forma reproducible.
- Tarea02 requiere fotografías reales propias: mínimo 15 imágenes de entrenamiento y 5 de prueba por clase.
  No se incluyen imágenes inventadas ni se declara un entrenamiento que no se ha realizado.
- Tarea03 necesita una imagen propia de papel y el modelo generado en Tarea01.
- Las capturas de evidencias deben tomarse después de ejecutar cada actividad.
- Completa en el informe tus apellidos/nombres, ID/bloque, instructor y centro de formación.

INSTALACIÓN (Windows PowerShell):
  py -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  pip install -r requirements.txt

ORDEN DE EJECUCIÓN:
1) python Tarea01/tarea01.py
2) Coloca las fotos reales en Tarea02/dataset/train y Tarea02/dataset/test (ver README de Tarea02).
   Luego ejecuta: python Tarea02/entrenar_modelo.py
3) Ejecuta la web con: python Tarea02/app.py y abre http://127.0.0.1:5000
4) Coloca una imagen propia en Tarea03/imagenes/papel.jpg
5) python Tarea03/tarea03.py --area 250 --imagen Tarea03/imagenes/papel.jpg

Dependencias principales: numpy, pandas, matplotlib, scikit-learn, tensorflow, opencv-python, flask, pillow.
