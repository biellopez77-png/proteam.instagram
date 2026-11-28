"""Mezcla v7 · La hoja de jugadas (Bill Walsh, 49ers, 1981) (se ejecuta en el sandbox de Higgsfield, donde están los mp3 de Epidemic Sound).
Música real (Epidemic: «Musical, Loop, Soft Piano, Strings, Calm, Intro, Logo 03», encadenada consigo misma con fundidos de 1,4 s)
+ SFX reales bajos + voz (ElevenLabs, Mateo). Base: ../v7-devolver-el-gol-bielsa-2019/mix.py.
La voz acaba en 25,88 s; remate quieto hasta 26,9 s; fundido a negro 26,9–27,4 s; outro2 (4 s, con su voz) desde 27,4 s;
la música sigue bajando bajo el cierre.
python3 mix.py voz.mp3 outro2.mp4 out.wav   (necesita words.json con los tiempos de wt.py)"""
import sys, json, subprocess, numpy as np
SR = 48000; OUT = 26.9; CL = 27.4; DUR = CL + 4.0
W = json.load(open('words.json')); T = lambda k: W[k][1]; E = lambda k: W[k][2]
FL = [3.55, 7.85, 10.3, 12.95, 19.1, 22.0]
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
env *= 1 + .2 * np.clip((tt - 13.0) / .5, 0, 1) * np.clip((15.6 - tt) / .6, 0, 1)              # re-hook: sube un poco
env *= 1 - .25 * np.clip((tt - 16.4) / .6, 0, 1) * np.clip((19.2 - tt) / .6, 0, 1)             # «en calma»: la música respira
env *= 1 + .25 * np.clip((tt - 25.9) / .4, 0, 1) * np.clip((27.2 - tt) / .8, 0, 1)             # remate quieto: sube 1 s y baja
env *= np.clip(1 - (tt - OUT) / 4.0, 0, 1) ** 1.5 * (tt >= OUT) + (tt < OUT)                   # baja bajo el cierre
mus *= env[:, None]
WH = pk(ld('whoosh.mp3')); WR = pk(ld('write.mp3')); MK = pk(ld('marker.mp3')); SH = pk(ld('shutter.mp3')); PA = pk(ld('paper.mp3'))
CP = pk(ld('clip.mp3')); SS = pk(ld('sheets.mp3')); CK = pk(ld('clock.mp3')); CT = pk(ld('counter.mp3')); BX = pk(ld('box.mp3'))
s0 = hits(SH)[0]; c0 = hits(CP)[0]; w0 = hits(WR, .2)[0]; b0 = hits(BX)[0]; ss0 = hits(SS)[0]
for f in FL: put(sfx, WH, f - .05, .06, dur=1.3, fi=.05, fo=.4)                                   # aire en cada viaje
put(sfx, WR, T(4) - .05, .05, off=w0, dur=E(6) - T(4) + .3, fi=.05, fo=.25)                        # los 20 renglones se escriben
put(sfx, SH, FL[0] + .15, .05, off=s0, dur=.5, fo=.2)                                             # la polaroid de Candlestick
put(sfx, PA, T(13) - .1, .05, fo=.2)                                                              # el calendario
put(sfx, PA, FL[1] + .1, .05, fo=.2)                                                              # la carpeta
put(sfx, WR, T(17), .04, off=w0 + 2.0, dur=T(21) - T(17) + .3, fi=.05, fo=.25)                    # renglones de la carpeta
put(sfx, CP, T(21) - .02, .07, off=c0, dur=.5, fo=.2)                                             # la pinza
put(sfx, SS, T(25) - .1, .06, off=ss0, dur=1.0, fo=.3)                                            # las copias se reparten
put(sfx, CK, FL[2] + .3, .035, off=1.0, dur=2.4, fi=.3, fo=.6)                                    # tic-tac lejano
put(sfx, CT, T(31) - .05, .05, dur=1.5, fo=.4)                                                    # el marcador gira
put(sfx, MK, T(35) - .02, .06, fo=.1)                                                             # la flecha sale de la lista
put(sfx, MK, T(38) - .1, .05, fo=.1); put(sfx, MK, T(38) + .05, .05, fo=.1)                        # dos renglones tachados
put(sfx, PA, FL[4] + .1, .04, fo=.2)                                                              # la ficha del anillo
put(sfx, BX, T(53) - .1, .06, off=max(0, b0 - .05), dur=1.2, fo=.4)                               # estuche, suave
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
