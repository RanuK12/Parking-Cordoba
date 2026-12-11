# Parking Córdoba

Sistema de estacionamiento en tiempo real para Córdoba con visión por computadora (YOLOv8 + OpenCV).

## Estado del proyecto

Prototipo funcional de detección de vehículos en imágenes y videos. Próximos pasos: API REST, app de piloto y despliegue.

## Requisitos

Python 3.10+ y las dependencias de `requirements.txt`:

```bash
pip install -r requirements.txt
```

Se necesita el modelo `yolov8n.pt` en la raíz del proyecto (se descarga solo la primera vez que se ejecuta).

## Uso del prototipo

Detección en una imagen o video (modo headless, sin ventanas):

```bash
python detect_parking.py --input ruta/a/imagen.jpg --output salida.jpg --json-out detecciones.json --no-display
```

Opciones:
- `--input` (requerido): ruta a imagen o video, o URL RTSP/HTTP de una cámara IP.
- `--output`: archivo de salida (imagen o video anotado).
- `--json-out`: guarda las detecciones en JSON.
- `--no-display`: modo headless (no abre ventanas de OpenCV).

## Ejecutar los tests

```bash
python -m unittest test_detect.py
```

Valida que el prototipo detecte vehículos en una imagen sintética y que el flujo de procesamiento de imagen funcione en modo headless.

## Estructura

- `detect_parking.py`: prototipo de detección (YOLOv8 + OpenCV).
- `api.py`: API REST con FastAPI (`GET /health`, `POST /detect`).
- `test_detect.py`: tests del prototipo.
- `requirements.txt`: dependencias.
