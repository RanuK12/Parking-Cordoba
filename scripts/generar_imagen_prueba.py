"""Genera una imagen sintética de un estacionamiento para probar detect_parking.py.

Solo depende de OpenCV (ya en requirements.txt). Sirve para que el prototipo
corra con un solo comando sin necesidad de buscar una foto externa.
"""
import cv2
import numpy as np

IMG_W, IMG_H = 960, 540
IMG_PATH = "test_image.jpg"

img = np.ones((IMG_H, IMG_W, 3), dtype=np.uint8) * 240  # fondo gris claro (asfalto)

# Líneas de los espacios de estacionamiento (blanco)
cv2.rectangle(img, (50, 40), (200, 300), (255, 255, 255), 2)
cv2.rectangle(img, (220, 40), (370, 300), (255, 255, 255), 2)
cv2.rectangle(img, (390, 40), (540, 300), (255, 255, 255), 2)
cv2.rectangle(img, (560, 40), (710, 300), (255, 255, 255), 2)
cv2.rectangle(img, (730, 40), (880, 300), (255, 255, 255), 2)

# Autos ocupando algunos espacios (rojos, con forma de vehículo)
cv2.rectangle(img, (60, 60), (190, 280), (50, 50, 200), -1)   # auto 1 (ocupado)
cv2.rectangle(img, (230, 60), (360, 280), (50, 50, 200), -1)  # auto 2 (ocupado)
cv2.rectangle(img, (570, 60), (700, 280), (50, 50, 200), -1)  # auto 4 (ocupado)

# Ruedas simples para que YOLO las reconozca como auto
for (cx, cy) in [(90, 270), (160, 270), (260, 270), (330, 270), (600, 270), (670, 270)]:
    cv2.circle(img, (cx, cy), 12, (20, 20, 20), -1)

cv2.imwrite(IMG_PATH, img)
print(f"Imagen de prueba generada: {IMG_PATH} ({IMG_W}x{IMG_H})")
