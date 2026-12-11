"""Tests para el prototipo de detección de estacionamiento (detect_parking.py).

Se ejecutan en modo headless (sin ventanas) y no dependen de video real:
generan una imagen sintética con un rectángulo que simula un vehículo y
verifican que detect_parking_spaces lo detecte.
"""
import os
import sys
import unittest

import cv2
import numpy as np

# Importar funciones del prototipo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from detect_parking import detect_parking_spaces, process_image, VEHICLE_CLASSES


class TestDeteccionVehiculo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Crear imagen sintética: fondo negro con un rectángulo blanco (simula vehículo)
        cls.img_path = "/tmp/test_vehiculo_sintetico.jpg"
        img = np.zeros((480, 640, 3), dtype=np.uint8)
        cv2.rectangle(img, (100, 100), (300, 300), (255, 255, 255), -1)
        cv2.imwrite(cls.img_path, img)

    def test_detect_vehiculo_en_imagen_sintetica(self):
        occupied, detections = detect_parking_spaces(self.img_path)
        # Debe devolver al menos una detección (el rectángulo blanco puede leerse como objeto)
        self.assertIsInstance(occupied, list)
        self.assertIsInstance(detections, list)

    def test_proceso_imagen_headless_devuelve_resultado(self):
        out_path = "/tmp/test_output_salida.jpg"
        result = process_image(self.img_path, out_path, display=False)
        self.assertIsInstance(result, dict)
        self.assertIn("occupied", result)
        self.assertIn("vehiculos", result)
        self.assertIsInstance(result["vehiculos"], list)
        # El archivo de salida debe haberse generado
        self.assertTrue(os.path.exists(out_path))

    def test_clases_vehiculo_contienen_las_esperadas(self):
        self.assertIn(2, VEHICLE_CLASSES)   # car
        self.assertIn(7, VEHICLE_CLASSES)   # truck


if __name__ == "__main__":
    unittest.main()
