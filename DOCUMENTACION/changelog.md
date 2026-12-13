# 📜 CHANGELOG — AquaGISVZLA

Este documento registra los cambios más importantes del proyecto AquaGISVZLA por versión, siguiendo buenas prácticas de control de versiones y documentación técnica.
## v2.3.0- 2026-12-13

### Added
- Integración de la capa **División Político-Territorial (IGVSB)** en el visor para auditoría espacial de pozos, respaldada por el endpoint `/estados` con geometrías simplificadas y trazo discontinuo en zonas limítrofes o sin entidad asignada.
- Enlace discreto a la fuente oficial del **IGVSB** (`https://igvsb.gob.ve/servicio/7`) junto al control de la capa.

### Changed
- Configuración temporal de despliegue en Render y GitHub Pages desde la rama `feature/mapa-estados` para validación integral en entorno local y web.

### Fixed
- Limpieza de código y depuración de `main.py` y `api.js` (eliminación de importaciones duplicadas y ajuste de rutas).
- Eliminación del contorno de enfoque (`outline`) al seleccionar vectores interactivos en el mapa.
## v2.2 - 2025-12-12 
### Cambiado
- **Arquitectura modular del visor web (`aquagisvzla-visor`):** se redujo `index.html` a la estructura base del mapa y punto de entrada del script principal, separando los elementos de interfaz en fragmentos HTML independientes (`src/components/header.html`, `src/components/visor-info.html`, `src/components/sidebar.html`, `src/components/auditoria-panel.html`) montados dinámicamente mediante `fetch`.
- **Separación de responsabilidades en JavaScript (`src/js/`):** se dividió la lógica del visor en módulos dedicados (`main.js` para orquestación e inicialización, `map.js` para el mapa Leaflet y capas de pozos, `sidebar.js` para controles laterales, contador y panel informativo del visor, y `auditoria.js` para el filtrado y panel de auditoría espacial), retirando los scripts monolíticos anteriores (`js/filtros.js`, `js/infoVisor.js`, `js/map.js`).
### Seguridad

- Activado Row-Level Security (RLS) en las tablas de la aplicación.
- Aplicado `security_invoker` en las vistas según las recomendaciones de Supabase Security Advisor.
- Restringidos los orígenes CORS del backend FastAPI a:
  - `https://derinsonrojas.github.io`
  - `http://localhost:5173`
  - `http://127.0.0.1:5173`
- Limitados los métodos HTTP permitidos mediante CORS a `GET`.
- Eliminado el atributo `propietario` del GeoJSON público generado por el endpoint `/pozos`.
- Revisada la arquitectura de acceso a datos y verificado que el frontend consume la información exclusivamente a través de FastAPI.

### Verificación

- Pruebas superadas en entorno local.
- Pruebas superadas en producción (GitHub Pages + Render).
- Funcionamiento correcto tras la activación de RLS y el endurecimiento de la configuración de seguridad.

## v2.2 - 2026-11-21

### Added
- Despliegue completo de la arquitectura desacoplada en producción: base de datos espacial PostgreSQL + PostGIS en **Supabase** (>14.000 pozos), API REST con **FastAPI** en **Render** y visor estático con **Leaflet** en **GitHub Pages**.
- Conexión segura a Supabase mediante *Connection Pooler* (`sslmode=require`) y gestión de credenciales en el servidor con variables de entorno.

### Improved
- Consumo directo del endpoint GeoJSON de producción (`https://aquagisvzla-sigatlas-jo7l.onrender.com/pozos`) desde el cliente web (`api.js`), permitiendo iterar en nuevas funcionalidades en local sin afectar la rama estable `main`.

### Fixed
- Aislamiento definitivo de entornos entre desarrollo local y producción en la nube, consolidando `main` como rama de referencia estable.

## v2.1 - 2026-11-10

### Added
- Ruta principal (`/`) en FastAPI con respuesta JSON informativa sobre el estado del sistema y acceso a la documentación interactiva (`/docs`).
- Confirmación y verificación de compatibilidad de despliegue del visor frontend en **GitHub Pages**.

### Improved
- Enrutamiento REST refactorizado: la consulta de pozos y generación GeoJSON se mantiene exclusivamente en la ruta `/pozos`.

### Fixed
- Solucionado el error `404 Not Found` en la ruta raíz del backend local (`http://127.0.0.1:8000/`).

---
---

## 🟩 v2.0 — Visor Web Local + Arquitectura Integrada (19/10/2026)

### Added
- Backend FastAPI con endpoint `/pozos` sirviendo GeoJSON desde PostgreSQL + PostGIS.
- Visor web local basado en Leaflet + Vite.
- Simbología dinámica por `auditoria_estado` (COINCIDE, FUERA DE LIMITES, NO COINCIDE, SIN ENTIDAD).
- Popups con indicadores booleanos (química, litología, niveles, datos técnicos).
- Estructura modular del visor (`css/`, `js/`, `public/`, `src/`).
- Documentación profesional: README, ROADMAP, actualización de VERSIONES.md.
- Reorganización completa del repositorio con separación clara entre backend, visor, ETL y documentación.

### Improved
- Refactor visual del popup.
- Ajuste del color “SIN ENTIDAD” a un tono naranja más agradable.
- Limpieza del repositorio y actualización de `.gitignore`.
- Estabilidad del backend al iniciar con `uvicorn`.

### Fixed
- Doble instancia de FastAPI que impedía el funcionamiento correcto de CORS.
- Corrección del tipo de dato `id_pozo` en el modelo Pydantic.
- Errores menores en la estructura del visor y rutas internas.

---

## 🟦 v1.8 — Preparación para el visor web + Optimización técnica (13/10/2026)

### Added
- Implementación del dump binario (`pg_dump -Fc`) como método oficial de respaldo.
- Documentación del proceso de restauración en `MANUAL_RESTAURACION_BD.md`.

### Improved
- Eliminación del TRUNCATE del flujo ETL.
- Limpieza completa del repositorio.
- Optimización del entorno técnico para despliegues futuros.

### Fixed
- Restauración exitosa en entorno aislado para validar reproducibilidad.

---

## 🟩 v1.7 — Refactorización estructural del sistema de pozos (26/09/2026)

### Added
- Normalización de `pozos_master` y separación de atributos físicos.
- Automatización del ETL de litología con nuevas reglas y triggers.
- Vista `v_pozos_relaciones` para auditoría relacional.

### Improved
- Eliminación de dependencias CASCADE.
- Consolidación de claves foráneas hacia `pozos_master`.

### Fixed
- Depuración masiva de litologías duplicadas o inválidas.

---

*(Las versiones anteriores continúan en el documento VERSIONES.md)*

