from fastapi import FastAPI
from crud import obtener_pozos
from geojson import pozos_to_geojson
from fastapi.middleware.cors import CORSMiddleware
from db import get_connection
import json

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

import json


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
                    ST_MakeValid(geom),
                    0.005
                )
            )::jsonb,
            'properties', jsonb_build_object(
                'entidad', entidad,
                'estado_pozos', estado_pozos,
                'cod_ent', cod_ent,
                'ent_fdral', ent_fdral,
                'cap_ent', cap_ent
            )
        ) AS feature
        FROM public.estados_venezuela
        WHERE geom IS NOT NULL
    ) features;
    """
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(query)
            row = cur.fetchone()
    finally:
        conn.close()

    if not row or row[0] is None:
        return {"type": "FeatureCollection", "features": []}

    return json.loads(row[0]) if isinstance(row[0], str) else row[0]

   