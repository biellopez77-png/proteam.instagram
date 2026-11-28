"""Preparación de fotos (v7-capitan-cada-partido-tite). python3 cut.py
Fotos bajadas de Wikimedia Commons en el sandbox de Higgsfield (Commons no descarga desde nuestro contenedor), reducidas y traídas por image_paths:
- Tite_2016.jpg → photos/tite.jpg (1083×1600)
- 2018_Russia_vs._Brazil_-_João_Miranda_de_Souza_Filho.jpg → photos/miranda.jpg (recorte 780×1100 de la versión de 1600 px)
- Alisson_in_2018.jpg → photos/alisson.jpg (599×800, original)
- 20180610_..._Gruppenfoto_Brasilien_850_0016.jpg → photos/grupo.jpg (1600 px)
Recorte con rembg (u2net_human_seg) y grado B/N con el azul (../bielsa/grade.py). Escudos de la CBF difuminados (sin escudos)."""
import sys; sys.path.insert(0, '../bielsa'); from grade import grade
from PIL import Image, ImageFilter
from rembg import remove, new_session
S = new_session('u2net_human_seg')
def blur(im, box, r=10):
    x0, y0, x1, y1 = box; im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(r)), (x0, y0))
# Tite (Quito, 2016): de cintura para arriba
t = Image.open('photos/tite.jpg').convert('RGB').crop((40, 0, 1083, 1250))
remove(t, session=S).save('photos/tite_cut.png'); grade('photos/tite_cut.png', 'img/tite_g.png')
# Miranda (Moscú, 2018): escudo y «BRASIL» del pecho difuminados
m = Image.open('photos/miranda.jpg').convert('RGB'); blur(m, (395, 345, 480, 450), 12)
m = m.crop((30, 30, 780, 930)); remove(m, session=S).save('photos/miranda_cut.png'); grade('photos/miranda_cut.png', 'img/miranda_g.png')
# Alisson (Viena, 2018): sin el escudo del pie de la foto
a = Image.open('photos/alisson.jpg').convert('RGB').crop((0, 0, 599, 745))
remove(a, session=S).save('photos/alisson_cut.png'); grade('photos/alisson_cut.png', 'img/alisson_g.png')
# Foto de grupo (Viena, 2018), enmarcada: banderín y escudos de las camisetas difuminados
g = Image.open('photos/grupo.jpg').convert('RGB')
blur(g, (1120, 680, 1265, 860), 14)
for x, y in [(268, 462), (645, 352), (898, 322), (1157, 352), (1388, 333), (500, 487), (770, 478), (1018, 515), (1243, 520), (1468, 557), (288, 676), (335, 688), (850, 690), (1310, 720)]:
    blur(g, (x - 26, y - 30, x + 26, y + 30), 9)
g.crop((0, 120, 1600, 1067)).save('photos/grupo_crop.jpg', quality=94); grade('photos/grupo_crop.jpg', 'img/grupo_g.jpg')
