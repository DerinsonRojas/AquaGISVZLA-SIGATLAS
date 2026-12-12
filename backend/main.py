from fastapi import FastAPI
from crud import obtener_pozos
from geojson import pozos_to_geojson
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173",
                   "http://127.0.0.1:5173",
                    "https://derinsonrojas.github.io"], 
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {
        "sistema": "Aquagis Backend",
        "estado": "Operativo",
        "documentacion_interactiva": "/docs",
        "recursos": {
            "pozos_geojson": "/pozos"
        }
    }

@app.get("/pozos")
def get_pozos():
    data = obtener_pozos()
    return pozos_to_geojson(data)

@app.get("/estados")
def obtener_estados():
    query = """
    SELECT jsonb_build_object(
        'type', 'FeatureCollection',
        'features', COALESCE(jsonb_agg(feature), '[]'::jsonb)
    )
    FROM (
        SELECT jsonb_build_object(
            'type', 'Feature',
            'geometry', ST_AsGeoJSON(
                ST_SimplifyPreserveTopology(
                    ST_MakeValid(ST_Transform(geom, 4326)),
                    0.005
                )
            )::jsonb,
            'properties', jsonb_build_object(
                'entidad', entidad,
                'cod_ent', cod_ent,
                'ent_fdral', ent_fdral,
                'cap_ent', cap_ent
            )
        ) AS feature
        FROM public.estados_venezuela
        WHERE geom IS NOT NULL
    ) features;
    """
   