"""Test end-to-end del prototipo de detección de estacionamiento.

Genera una imagen de prueba, ejecuta detect_parking.py y valida que la
salida JSON tenga la estructura esperada.

Uso: python3 tests/test_detect_end_to_end.py
"""
import json
import os
import subprocess
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEN_SCRIPT = os.path.join(REPO_ROOT, 'scripts', 'generar_imagen_prueba.py')
DETECT_SCRIPT = os.path.join(REPO_ROOT, 'detect_parking.py')
TEST_IMAGE = os.path.join(REPO_ROOT, 'test_image.jpg')
JSON_OUT = '/tmp/deteccion_test.json'
VIDEO_OUT = '/tmp/output_test.jpg'


def run(cmd, **kwargs):
    return subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True, **kwargs)


def main():
    # 1) Generar imagen de prueba
    print('Generando imagen de prueba...')
    r = run([sys.executable, GEN_SCRIPT])
    if r.returncode != 0:
        print(f'FALLO: generar_imagen_prueba.py falló: {r.stderr.strip()}')
        return 1
    if not os.path.isfile(TEST_IMAGE):
        print('FALLO: no se generó test_image.jpg')
        return 1

    # 2) Ejecutar detect_parking.py en modo headless
    print('Ejecutando detect_parking.py...')
    r = run([sys.executable, DETECT_SCRIPT, '--input', TEST_IMAGE,
             '--output', VIDEO_OUT, '--json-out', JSON_OUT, '--no-display'])
    if r.returncode != 0:
        print(f'FALLO: detect_parking.py falló: {r.stderr.strip()}')
        return 1
    if not os.path.isfile(JSON_OUT):
        print('FALLO: no se generó el JSON de salida')
        return 1

    # 3) Validar estructura del JSON
    with open(JSON_OUT, 'r', encoding='utf-8') as f:
        data = json.load(f)

    errores = []
    for clave in ('video', 'fps', 'frames'):
        if clave not in data:
            errores.append(f'falta clave "{clave}"')
    if not isinstance(data.get('fps'), (int, float)):
        errores.append('fps no es numérico')
    if not isinstance(data.get('frames'), list) or len(data['frames']) == 0:
        errores.append('frames no es una lista no vacía')
    else:
        frame0 = data['frames'][0]
        for clave in ('frame', 'vehiculos'):
            if clave not in frame0:
                errores.append(f'falta clave "{clave}" en frames[0]')
        for v in frame0.get('vehiculos', []):
            for clave in ('bbox', 'clase', 'confianza'):
                if clave not in v:
                    errores.append(f'vehículo falta clave "{clave}"')
            if 'bbox' in v and not (isinstance(v['bbox'], list) and len(v['bbox']) == 4):
                errores.append('bbox no es lista de 4 enteros')

    if errores:
        print('FALLO: JSON inválido:')
        for e in errores:
            print(f'  - {e}')
        return 1

    print(f'OK: detección end-to-end válida (video={data["video"]}, fps={data["fps"]}, '
          f'vehículos={len(frame0.get("vehiculos", []))})')
    return 0


if __name__ == '__main__':
    sys.exit(main())
