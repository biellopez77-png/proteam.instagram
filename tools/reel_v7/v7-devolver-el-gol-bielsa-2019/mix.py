"""Mezcla v7 · Devolver el gol (Bielsa, Leeds–Aston Villa 2019) (se ejecuta en el sandbox de Higgsfield, donde están los mp3 de Epidemic Sound).
Música real (Epidemic: «Musical, Loop, Soft Piano, Strings, Calm, Intro, Logo 01», encadenada consigo misma con fundidos de 1,4 s)
+ SFX reales bajos + voz (ElevenLabs, Mateo). Base: ../v7-alero-base-nelson-pressey/mix.py.
La voz acaba en 24,90 s; remate quieto hasta 26,1 s; fundido a negro 26,1–26,6 s; outro2 (4 s, con su voz) desde 26,6 s;
la música sigue bajando bajo el cierre.
python3 mix.py voz.mp3 outro2.mp4 out.wav   (necesita words.json con los tiempos de wt.py)"""
import sys, json, subprocess, numpy as np
SR = 48000; OUT = 26.1; CL = 26.6; DUR = CL + 4.0
W = json.load(open('words.json')); T = lambda k: W[k][1]; E = lambda k: W[k][2]
FL = [3.6, 7.0, 12.45, 14.45, 19.2, 21.95]
def ld(f, ch=2):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, ch).copy()
N = int(DUR * SR); mus = np.zeros((N, 2)); sfx = np.zeros((N, 2)); vox = np.zeros((N, 2))
def put(buf, x, at, g=1.0, off=0.0, dur=None, fi=0.0, fo=0.0):
    x = x[int(off * SR):]; x = x[:int(dur * SR)] if dur else x; x = x.copy()
    if fi: n = min(len(x), int(fi * SR)); x[:n] *= np.linspace(0, 1, n)[:, None]
    if fo: n = min(len(x), int(fo * SR)); x[-n:] *= np.linspace(1, 0, n)[:, None]
    i = int(max(0, at) * SR); j = min(N, i + len(x))
    if i < N: buf[i:j] += g * x[:j - i]
pk = lambda x: x / (np.abs(x).max() + 1e-9)
def hits(x, th=.35, gap=.12):
    e = np.abs(x).max(1); m = e.max(); out = []; i = 0
    while i < len(e):
        if e[i] > th * m: out.append(max(0, i / SR - .01)); i += int(gap * SR)
        else: i += 1
    return out
M = ld('mus.mp3'); L = len(M) / SR; at = 0.0
while at < DUR:
    put(mus, M, at, 1.0, fi=(.3 if at == 0 else 1.4), fo=1.4); at += L - 1.4
tt = np.arange(N) / SR; env = np.ones(N)
env *= 1 + .2 * np.clip((tt - 12.5) / .5, 0, 1) * np.clip((14.9 - tt) / .6, 0, 1)              # re-hook: sube un poco
env *= 1 + .25 * np.clip((tt - 24.9) / .4, 0, 1) * np.clip((26.4 - tt) / .8, 0, 1)             # remate quieto: sube 1 s y baja
env *= np.clip(1 - (tt - OUT) / 4.0, 0, 1) ** 1.5 * (tt >= OUT) + (tt < OUT)                   # baja bajo el cierre
mus *= env[:, None]
WH = pk(ld('whoosh.mp3')); PA = pk(ld('paper.mp3')); SH = pk(ld('shutter.mp3')); MK = pk(ld('marker.mp3'))
TK = pk(ld('token.mp3')); FP = pk(ld('flip.mp3')); NT = pk(ld('net.mp3')); DR = pk(ld('door.mp3')); WS = pk(ld('whistle.mp3'))
t0 = hits(TK)[0]; f0 = hits(FP)[0]; s0 = hits(SH)[0]
for f in FL: put(sfx, WH, f - .05, .06, dur=1.3, fi=.05, fo=.4)                                   # aire en cada viaje
put(sfx, TK, T(5) - .05, .07, off=t0, dur=.8, fo=.3)                                              # las fichas se apartan
put(sfx, MK, T(7), .05, fo=.1)                                                                    # el pasillo
put(sfx, SH, FL[0] + .15, .05, off=s0, dur=.5, fo=.2)                                             # la polaroid de Elland Road
put(sfx, PA, T(15) - .1, .05, fo=.2)                                                              # el calendario
put(sfx, TK, T(25) - .05, .04, off=t0, dur=.4, fo=.2)                                             # cae al suelo
put(sfx, NT, T(30) + .3, .08, fo=.3)                                                              # la red
put(sfx, FP, T(30) + .05, .05, off=f0, dur=.35, fo=.15)                                           # placa 1–0
put(sfx, PA, T(32) - .05, .05, fo=.2)                                                             # vuelve Bielsa
put(sfx, FP, T(34), .06, off=f0, dur=.35, fo=.15)                                                 # la placa que se queda a medias
put(sfx, PA, T(35) + .05, .05, fo=.2)                                                             # ficha de Adomah
put(sfx, MK, T(36), .05, fo=.1)                                                                   # línea de puntos
put(sfx, TK, T(44), .06, off=t0, dur=.6, fo=.25)                                                  # Jansson sale
put(sfx, PA, T(44) - .05, .04, fo=.2)                                                             # foto de Jansson
put(sfx, DR, T(50), .08, fo=.3)                                                                   # la puerta se cierra
put(sfx, WS, T(58) - .1, .05, fo=.3)                                                              # silbato lejano
put(vox, np.repeat(ld(sys.argv[1], 1), 2, 1), 0.0)
put(vox, np.repeat(ld(sys.argv[2], 1), 2, 1), CL)       # audio de outro2.mp4 («¿Te ha servido? Dale like y síguenos…»)
e = np.abs(vox[:, 0]); hop = 480; ev = np.array([e[i:i + hop].max() for i in range(0, N, hop)])
ev = np.minimum(1, ev / (np.percentile(ev[ev > 0], 90) + 1e-9)); sm = np.zeros_like(ev)
for i in range(1, len(ev)): a = .45 if ev[i] > sm[i - 1] else .05; sm[i] = sm[i - 1] + a * (ev[i] - sm[i - 1])
duck = np.interp(np.arange(N), np.arange(len(sm)) * hop, 1 - .42 * sm)[:, None]
R = lambda x: 20 * np.log10(np.sqrt((x[:int(OUT * SR)] ** 2).mean()) + 1e-12)
vg = 10 ** ((-19 - R(vox)) / 20)
ov = vox[int(CL * SR):].copy(); vox *= vg
o_r = 20 * np.log10(np.sqrt((ov ** 2).mean()) + 1e-12); vox[int(CL * SR):] = ov * 10 ** ((-19.5 - o_r) / 20)   # el cierre al nivel de la voz
mus *= 10 ** ((-31 - R(mus)) / 20)
mix = vox + mus * duck + sfx * vg
mix /= max(1, np.abs(mix).max() / .9)
fo = int((DUR - .3) * SR); mix[fo:] *= np.linspace(1, 0, N - fo)[:, None]
print('voz %.1f  música %.1f  sfx %.1f  pico %.2f' % (R(vox), R(mus * duck), R(sfx * vg), np.abs(mix).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[3]], input=mix.astype(np.float32).tobytes(), check=True)
