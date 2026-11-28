"""Gradación de las fotos de v7-sin-tabla-belgica-sablon (../bielsa/grade.py). Los recortes se hicieron en el sandbox de Higgsfield:
niños (180,330)-(1800,974) sobre la versión de 1920 px; estadio (60,0)-(1860,560) sin el público ni las banderas del primer plano; Bélgica, entera."""
import sys; sys.path.insert(0, '../bielsa'); from grade import grade
grade('photos/ninos.jpg', 'img/ninos_g.jpg', keep_blue=True)
grade('photos/estadio.jpg', 'img/estadio_g.jpg', keep_blue=True)
grade('photos/belgica.jpg', 'img/belgica_g.jpg', keep_blue=False)
