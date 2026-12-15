"""Tests del prototipo de detección de estacionamiento.

Cubren el contrato real de detect_parking_spaces: devuelve una tupla
(occupied, detections). Se monkeypatchea el modelo YOLO para no depender
del archivo yolov8n.pt en los tests.
"""
import numpy as np
import pytest

import detect_parking


class _FakeBox:
    def __init__(self, cls, conf, xyxy):
        self.cls = np.array([float(cls)])
        self.conf = np.array([float(conf)])
        self.xyxy = [np.array(xyxy, dtype=float)]


class _FakeResult:
    def __init__(self, boxes):
        self.boxes = boxes


class _FakeModel:
    def __init__(self, detections_per_frame):
        self.detections_per_frame = list(detections_per_frame)
        self.names = {2: "car", 3: "motorcycle", 5: "bus", 7: "truck"}

    def __call__(self, frame, verbose=False):
        return [_FakeResult(self.detections_per_frame.pop(0))]


def test_detect_parking_spaces_devuelve_tupla_occupied_y_detections(monkeypatch):
    """Contrato: devuelve (occupied, detections). occupied = bboxes de vehículos;
    detections = dicts con clase, confidence, bbox para todas las detecciones."""
    frame = np.zeros((100, 100, 3), dtype=np.uint8)
    detections = [
        _FakeBox(cls=2, conf=0.9, xyxy=[10, 20, 90, 80]),
        _FakeBox(cls=3, conf=0.7, xyxy=[30, 40, 60, 70]),
    ]
    monkeypatch.setattr(detect_parking, "model", _FakeModel([detections]))

    occupied, detections_out = detect_parking.detect_parking_spaces(frame)

    assert isinstance(occupied, list)
    assert isinstance(detections_out, list)
    assert occupied == [(10, 20, 90, 80), (30, 40, 60, 70)]
    assert detections_out == [
        {"clase": "car", "confidence": 0.9, "bbox": [10, 20, 90, 80]},
        {"clase": "motorcycle", "confidence": 0.7, "bbox": [30, 40, 60, 70]},
    ]


def test_detect_parking_spaces_frame_sin_vehiculos_devuelve_listas_vacias(monkeypatch):
    """Edge-case: frame sin detecciones devuelve listas vacías, no falla."""
    frame = np.zeros((100, 100, 3), dtype=np.uint8)
    monkeypatch.setattr(detect_parking, "model", _FakeModel([[]]))

    occupied, detections_out = detect_parking.detect_parking_spaces(frame)

    assert occupied == []
    assert detections_out == []


def test_detect_parking_spaces_clase_no_vehiculo_va_en_detecciones_pero_no_en_occupied(
    monkeypatch,
):
    """Una persona (clase 0) aparece en detections pero no cuenta como ocupado."""
    frame = np.zeros((100, 100, 3), dtype=np.uint8)
    detections = [
        _FakeBox(cls=2, conf=0.9, xyxy=[10, 20, 90, 80]),  # car
        _FakeBox(cls=0, conf=0.9, xyxy=[10, 20, 90, 80]),  # person
    ]
    monkeypatch.setattr(detect_parking, "model", _FakeModel([detections]))

    occupied, detections_out = detect_parking.detect_parking_spaces(frame)

    assert occupied == [(10, 20, 90, 80)]
    assert len(detections_out) == 2
    assert detections_out[1]["clase"] == "0"
