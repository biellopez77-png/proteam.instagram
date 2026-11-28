"""Mezcla de v7-recogepelotas-anfield-2019 (sandbox de Higgsfield, con los mp3 de Epidemic Sound ya descargados).
Plantilla: tools/reel_v7/wooden/mix.py (vía v7-jugar-para-ganar-massimino-1985). python3 mix.py voz108.mp3 outro2.wav out.wav
La voz es la toma de ElevenLabs a 1,08× (atempo, 24,79 s); words.js sale de esa versión.
El cierre (outro2) entra a los 26,1 s: «preparado» acaba a 24,56 s, quieto ~1 s, fundido a negro de 0,5 s (25,6–26,1)."""
import sys, subprocess, numpy as np
SR = 48000; XF = 26.1; DUR = XF + 4.0
def ld(f, ch=2):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, ch).copy()
N = int(DUR * SR); mus = np.zeros((N, 2)); sfx = np.zeros((N, 2)); vox = np.zeros((N, 2)); out = np.zeros((N, 2))
def cut(x, off=0, dur=None, fi=0.0, fo=0.0, norm=True):
    x = x[int(off * SR):]; x = (x[:int(dur * SR)] if dur else x).copy()
    if norm: x /= np.abs(x).max() + 1e-9
    if fi: n = min(len(x), int(fi * SR)); x[:n] *= np.linspace(0, 1, n)[:, None]
    if fo: n = min(len(x), int(fo * SR)); x[-n:] *= np.linspace(1, 0, n)[:, None]
    return x
def put(buf, x, at, g=1.0):
    i = int(at * SR); j = min(N, i + len(x))
    if i < N: buf[i:j] += g * x[:j - i]
# música: Epidemic «Musical, Loop, Orchestra, Piano, Choir, Sentimental» (una sola pista, sin cortes; empieza a los 1,6 s del archivo)
put(mus, cut(ld('music.mp3'), off=1.6, dur=DUR, fi=.8, fo=1.4, norm=False), 0.0)
t = np.arange(N) / SR
env = np.ones(N)
env *= 1 + 0.3 * np.clip((t - 24.6) / .5, 0, 1) * np.clip((25.9 - t) / .5, 0, 1)    # sube 1 s con el remate
env *= np.interp(t, [0, XF - .5, XF + 1.5, DUR], [1, 1, .45, .3])                   # baja bajo el cierre
mus *= env[:, None]
# efectos reales, bajos (Epidemic Sound)
WH, MK, PA, PC, SH, NO, BO, NE, CR = [ld(f) for f in ('whoosh.mp3', 'marker.mp3', 'paper.mp3', 'piece.mp3', 'shutter.mp3', 'note.mp3', 'bounce.mp3', 'net.mp3', 'crowd.mp3')]
for f in (3.75, 8.25, 12.3, 21.3): put(sfx, cut(WH, fi=.05, fo=.4), f - .1, .08)    # viajes
put(sfx, cut(WH, fi=.05, fo=.4), 11.45, .045)                           # respiración del «¿Por qué?»
put(sfx, cut(MK, off=1.6, dur=.6, fo=.2), 2.88, .08)                    # «14» a rotulador
put(sfx, cut(SH), 4.15, .10)                                            # estatua de Shankly
put(sfx, cut(PA), 4.20, .08)                                            # ficha ANFIELD
put(sfx, cut(PA), 6.55, .08)                                            # marcador de la ida
put(sfx, cut(MK, off=3.0, dur=.45, fo=.15), 8.05, .08)                  # tachado 3-0
put(sfx, cut(SH), 8.75, .10)                                            # Klopp
put(sfx, cut(PA), 8.95, .07)                                            # ficha ENTRENADOR
put(sfx, cut(NO, off=.0, dur=.6, fo=.2), 9.90, .10)                     # la nota se despliega
put(sfx, cut(MK, off=4.1, dur=.3, fo=.1), 12.0, .06)                    # «¿Por qué?»
put(sfx, cut(PC, dur=.4, fo=.1), 12.85, .07)                            # fichas en el campo
put(sfx, cut(PC, off=.85, dur=.5, fo=.2), 13.15, .06)                   # las blancas van al árbitro
put(sfx, cut(PC, off=2.15, dur=.5, fo=.2), 13.55, .05)
put(sfx, cut(BO, off=.1, dur=.4, fo=.15), 15.20, .12)                   # balón nuevo al instante
put(sfx, cut(BO, off=1.45, dur=.4, fo=.15), 17.40, .09)                 # saque en corto
put(sfx, cut(MK, off=5.0, dur=.5, fo=.2), 19.50, .07)                   # círculo a Origi
put(sfx, cut(NE), 20.85, .12)                                           # red
put(sfx, cut(CR, off=4.0, dur=1.8, fi=.2, fo=1.0), 20.80, .05)          # grada lejana, corta
put(sfx, cut(PA), 21.75, .07)                                           # tarjeta del remate
# voz y cierre (outro2.mp4 trae su voz: «¿Te ha servido? Dale like…»)
put(vox, np.repeat(ld(sys.argv[1], 1), 2, 1), 0.0)
o2 = ld(sys.argv[2]); o2 *= 10 ** ((-20 - 20 * np.log10(np.sqrt((o2 ** 2).mean()) + 1e-12)) / 20)   # el cierre, a la sonoridad de la voz
put(out, o2, XF)
put(out, cut(ld('sting.mp3'), dur=4.0, fi=.05, fo=1.2), XF, .22)
e = np.abs(vox[:, 0]); hop = 480; en = np.array([e[i:i + hop].max() for i in range(0, N, hop)])
en = np.minimum(1, en / (np.percentile(en[en > 0], 90) + 1e-9)); sm = np.zeros_like(en)
for i in range(1, len(en)): a = .45 if en[i] > sm[i - 1] else .05; sm[i] = sm[i - 1] + a * (en[i] - sm[i - 1])
duck = np.interp(np.arange(N), np.arange(len(sm)) * hop, 1 - .42 * sm)[:, None]
R = lambda x: 20 * np.log10(np.sqrt((x[:int(24.6 * SR)] ** 2).mean()) + 1e-12)
vg = 10 ** ((-19 - R(vox)) / 20); vox *= vg
mus *= 10 ** ((-31 - R(mus)) / 20)
mix = vox + mus * duck + sfx * vg + out
mix /= max(1, np.abs(mix).max() / .9)
print('voz %.1f  música %.1f  sfx %.1f  pico %.2f' % (R(vox), R(mus * duck), R(sfx * vg), np.abs(mix).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[3]], input=mix.astype(np.float32).tobytes(), check=True)
