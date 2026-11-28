"""Recortes y gradación de las fotos de v7-hoja-de-jugadas-walsh-1981 (../bielsa/grade.py). Ver CREDITOS.md.
Las fotos de photos/ llegan desde el sandbox de Higgsfield (Wikimedia Commons, ≤ 1600 px)."""
from PIL import Image, ImageFilter, ImageDraw
import sys, os; sys.path.insert(0, '../bielsa'); from grade import grade
from rembg import remove, new_session
S = new_session('u2net')
def blur(im, boxes, r=10):
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
    for b in boxes: d.rectangle(b, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(4))
    return Image.composite(im.filter(ImageFilter.GaussianBlur(r)), im, m)
# 1 · Walsh and tomey.jpg (Sjsualum, dominio público): solo Walsh (izquierda), pequeña (400×275) → ×3, recorte rembg
im = Image.open('photos/walsh.jpg').convert('RGB')
im = blur(im, [(134, 8, 162, 28)], 4)                  # logo de la gorra
im = im.crop((0, 0, 200, 275)).resize((600, 825), Image.LANCZOS)
cut = remove(im, session=S)
a = cut.getchannel('A'); ImageDraw.Draw(a).rectangle((560, 330, 600, 825), fill=0); cut.putalpha(a)   # restos de Tomey
cut.save('photos/walsh_cut.png')
grade('photos/walsh_cut.png', 'img/walsh_g.png', keep_blue=False)
# 2 · Candlestick Park (rulenumberone2, CC BY 2.0): encuadre del estadio con la ciudad; B/N
im = Image.open('photos/candle.jpg').convert('RGB')
im.crop((300, 150, 1220, 840)).save('photos/candle_crop.jpg', quality=92)
grade('photos/candle_crop.jpg', 'img/candle_g.jpg', keep_blue=False)
# 3 · Super Bowl XVI Ring (Cards84664, CC BY-SA 4.0): B/N
im = Image.open('photos/ring.jpg').convert('RGB')
im.crop((60, 40, 1060, 930)).save('photos/ring_crop.jpg', quality=92)
grade('photos/ring_crop.jpg', 'img/ring_g.jpg', keep_blue=False)
