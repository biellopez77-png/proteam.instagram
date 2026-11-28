# Fotos de v7-cuarto-de-video-spoelstra: encuadre y gradación (tools/reel_v7/bielsa/grade.py)
# raw1/raw3 vienen de Commons (Special:FilePath) descargadas en el sandbox de Higgsfield; raw3 reducida a 1200 px de ancho allí.
# Riley (img/p2_cut_g.png) se reutiliza tal cual de v7-uno-por-ciento-riley (mismo archivo de Commons, mismo recorte).
from PIL import Image
import sys; sys.path.insert(0,'../bielsa'); from grade import grade
# 1 · Erik Spoelstra, 04/04/2009 (Keith Allison, derivada de Lpdrew; CC BY-SA 2.0): ficha de prensa
Image.open('photos/raw1.jpg').convert('RGB').crop((0,0,658,860)).save('photos/p1.jpg',quality=94)
# 3 · Playoffs, 20/05/2012 (Marta Sand, CC BY 2.0): Spoelstra de pie en la banda, encuadrado sobre él
Image.open('photos/raw3.jpg').convert('RGB').crop((90,0,1050,1040)).save('photos/p3.jpg',quality=92)
for k in (1,3): grade(f'photos/p{k}.jpg',f'img/p{k}_g.jpg')
# El traje oscuro daba manchas azules: Spoelstra en B/N; en la foto 3 el azul solo en las letras de la pista, sin tocar su figura
import cv2, numpy as np
grade('photos/p1.jpg','img/p1_g.jpg',keep_blue=False)
grade('photos/p3.jpg','photos/p3_bn.jpg',keep_blue=False)
A=cv2.imread('img/p3_g.jpg').astype(np.float32); B=cv2.imread('photos/p3_bn.jpg').astype(np.float32); h,w=A.shape[:2]
m=np.zeros((h,w),np.float32); m[int(.53*h):int(.80*h),:]=1; m[:,int(.18*w):int(.45*w)]=0; m=cv2.GaussianBlur(m,(0,0),12)[...,None]
cv2.imwrite('img/p3_g.jpg',(A*m+B*(1-m)).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
