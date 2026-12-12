import json
import os
import tempfile
import unittest

from detect_parking import process_image, VEHICLE_CLASSES


class TestDetectParking(unittest.TestCase):
    """Valida que el prototipo de detección corre con un comando y devuelve salida válida."""

    def setUp(self):
        self.test_image = os.path.join(os.path.dirname(__file__), '..', 'test_image.jpg')
        self.tmpdir = tempfile.mkdtemp()
        self.output = os.path.join(self.tmpdir, 'output.jpg')
        self.json_out = os.path.join(self.tmpdir, 'detecciones.json')

    def test_process_image_genera_output_y_json_valido(self):
        result = process_image(
            self.test_image,
            self.output,
            json_out_path=self.json_out,
            display=False,
        )

        # La imagen de salida debe existir
        self.assertTrue(os.path.isfile(self.output), 'No se generó la imagen de salida')

        # El JSON debe tener la estructura esperada
        self.assertTrue(os.path.isfile(self.json_out), 'No se generó el JSON de salida')
        with open(self.json_out, encoding='utf-8') as f:
            data = json.load(f)
        self.assertIn('video', data)
        self.assertIn('frames', data)
        self.assertEqual(len(data['frames']), 1)
        self.assertEqual(data['frames'][0]['frame'], 0)
        self.assertIsInstance(data['frames'][0]['vehiculos'], list)

        # El resultado retornado debe tener claves esperadas
        self.assertIn('occupied', result)
        self.assertIn('vehiculos', result)
        self.assertIsInstance(result['vehiculos'], list)

    def test_vehicle_classes_tiene_clases_relevantes(self):
        """Las clases de vehículo deben incluir las relevantes para estacionamiento."""
        for cls_id, nombre in VEHICLE_CLASSES.items():
            self.assertIsInstance(cls_id, int)
            self.assertIsInstance(nombre, str)
        self.assertIn(2, VEHICLE_CLASSES)   # car
        self.assertIn(7, VEHICLE_CLASSES)   # truck


if __name__ == '__main__':
    unittest.main()
