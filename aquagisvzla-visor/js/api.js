export async function obtenerPozos() {
    const response = await fetch('https://aquagisvzla-sigatlas-jo7l.onrender.com/pozos');
    if (!response.ok) {
        throw new Error('Error al obtener los pozos');
    }
    return await response.json();
}

export async function obtenerEstadosIGVSB() {
    const response = await fetch("https://aquagisvzla-sigatlas-jo7l.onrender.com/estados");
    if (!response.ok) {
        throw new Error(`Error al cargar estados: ${response.status}`);
    }
    return await response.json();
}

const API_BASE_URL = "http://127.0.0.1:8000";

export async function obtenerEstadosIGVSB() {
    const response = await fetch(`${API_BASE_URL}/estados`);
    if (!response.ok) {
        throw new Error(`Error al cargar estados IGVSB (${response.status})`);
    }
    return await response.json();
}