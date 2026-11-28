"""Mezcla v7 · Sin tabla hasta los catorce (Bélgica, Sablon) (se ejecuta en el sandbox de Higgsfield, con los mp3 de Epidemic Sound).
Música real (Epidemic: «Musical, Loop, Soft Piano, Strings, Calm, Intro, Logo 02», encadenada consigo misma con fundidos de 1,4 s;
distinta de la del v7 anterior, que usaba la «Logo 03») + SFX reales bajos + voz (ElevenLabs, Mateo). Base: tools/reel_v7/wooden/mix.py
y v7-caja-y-uno-nurse-2019/mix.py. La voz acaba en 26,0 s; remate quieto; fundido de 0,5 s; outro2 (4 s, con su voz) desde 26,6 s;
la música sigue bajando bajo el cierre.
python3 mix.py voz.mp3 outro2.mp4 out.wav   (necesita words.json con los tiempos de wt.py)"""
import sys, json, subprocess, numpy as np
SR = 48000; OUT = 26.6; DUR = OUT + 4.0
W = json.load(open('words.json')); T = lambda k: W[k][1]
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
# música: la misma pista tres veces con fundidos de 1,4 s (misma tonalidad)
M = ld('mus.mp3'); L = len(M) / SR; at = 0.0
for i in range(3):
    put(mus, M, at, 1.0, fi=(.3 if i == 0 else 1.4), fo=1.4); at += L - 1.4
tt = np.arange(N) / SR; env = np.ones(N)
env *= 1 + .25 * np.clip((tt - 25.0) / .5, 0, 1) * np.clip((26.3 - tt) / .4, 0, 1)            # respira con «EL JUGADOR, NO»
env *= np.clip(1 - (tt - OUT) / 3.6, 0, 1) ** 1.5 * (tt >= OUT) + (tt < OUT)                   # baja bajo el cierre
mus *= env[:, None]
WH = pk(ld('whoosh.mp3')); ER = pk(ld('eraser.mp3')); PA = pk(ld('paper.mp3')); SH = pk(ld('shutter.mp3')); MK = pk(ld('marker.mp3'))
TA = pk(ld('tape.mp3')); TI = pk(ld('tick.mp3')); WS = pk(ld('whistle.mp3')); KI = pk(ld('kick.mp3')); CO = pk(ld('cone.mp3'))
TY = pk(ld('type.mp3')); ST = pk(ld('stamp.mp3'))
for f in [3.18, 7.72, 10.64, 18.06, 19.92, 22.66]: put(sfx, WH, f - .05, .07, dur=1.3, fi=.05, fo=.4)   # aire en cada viaje
# 1 · el borrador pasa por las filas (tres pasadas cortas) y el sello
for k in range(3): put(sfx, ER, T(1) + .05 + k * .7, .10, off=2.2, dur=.6, fi=.05, fo=.2)
put(sfx, ST, T(5) - .02, .14)
# 2 · foto de Bruselas, la casilla de Bélgica baja y el rotulador la tacha
put(sfx, SH, 3.7 - 2.0, .08, dur=2.6, fo=.3)
put(sfx, PA, T(15) - .35, .06, off=.3, dur=.8, fo=.2)
put(sfx, MK, T(19) - .02, .09, dur=.45, fo=.15)
# 3 · cintas que se apilan y contador mecánico
for i in range(9): put(sfx, TA, T(20) + i * .16, .05)
put(sfx, TI, T(21), .05, dur=1.3, fo=.3)
put(sfx, PA, 8.4, .05, off=.3, dur=.6, fo=.2)                         # ficha del estudio
# 4 · once contra once: silbato lejano y dos toques de balón
put(sfx, WS, 11.0, .035, off=.05, dur=1.2, fi=.05, fo=.6)
put(sfx, KI, T(34), .09); put(sfx, KI, T(36), .09)
# 5 · un golpe de cono por formato
for k in (37, 40, 43): put(sfx, CO, T(k) - .03, .10)
# 6 · la hoja llega, la chincheta y la máquina de escribir (tres teclas)
put(sfx, PA, 18.7, .07, off=.3, dur=.8, fo=.2)
put(sfx, TA, T(47) - .02, .07)
put(sfx, TY, T(48), .07, dur=.8, fo=.2)
# 7 · recorte de periódico y sello
put(sfx, PA, 20.55, .07, off=.3, dur=.8, fo=.2)
put(sfx, ST, T(54) - .03, .12)
# 8 · llegan la hoja en blanco y la ficha; nada más (la música respira)
put(sfx, PA, 23.0, .05, off=.3, dur=.8, fo=.2)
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
