"""Tests del prototipo de detección de estacionamiento (detect_parking.py).

Valida el contrato de detect_parking_spaces y el edge-case de imagen sin vehículos.
"""
import os
import sys
import cv2
import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from detect_parking import detect_parking_spaces, VEHICLE_CLASSES  # noqa: E402

TEST_IMAGE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "test_image.jpg")


def test_detect_parking_spaces_retorna_estructura_correcta():
    """Con un frame real, devuelve (occupied, detections) con la forma esperada."""
    assert os.path.isfile(TEST_IMAGE), f"No existe {TEST_IMAGE}"
    frame = cv2.imread(TEST_IMAGE)
    assert frame is not None, f"No se pudo leer {TEST_IMAGE}"

    occupied, detections = detect_parking_spaces(frame)

    assert isinstance(occupied, list)
    assert isinstance(detections, list)
    for det in detections:
        assert set(det.keys()) == {"clase", "confidence", "bbox"}
        assert isinstance(det["confidence"], float)
        assert 0.0 <= det["confidence"] <= 1.0
        assert len(det["bbox"]) == 4
        assert all(isinstance(v, int) for v in det["bbox"])
    for (x1, y1, x2, y2) in occupied:
        assert x2 > x1 and y2 > y1


def test_imagen_sin_vehiculos_devuelve_cero_ocupados():
    """Edge-case: frame negro sin vehículos → 0 espacios ocupados, sin excepción."""
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    occupied, detections = detect_parking_spaces(frame)
    assert occupied == []
    assert detections == []


def test_vehicle_classes_contiene_clases_relevantes():
    """El diccionario de clases de vehículo incluye las clases COCO de parking."""
    assert 2 in VEHICLE_CLASSES   # car
    assert 7 in VEHICLE_CLASSES   # truck
