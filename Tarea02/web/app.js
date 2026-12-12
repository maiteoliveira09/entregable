const formulario = document.getElementById("formulario");
const entrada = document.getElementById("foto");
const vistaPrevia = document.getElementById("vistaPrevia");
const botonLocal = document.getElementById("clasificarLocal");
const estadoModelo = document.getElementById("estadoModelo");
const resultadoLocal = document.getElementById("resultadoLocal");
const claseLocal = document.getElementById("claseLocal");
const confianzaLocal = document.getElementById("confianzaLocal");

const URL_MODELO = "/static/teachable_model/";
let modelo = null;

async function cargarModelo() {
    try {
        modelo = await tmImage.load(
            URL_MODELO + "model.json",
            URL_MODELO + "metadata.json"
        );

        estadoModelo.textContent =
            "Modelo de Teachable Machine cargado correctamente.";
        botonLocal.disabled = false;
        console.log("Modelo Teachable Machine cargado.");
    } catch (error) {
        console.error("Error al cargar el modelo:", error);
        estadoModelo.textContent =
            "No se pudo cargar el modelo de Teachable Machine.";
    }
}

entrada.addEventListener("change", function () {
    const archivo = entrada.files[0];
    resultadoLocal.style.display = "none";

    if (archivo && archivo.type.startsWith("image/")) {
        vistaPrevia.src = URL.createObjectURL(archivo);
        vistaPrevia.style.display = "block";
    } else {
        vistaPrevia.removeAttribute("src");
        vistaPrevia.style.display = "none";
    }
});

botonLocal.addEventListener("click", async function () {
    if (!entrada.files.length || !modelo) return;

    botonLocal.disabled = true;
    botonLocal.textContent = "Clasificando...";

    try {
        await vistaPrevia.decode();

        const predicciones = await modelo.predict(vistaPrevia);
        predicciones.sort((a, b) => b.probability - a.probability);

        const mejor = predicciones[0];
        const confianza = mejor.probability * 100;

        claseLocal.textContent = confianza >= 70
            ? "Resultado: " + mejor.className
            : "Resultado: Incierto";

        confianzaLocal.textContent =
            "Confianza: " + confianza.toFixed(2) + " %";

        resultadoLocal.style.display = "block";

    } catch (error) {
        console.error("Error al clasificar:", error);
        alert("No se pudo clasificar la fotografía.");
    } finally {
        botonLocal.disabled = false;
        botonLocal.textContent = "Clasificar con TensorFlow.js";
    }
});

formulario.addEventListener("submit", function (evento) {
    if (!entrada.files.length) {
        evento.preventDefault();
        alert("Selecciona una fotografía.");
    }
});

cargarModelo();
