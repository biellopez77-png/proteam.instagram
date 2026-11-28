"""Recortes y gradación de las fotos de v7-devolver-el-gol-bielsa-2019 (../bielsa/grade.py). Ver CREDITOS.md.
Las fotos de photos/ llegan desde el sandbox de Higgsfield (Wikimedia Commons, ≤ 1600 px)."""
from PIL import Image, ImageFilter, ImageDraw
import sys; sys.path.insert(0, '../bielsa'); from grade import grade
from rembg import remove, new_session
S = new_session('u2net')
def blur(im, boxes, r=14):
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
    for b in boxes: d.rectangle(b, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(6))
    return Image.composite(im.filter(ImageFilter.GaussianBlur(r)), im, m)
# 1 · Marcelo Bielsa 2018 (cropped) (Newell's Old Boys, CC BY 3.0): recorte rembg
im = Image.open('photos/bielsa.jpg').convert('RGB')
import os
if not os.path.exists("photos/bielsa_cut.png"): remove(im, session=S).save("photos/bielsa_cut.png")
grade('photos/bielsa_cut.png', 'img/bielsa_g.png', keep_blue=False)
# 2 · Elland Road East Stand (Lufc83, CC BY-SA 4.0): publicidad y marcas difuminadas; B/N
im = Image.open('photos/elland.jpg').convert('RGB')
im = blur(im, [(0, 100, 748, 190), (1028, 120, 1600, 195), (0, 300, 160, 395), (1370, 315, 1600, 385),
               (650, 405, 1050, 505), (0, 470, 270, 492), (1480, 450, 1600, 476)], 16)
im.crop((60, 60, 1390, 830)).save('photos/elland_crop.jpg', quality=92)
grade('photos/elland_crop.jpg', 'img/elland_g.jpg', keep_blue=False)
# 3 · Albert Adomah (cropped) (Ben Sutherland, CC0): pequeña; escudo y patrocinador difuminados; recorte rembg
im = Image.open('photos/adomah.jpg').convert('RGB').resize((490, 1296), Image.LANCZOS)
im = blur(im, [(125, 225, 275, 395), (318, 285, 385, 365)], 9)
remove(im, session=S).save('photos/adomah_cut.png')
grade('photos/adomah_cut.png', 'img/adomah_g.png', keep_blue=False)
# 4 · Pontus Jansson (Malmö FF, 2023) (Jakob Persson, CC BY 2.0): enmarcada; patrocinadores y escudos difuminados;
#     Jansson nítido (máscara rembg) y el fondo y los compañeros difuminados
im = Image.open('photos/jansson.jpg').convert('RGB')
im = blur(im, [(430, 630, 600, 705), (400, 690, 470, 760), (310, 780, 400, 890), (380, 560, 420, 620)], 10)
im = im.crop((200, 20, 782, 880))
mask = remove(im, session=S, only_mask=True).filter(ImageFilter.GaussianBlur(3))
im = Image.composite(im, im.filter(ImageFilter.GaussianBlur(18)), mask)
im.save('photos/jansson_crop.jpg', quality=92)
grade('photos/jansson_crop.jpg', 'img/jansson_g.jpg', keep_blue=False)
