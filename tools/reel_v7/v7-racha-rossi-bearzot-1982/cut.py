# Fotos de v7-racha-rossi-bearzot-1982: encuadre y gradación (tools/reel_v7/bielsa/grade.py)
# raw1..raw5 vienen de Commons (Special:FilePath) descargadas en el sandbox de Higgsfield; raw3 y raw5 reducidas allí a 1500 y 1400 px.
from PIL import Image
import sys; sys.path.insert(0,'../bielsa'); from grade import grade
C={1:(170,0,851,940),   # Paolo Rossi, junio de 1982 (El Gráfico): ficha de prensa
   2:(60,0,801,960),    # Enzo Bearzot, final de 1982 (Presidenza della Repubblica)
   3:(120,0,1130,891),  # Italia-Brasil, 5/7/1982 (El Gráfico): Rossi remata
   4:(0,0,614,433),     # final, 11/7/1982: Rossi marca el primero (El Gráfico)
   5:(560,0,1200,747)}  # final, 11/7/1982: Bearzot a hombros de sus jugadores (El Gráfico)
for k,box in C.items():
    Image.open(f'photos/raw{k}.jpg').convert('RGB').crop(box).save(f'photos/p{k}.jpg',quality=94)
    grade(f'photos/p{k}.jpg',f'img/p{k}_g.jpg')
