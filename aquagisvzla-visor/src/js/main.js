import {
  inicializarMapa,
  cargarPozosEnMapa,
  establecerModoFiltro,
  alternarCapaIGVSB
} from "./map.js";
import { inicializarSidebar } from "./sidebar.js";

async function cargarComponente(ruta, selectorDestino, modo = "append") {
  const respuesta = await fetch(ruta);
  if (!respuesta.ok) {
    throw new Error(`No se pudo cargar el componente ${ruta} (${respuesta.status})`);
  }
  const html = await respuesta.text();
  const destino = document.querySelector(selectorDestino);
  if (!destino) {
    throw new Error(`No existe el contenedor ${selectorDestino}`);
  }

  if (modo === "replace") {
    destino.innerHTML = html;
  } else {
    destino.insertAdjacentHTML("beforeend", html);
  }
}

function configurarToggleEstadosIGVSB() {
  const toggleEstados = document.getElementById("toggle-capa-estados");
  if (!toggleEstados) return;

  toggleEstados.addEventListener("change", async (e) => {
    try {
      await alternarCapaIGVSB(e.target.checked);
    } catch (error) {
      console.error("Error al alternar capa IGVSB:", error);
      e.target.checked = false;
    }
  });
}

async function iniciarAplicacion() {
  try {
    await cargarComponente("./src/components/header.html", "body", "append");
    await cargarComponente("./src/components/visor-info.html", "body", "append");
    await cargarComponente("./src/components/sidebar.html", "body", "append");
    await cargarComponente("./src/components/auditoria-panel.html", "#contenedor-auditoria-panel", "replace");

    inicializarMapa();
    inicializarSidebar((nuevoModo) => {
      establecerModoFiltro(nuevoModo);
    }, "UTILES");
    configurarToggleEstadosIGVSB();

    await cargarPozosEnMapa();
  } catch (error) {
    console.error("Error iniciando AquaGIS Venezuela:", error);
  }
}

iniciarAplicacion();