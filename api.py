"""API REST para detección de estacionamiento en tiempo real.

Recibe una imagen y devuelve los vehículos detectados con su bounding box,
clase y confianza, más el conteo de espacios ocupados.

Endpoints:
- GET  /health  -> health check
- POST /detect  -> recibe archivo de imagen, devuelve detecciones JSON

Correr:
    pip install -r requirements.txt
    uvicorn api:app --host 0.0.0.0 --port 8000
"""

import io
import sys
import os

# Agregar el directorio del proyecto al path para importar detect_parking
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import cv2
import numpy as np

from detect_parking import detect_parking_spaces, VEHICLE_CLASSES

app = FastAPI(title='parking-cordoba API', version='1.0.0')


@app.get('/health')
def health():
    return {'status': 'ok', 'service': 'parking-cordoba'}


@app.post('/detect')
async def detect(file: UploadFile = File(...)):
    """Detecta vehículos en una imagen subida.

    Recibe un archivo de imagen (jpg/png) y devuelve:
    - ocupados: cantidad de espacios de estacionamiento ocupados
    - vehiculos: lista con clase, confianza y bbox de cada vehículo
    """
    if not file.content_type or not file.content_type.startswith('image/'):
        raise HTTPException(status_code=400, detail='El archivo debe ser una imagen')

    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    if frame is None:
        raise HTTPException(status_code=400, detail='No se pudo decodificar la imagen')

    occupied, detections = detect_parking_spaces(frame)
    vehiculos = [d for d in detections if d['clase'] in VEHICLE_CLASSES.values()]

    return JSONResponse(content={
        'ocupados': len(occupied),
        'total_vehiculos': len(vehiculos),
        'vehiculos': [{
            'clase': d['clase'],
            'confianza': d['confidence'],
            'bbox': d['bbox'],
        } for d in vehiculos],
    })
