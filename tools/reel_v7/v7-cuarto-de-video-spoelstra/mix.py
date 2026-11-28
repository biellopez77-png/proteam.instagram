"""Mezcla v7 · El cuarto de vídeo (Erik Spoelstra, Miami Heat) (se ejecuta en el sandbox de Higgsfield, donde están los mp3 de Epidemic Sound).
Música real (Epidemic: «Musical, Loop, Jazz, Soft, Piano», encadenada consigo misma con fundidos de 1,4 s; distinta de la del último v7,
«Calm Piano, Dreamy, Intro») + SFX reales bajos + voz (ElevenLabs, Mateo). Base: tools/reel_v7/wooden/mix.py y v7-uno-por-ciento-riley/mix.py.
La voz llega ya abierta (voz_open.wav): 0,3 s en 3,62; 0,4 s en 11,35; 0,5 s en 13,19; 0,25 s en 19,02 y 0,4 s en 22,22 (pausas de los viajes).
En el cierre (desde 27,1 s, fundido a negro de 0,5 s) se suma el audio de tools/reel_v6/outro/outro2.mp4 y «Musical, Loop, Logo, Calm, Piano 01» bajo (0,22);
la música de la historia va bajando.
python3 mix.py voz_open.wav outro2.mp4 out.wav   (necesita words.json)"""
import sys, json, subprocess, numpy as np
SR = 48000; OUT = 27.1; DUR = OUT + 4.0   # la voz acaba en 26,42 s; remate quieto hasta 27,1 y cierre de 4 s
FLY = [3.06, 11.2, 13.6, 19.66, 23.18]
W = json.load(open('words.json')); T = lambda k: W[k][1]; E = lambda k: W[k][2]
def ld(f, ch=2):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, ch).copy()
N = int(DUR * SR); mus = np.zeros((N, 2)); sfx = np.zeros((N, 2)); vox = np.zeros((N, 2)); outro = np.zeros((N, 2))
def put(buf, x, at, g=1.0, off=0.0, dur=None, fi=0.0, fo=0.0):
    x = x[int(off * SR):]; x = x[:int(dur * SR)] if dur else x; x = x.copy()
    if fi: n = min(len(x), int(fi * SR)); x[:n] *= np.linspace(0, 1, n)[:, None]
    if fo: n = min(len(x), int(fo * SR)); x[-n:] *= np.linspace(1, 0, n)[:, None]
    i = int(max(0, at) * SR); j = min(N, i + len(x))
    if i < N: buf[i:j] += g * x[:j - i]
pk = lambda x: x / (np.abs(x).max() + 1e-9)
def on(x):   # quita el silencio inicial: el golpe cae justo en su tiempo
    i = int(np.argmax(np.abs(x).max(1) > .08 * np.abs(x).max())); return x[max(0, i - 240):]
M = ld('mus.mp3'); LM = len(M) / SR   # 14,9 s
at = 0.0; k = 0
while at < DUR:
    put(mus, M, at, 1.0, fi=0 if k == 0 else 1.4, fo=1.4); at += LM - 1.4; k += 1
tt = np.arange(N) / SR; env = np.ones(N)
env *= 1 + .3 * np.clip((tt - (T(54) - .3)) / .4, 0, 1)                 # sube un poco con el remate
env *= np.clip(1 - (tt - OUT) / 2.6, 0, 1) * .85 + .15 * np.clip(1 - (tt - OUT) / 3.8, 0, 1)   # y baja bajo el cierre
mus *= env[:, None]
WH = pk(ld('whoosh.mp3')); SL = pk(on(ld('slide.mp3'))); SH = pk(on(ld('shutter.mp3'))); ST = pk(on(ld('stamp.mp3')))
CRT = pk(ld('crt.mp3')); VCR = pk(ld('vcr.mp3')); CA = pk(on(ld('case.mp3'))); CK = pk(on(ld('clink.mp3')))
MK = pk(ld('marker.mp3')); TK = pk(on(ld('tick.mp3'))[:int(.2 * SR)])
for f in FLY: put(sfx, WH, f - .3, .07, dur=1.4, fi=.05, fo=.4)    # aire en cada viaje
put(sfx, CRT, 0.0, .07, off=1.62, dur=1.6, fo=.8)                   # el monitor de tubo se enciende (primer fotograma)
put(sfx, SH, T(11) - .55, .06, dur=1.0, fo=.3)                      # Spoelstra en ficha
put(sfx, SL, T(17) - .05, .04)                                      # tarjeta «E. SPOELSTRA · VÍDEO»
put(sfx, SL, T(22) - .3, .05)                                       # portada de Riley
put(sfx, SL, T(24), .035)                                           # tarjeta «¿NOMBRE?»
put(sfx, MK, T(25), .06, off=.85, dur=.5, fo=.15)                   # la línea en blanco
for i in range(3): put(sfx, CA, T(27) + .25 + i * .42, .05)         # cintas que se apilan
put(sfx, VCR, T(29) - .1, .09, dur=2.0, fo=.4)                      # la cinta entra en el reproductor
put(sfx, SL, T(31) - .1, .035)                                      # contador del año
for i in range(4): put(sfx, TK, T(31) + .05 + i * .22, .035)        # 1995 → 2008
put(sfx, MK, T(43), .07, off=.85, dur=.9, fo=.25)                   # la línea del cuarto de vídeo a la silla
put(sfx, ST, T(48) + .08, .06)                                      # VÍDEO → ENTRENADOR
put(sfx, SH, T(49) - .55, .06, dur=1.0, fo=.3)                      # foto de los playoffs de 2012
put(sfx, CK, T(51) - .05, .05, dur=.6, fo=.2)                       # anillo 2012
put(sfx, CK, T(53) - .05, .05, dur=.6, fo=.2)                       # anillo 2013
put(vox, np.repeat(ld(sys.argv[1], 1), 2, 1), 0.0)
O2 = ld(sys.argv[2]); og = 10 ** ((-19 - 20 * np.log10(np.sqrt((O2[:, 0] ** 2).mean()) + 1e-12)) / 20)   # el cierre al nivel de la voz
put(outro, O2 * og, OUT)                                            # «¿Te ha servido? Dale like y síguenos…»
e = np.abs(vox[:, 0]); hop = 480; ev = np.array([e[i:i + hop].max() for i in range(0, N, hop)])
ev = np.minimum(1, ev / (np.percentile(ev[ev > 0], 90) + 1e-9)); sm = np.zeros_like(ev)
for i in range(1, len(ev)): a = .45 if ev[i] > sm[i - 1] else .05; sm[i] = sm[i - 1] + a * (ev[i] - sm[i - 1])
duck = np.interp(np.arange(N), np.arange(len(sm)) * hop, 1 - .42 * sm)[:, None]
R = lambda x: 20 * np.log10(np.sqrt((x[:int(OUT * SR)] ** 2).mean()) + 1e-12)
vg = 10 ** ((-19 - R(vox)) / 20); vox *= vg
mg = 10 ** ((-31 - R(mus)) / 20); mus *= mg
put(outro, pk(ld('logo.mp3')), OUT, .22 * np.abs(O2 * og).max(), fo=1.0)   # sting de piano bajo (0,22 del pico del cierre)
mix = vox + mus * duck + sfx * vg + outro
mix /= max(1, np.abs(mix).max() / .9)
fo = int((DUR - .3) * SR); mix[fo:] *= np.linspace(1, 0, N - fo)[:, None]
print('voz %.1f  música %.1f  sfx %.1f  pico %.2f' % (R(vox), R(mus * duck), R(sfx * vg), np.abs(mix).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[3]], input=mix.astype(np.float32).tobytes(), check=True)
