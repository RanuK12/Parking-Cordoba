# HANDOFF — parking-cordoba

## Estado del proyecto
Sistema de estacionamiento en tiempo real para Córdoba con visión por computadora (YOLOv8). Repo en `RanuK12/parking-cordoba`, branch `main`.

## Qué existe hoy
- `detect_parking.py` — prototipo de detección. Procesa una imagen o video, detecta vehículos (clases COCO: car, motorcycle, bus, truck) con YOLOv8n y devuelve bboxes ocupados + JSON opcional.
- `api.py` — API FastAPI (pendiente de revisar endpoints).
- `requirements.txt` — ultralytics, opencv-python, numpy, fastapi, uvicorn, python-multipart.
- `SPEC.md` — documento maestro: spec técnica + negocio + piloto.
- `README.md` — instrucciones básicas de uso del script.

## Cómo correr el prototipo (1 comando)
```bash
pip install -r requirements.txt
python detect_parking.py --input <imagen_o_video> --output output.mp4 --json-out detecciones.json --no-display
```
`--no-display` para modo headless (sin ventana). El modelo `yolov8n.pt` se descarga solo la primera vez.

## Qué falta (próximos pasos)
1. Revisar y documentar endpoints de `api.py`.
2. Agregar tests unitarios a `detect_parking.py` (hoy no hay tests).
3. Conectar la API al prototipo de detección (endpoints /detect para imagen y video).
4. Piloto real en Córdoba: video de referencia de una calle/estacionamiento y métrica de ocupación.

## Notas
- No hay tests aún. Cualquier cambio en `detect_parking.py` debe ir acompañado de test.
- El modelo YOLO pesa ~6 MB y se baja automáticamente de Ultralytics.