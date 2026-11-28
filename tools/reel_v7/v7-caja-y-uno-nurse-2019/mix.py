"""Mezcla v7 · Una defensa de instituto (Nick Nurse, caja y uno, final NBA 2019) (se ejecuta en el sandbox de Higgsfield, con los mp3 de Epidemic Sound).
Música real (Epidemic: «Musical, Loop, Soft Piano, Strings, Calm, Intro, Logo 03», encadenada consigo misma con fundidos de 1,4 s; distinta de la del v7 anterior)
+ SFX reales bajos + voz (ElevenLabs, Mateo). Base: tools/reel_v7/wooden/mix.py y v7-siete-segundos-dantoni/mix.py.
La voz acaba en 25,46 s; remate quieto hasta 26,3 s; fundido de 0,5 s; outro2 (4 s, con su voz) desde 26,3 s; la música sigue bajando bajo el cierre.
python3 mix.py voz.mp3 outro2.mp4 out.wav   (necesita words.json con los tiempos de wt.py)"""
import sys, json, subprocess, numpy as np
SR = 48000; OUT = 26.3; DUR = OUT + 4.0
W = json.load(open('words.json')); T = lambda k: W[k][1]; E = lambda k: W[k][2]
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
# música: la misma pista tres veces, fundidos de 1,4 s (misma tonalidad); arranca ya sonando (sin la entrada floja)
M = ld('mus.mp3'); L = len(M) / SR; at = 0.0
for i in range(3):
    o = 1.6 if i == 0 else 0.0
    put(mus, M, at, 1.0, off=o, fi=(.3 if i == 0 else 1.4), fo=1.4); at += L - o - 1.4
tt = np.arange(N) / SR; env = np.ones(N)
env *= 1 - .15 * np.clip((tt - 14.9) / .3, 0, 1) * np.clip((16.3 - tt) / .3, 0, 1)            # baja un poco en «Parecía un chiste»
env *= 1 + .3 * np.clip((tt - 24.7) / .5, 0, 1) * np.clip((25.7 - tt) / .5, 0, 1)             # sube 1 s con «MALA»
env *= np.clip(1 - (tt - OUT) / 3.6, 0, 1) ** 1.5 * (tt >= OUT) + (tt < OUT)                   # baja bajo el cierre
mus *= env[:, None]
WH = pk(ld('whoosh.mp3')); CK = pk(ld('chalk.mp3')); SP = pk(ld('shape.mp3')); TO = pk(ld('token.mp3')); ST = pk(ld('stamp.mp3'))
TI = pk(ld('tick.mp3')); SH = pk(ld('shutter.mp3')); PG = pk(ld('page.mp3'))
for f in [3.62, 8.76, 16.15, 19.42, 22.34]: put(sfx, WH, f - .05, .08, dur=1.3, fi=.05, fo=.4)   # aire en cada viaje
put(sfx, SP, T(9), .09)                                                  # la tiza dibuja la media pista de instituto
put(sfx, PG, T(11) + .05, .05, off=.3, dur=.5, fo=.2)                    # ficha «junio 2019»
put(sfx, SH, T(12) - .25 - 1.6, .09, dur=2.0, fo=.3)                     # foto de Nurse (clic a 1,6 s del archivo)
put(sfx, SP, T(17), .05, off=.4, dur=.5, fo=.2)                          # flecha de Toronto
put(sfx, PG, 8.95, .05, off=.3, dur=.5, fo=.2)                           # llega la pizarra
for i in range(4): put(sfx, TO, T(18) + i * .22 - .02, .06, off=1.48, dur=.45, fo=.15)   # cuatro fichas
put(sfx, SP, T(22), .08)                                                 # la tiza cierra el cuadrado
put(sfx, SH, T(27) - .2 - 1.6, .08, dur=2.0, fo=.3)                      # foto de VanVleet
put(sfx, CK, T(29), .06, dur=1.9, fi=.03, fo=.4)                         # persecución: rastro de tiza
put(sfx, ST, T(38) - .05, .14, dur=.5, fo=.2)                            # sello «JA, JA»
put(sfx, SP, 15.95, .08, off=.6, dur=.45, fo=.15)                        # la tiza lo tacha
put(sfx, PG, 16.6, .05, off=.3, dur=.5, fo=.2)                           # marcador
for i in range(7): put(sfx, TI, T(42) + i * .2, .07, dur=.2, fo=.08)     # el reloj baja de 5:30 a 0:06
put(sfx, TO, T(48), .07, off=1.48, dur=.45, fo=.15)                      # +3 a 0:06
put(sfx, PG, T(49) + .1, .06, off=.3, dur=.5, fo=.2); put(sfx, PG, T(51), .05, off=1.4, dur=.6, fo=.2)   # hojas del calendario
put(sfx, SH, T(52) - .25 - 1.6, .08, dur=2.0, fo=.3)                     # foto de Nurse campeón
put(sfx, ST, T(54) - .05, .09, off=.8, dur=.5, fo=.2)                    # ficha «13 de junio · campeones»
put(vox, np.repeat(ld(sys.argv[1], 1), 2, 1), 0.0)
put(vox, np.repeat(ld(sys.argv[2], 1), 2, 1), OUT)      # audio de outro2.mp4 («Dale like y síguenos…»)
e = np.abs(vox[:, 0]); hop = 480; ev = np.array([e[i:i + hop].max() for i in range(0, N, hop)])
ev = np.minimum(1, ev / (np.percentile(ev[ev > 0], 90) + 1e-9)); sm = np.zeros_like(ev)
for i in range(1, len(ev)): a = .45 if ev[i] > sm[i - 1] else .05; sm[i] = sm[i - 1] + a * (ev[i] - sm[i - 1])
duck = np.interp(np.arange(N), np.arange(len(sm)) * hop, 1 - .42 * sm)[:, None]
R = lambda x: 20 * np.log10(np.sqrt((x[:int(OUT * SR)] ** 2).mean()) + 1e-12)
vg = 10 ** ((-19 - R(vox)) / 20)
ov = vox[int(OUT * SR):].copy(); vox *= vg
o_r = 20 * np.log10(np.sqrt((ov ** 2).mean()) + 1e-12); vox[int(OUT * SR):] = ov * 10 ** ((-19.5 - o_r) / 20)   # el cierre al nivel de la voz
mus *= 10 ** ((-31 - R(mus)) / 20)
mix = vox + mus * duck + sfx * vg
mix /= max(1, np.abs(mix).max() / .9)
fo = int((DUR - .3) * SR); mix[fo:] *= np.linspace(1, 0, N - fo)[:, None]
print('voz %.1f  música %.1f  sfx %.1f  pico %.2f' % (R(vox), R(mus * duck), R(sfx * vg), np.abs(mix).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[3]], input=mix.astype(np.float32).tobytes(), check=True)
