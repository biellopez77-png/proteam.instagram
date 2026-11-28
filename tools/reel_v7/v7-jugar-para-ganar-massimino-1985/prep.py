import sys; sys.path.insert(0,'../bielsa')
from grade import grade
from PIL import Image
from rembg import remove, new_session
s=new_session('isnet-general-use')
# Massimino (2009): recorte rembg sobre el encuadre del busto (sin el fondo del pabellón)
m=Image.open('photos/mass.jpg').convert('RGB').crop((0,0,420,733))
out=remove(m,session=s,alpha_matting=True); out.crop(out.getbbox()).save('photos/mass_cut.png')
# camiseta de Georgetown (Hall of Fame): encuadre solo de la camiseta, enmarcada
Image.open('photos/jersey.jpg').convert('RGB').crop((190,20,1110,1250)).save('photos/jersey_c.jpg',quality=92)
# Rupp Arena por fuera: encuadre del rótulo y la fachada
Image.open('photos/rupp.jpg').convert('RGB').crop((0,150,1150,1100)).save('photos/rupp_c.jpg',quality=92)
grade('photos/mass_cut.png','img/mass_g.png')
grade('photos/jersey_c.jpg','img/jersey_g.png')
grade('photos/rupp_c.jpg','img/rupp_g.png')
import os

# marcador de 2016: logotipos «UK» de la universidad difuminados (no es un marcador de 1985: se rotula «recreación» encima)
from PIL import ImageFilter
sc=Image.open('photos/score.jpg').convert('RGB')
for b in [(340,50,430,150),(65,135,125,215),(380,245,455,325),(440,50,520,155),(720,180,785,270)]:
    r=sc.crop(b).filter(ImageFilter.GaussianBlur(14)); sc.paste(r,b)
sc.save('photos/score_b.jpg',quality=92); grade('photos/score_b.jpg','img/score_g.png')
