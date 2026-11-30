# parking-cordoba — Especificación técnica, modelo de negocio y piloto

Sistema de estacionamiento en tiempo real para Córdoba (Argentina) con visión por computadora.

---

## 1. Especificación técnica

### Stack
- **Detección**: Python + OpenCV + YOLOv8n (ultralytics). Clases de vehículo COCO: car (2), motorcycle (3), bus (5), truck (7).
- **Entrada**: archivo de imagen o video (`--input`). Salida: video/imagen anotada + JSON con bboxes y confianza por frame.
- **Comando**: `python detect_parking.py --input <archivo> --output <salida> [--json-out <archivo>] [--no-display]`
- **Dependencias**: `ultralytics`, `opencv-python`, `numpy` (ver `requirements.txt`).
- **Modelo**: `yolov8n.pt` (nano, descarga automática en primera ejecución). ~6 MB, apto para CPU en laptops y edge devices baratos.

### Arquitectura (v1)
```
detect_parking.py  →  OpenCV lee frame  →  YOLOv8n detecta vehículos  →  anota bboxes  →  salida video/imagen + JSON
```

### Alcance del prototipo actual
- Detección de vehículos en imagen o video local.
- Anotado visual (bounding box rojo) y export JSON estructurado.
- Modo headless (`--no-display`) para servidores sin pantalla.

### API REST (v2) — ya implementada
`api.py` expone dos endpoints con FastAPI/uvicorn:

- `GET /health` → health check (`{"status": "ok", "service": "parking-cordoba"}`)
- `POST /detect` → recibe archivo de imagen (multipart/form-data) y devuelve:
  ```json
  {
    "ocupados": 0,
    "total_vehiculos": 0,
    "vehiculos": [
      {"clase": "car", "confianza": 0.92, "bbox": [x1, y1, x2, y2]}
    ]
  }
  ```
- Correr: `uvicorn api:app --host 0.0.0.0 --port 8000`
- Dependencias nuevas: `fastapi`, `uvicorn`, `python-multipart`.

### Próximos pasos técnicos (v3+)
- Integración con cámaras IP / RTSP en tiempo real (`--input rtsp://...` ya soportado).
- Mapa de calor de ocupación por zona de Córdoba.
- Endpoint de disponibilidad en tiempo real para app móvil.

---

## 2. Modelo de negocio

### Problema
Las apps de estacionamiento en Córdoba (SEMM, ParkCordoba, EasyPark, ParqAR, CórdobaParking) muestran datos desactualizados, no tienen detección real en tiempo real, fallan en eventos masivos y ofrecen soporte limitado. Los conductores dan vueltas buscando plaza y el municipio carece de datos precisos de ocupación.

### Solución
Detección de plazas libres en tiempo real con visión por computadora, más barata que sensores físicos (solo cámaras existentes + software).

### Clientes objetivo
1. **Municipalidad de Córdoba / SEMM**: datos de ocupación para optimizar el estacionamiento medido.
2. **Shopping centers y parkings privados**: gestión de plazas y reducción de tiempos de búsqueda.
3. **Municipios de otras ciudades argentinas**: escalabilidad del modelo.

### Flujos de ingresos
- Licencia de software por cámara/mes (B2B y B2G).
- Setup e instalación inicial.
- Acceso a API de datos de tráfico y ocupación (data as a service).
- App móvil con reserva anticipada (comisión por reserva).

### Ventaja competitiva
Detección real basada en cámaras (no en reportes manuales ni estimaciones), bajo costo de despliegue y arquitectura lista para escalar a varias ciudades.

---

## 3. Piloto en Córdoba

### Objetivo
Validar la detección de plazas libres con cámaras reales en una zona de alta rotación y medir precisión vs. conteo manual.

### Zona piloto
Centro de Córdoba (área de estacionamiento medido SEMM), 2-3 calles con cámaras existentes o instalables.

### Cronograma (8 semanas)
| Semana | Hito |
|--------|------|
| 1 | Levantamiento de requisitos y selección de cámaras |
| 2 | Instalación/configuración de cámaras y servidor edge |
| 3 | Ejecución del prototipo `detect_parking.py` sobre video de prueba |
| 4 | Ajuste de umbrales de confianza y zonas de interés (ROI) |
| 5 | Comparación detección vs. conteo manual (métrica de precisión) |
| 6 | Informe de resultados y ajuste del modelo |
| 7 | Presentación a SEMM / stakeholders |
| 8 | Decisión de escalar o pivotar |

### Métricas de éxito
- Precisión de detección de vehículos > 90%.
- Latencia < 200 ms por frame en CPU.
- Al menos 1 zona piloto operativa con datos en tiempo real.

---

## 4. Cómo correr el prototipo

```bash
# Instalar dependencias
pip install -r requirements.txt

# Detectar en una imagen
python detect_parking.py --input foto_estacionamiento.jpg --output resultado.jpg --json-out detecciones.json --no-display

# Detectar en un video
python detect_parking.py --input video_estacionamiento.mp4 --output resultado.mp4 --json-out detecciones.json --no-display
```

Salida JSON: lista de frames con bboxes, clase y confianza de cada vehículo detectado.

---

*Documento maestro de parking-cordoba. Mantener actualizado a medida que avance el proyecto.*