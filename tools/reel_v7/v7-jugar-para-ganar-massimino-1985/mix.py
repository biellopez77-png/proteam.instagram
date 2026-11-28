"""Mezcla de v7-jugar-para-ganar-massimino-1985 (sandbox de Higgsfield, con los mp3 de Epidemic Sound ya descargados).
Plantilla: tools/reel_v7/wooden/mix.py (vía v7-cinco-a-la-vez-grinnell-1993). python3 mix.py voz11.mp3 outro2.wav out.wav
La voz es la toma de ElevenLabs a 1,06× (atempo, 21,84 s); words.js sale de esa versión.
El cierre (outro2) entra a los 23,1 s: «jugar» acaba a 21,52 s, quieto ~1,1 s, fundido a negro de 0,5 s (22,6–23,1)."""
import sys, subprocess, numpy as np
SR = 48000; XF = 23.1; DUR = XF + 4.0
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
# música: Epidemic «Musical, Loop, Soft Piano, Strings, Calm, Intro, Logo» 01 → 02 → 03, encadenadas con fundidos de 1,4 s (sin cortes)
M = [ld(f) for f in ('m1.mp3', 'm2.mp3', 'm3.mp3')]; at = 0.0
for k, m in enumerate(M):
    put(mus, cut(m, fi=(.8 if k == 0 else 1.4), fo=1.4, norm=False), at); at += len(m) / SR - 1.4
t = np.arange(N) / SR
env = np.ones(N)
env *= 1 + 0.3 * np.clip((t - 21.6) / .5, 0, 1) * np.clip((23.0 - t) / .5, 0, 1)    # sostiene el remate
env *= np.interp(t, [0, XF - .5, XF + 1.5, DUR], [1, 1, .45, .3])                   # baja bajo el cierre
mus *= env[:, None]
# efectos reales, bajos (Epidemic Sound)
WH, MK, ST, PA, CK, NE, CO = [ld(f) for f in ('whoosh.mp3', 'marker.mp3', 'stamp.mp3', 'paper.mp3', 'click.mp3', 'net.mp3', 'counter.mp3')]
for f in (3.0, 8.6, 14.2, 16.95, 18.9): put(sfx, cut(WH, fi=.05, fo=.4), f - .1, .08)   # viajes
put(sfx, cut(ST), 0.90, .14)                                            # sello «N.º 1»
put(sfx, cut(MK, off=.1, dur=.85, fo=.25), 2.0, .07)                    # seis balones tachados
put(sfx, cut(PA), 3.35, .10)                                            # postal de Rupp Arena
put(sfx, cut(PA), 8.05, .08)                                            # camiseta de Georgetown
put(sfx, cut(PA), 8.95, .09)                                            # Massimino
put(sfx, cut(PA), 9.85, .07)                                            # ficha de prensa
put(sfx, cut(PA), 11.20, .07)                                           # pizarra
put(sfx, cut(MK, off=2.0, dur=.7, fo=.25), 12.62, .08)                  # «GANAR»
put(sfx, cut(MK, off=3.5, dur=.6, fo=.2), 13.70, .07)                   # «NO PERDER»
put(sfx, cut(MK, off=5.0, dur=.4, fo=.15), 14.18, .08)                  # tachado
put(sfx, cut(CK), 15.06, .12)                                           # reloj: 1.ª → 2.ª
put(sfx, cut(NE, fo=.5), 16.20, .06)                                    # red y rebote en el aro
put(sfx, cut(PA), 17.20, .08)                                           # marcador
put(sfx, cut(CO, dur=.8, fo=.3), 17.60, .06)                            # placas a 66
put(sfx, cut(CO, off=1.0, dur=.8, fo=.3), 18.38, .06)                   # placas a 64
put(sfx, cut(PA), 19.25, .07)                                           # tarjeta del remate
# voz y cierre (outro2.mp4 trae su voz: «¿Te ha servido? Dale like…»)
put(vox, np.repeat(ld(sys.argv[1], 1), 2, 1), 0.0)
o2 = ld(sys.argv[2]); o2 *= 10 ** ((-20 - 20 * np.log10(np.sqrt((o2 ** 2).mean()) + 1e-12)) / 20)   # el cierre, a la sonoridad de la voz
put(out, o2, XF)
put(out, cut(ld('sting.mp3'), dur=4.0, fi=.05, fo=1.2), XF, .22)
e = np.abs(vox[:, 0]); hop = 480; en = np.array([e[i:i + hop].max() for i in range(0, N, hop)])
en = np.minimum(1, en / (np.percentile(en[en > 0], 90) + 1e-9)); sm = np.zeros_like(en)
for i in range(1, len(en)): a = .45 if en[i] > sm[i - 1] else .05; sm[i] = sm[i - 1] + a * (en[i] - sm[i - 1])
duck = np.interp(np.arange(N), np.arange(len(sm)) * hop, 1 - .42 * sm)[:, None]
R = lambda x: 20 * np.log10(np.sqrt((x[:int(22 * SR)] ** 2).mean()) + 1e-12)
vg = 10 ** ((-19 - R(vox)) / 20); vox *= vg
mus *= 10 ** ((-31 - R(mus)) / 20)
mix = vox + mus * duck + sfx * vg + out
mix /= max(1, np.abs(mix).max() / .9)
print('voz %.1f  música %.1f  sfx %.1f  pico %.2f' % (R(vox), R(mus * duck), R(sfx * vg), np.abs(mix).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[3]], input=mix.astype(np.float32).tobytes(), check=True)
