"""Encuadres y gradación de las fotos de v7-caja-y-uno-nurse-2019 (../bielsa/grade.py).
Fotos enmarcadas (sin recorte rembg): pabellón sin Curry ni logos de la NBA; Nurse sin el logo de la sudadera; VanVleet sin el rival de la izquierda."""
from PIL import Image
import sys; sys.path.insert(0, '../bielsa'); from grade import grade
def crop(src, box, dst): Image.open(src).convert('RGB').crop(box).save(dst, quality=92)
crop('photos/arena.jpg', (0, 0, 900, 990), 'photos/arena_crop.jpg')        # 1 · 2.º partido, Toronto (Chensiyuan, 2019)
grade('photos/arena_crop.jpg', 'img/arena_g.jpg', keep_blue=False)
crop('photos/nurse.jpg', (360, 90, 1200, 740), 'photos/nurse_crop.jpg')     # 2 · Nick Nurse en el desfile (Nickbarden, 2019)
grade('photos/nurse_crop.jpg', 'img/nurse_g.jpg', keep_blue=True)
crop('photos/vanvleet.jpg', (40, 0, 1000, 900), 'photos/vanvleet_crop.jpg') # 3 · Fred VanVleet (Keith Allison, 2018)
grade('photos/vanvleet_crop.jpg', 'img/vanvleet_g.jpg', keep_blue=False)
