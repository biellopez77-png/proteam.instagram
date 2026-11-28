"""Mezcla v7 · Cuatro partidos sin marcar (Paolo Rossi y Enzo Bearzot, 1982) (se ejecuta en el sandbox de Higgsfield, donde están los mp3 de Epidemic Sound).
Música real (Epidemic: «Musical, Loop, Soft Piano, Strings, Calm, Intro, Logo 02», encadenada consigo misma con fundidos de 1,4 s; distinta de la del último v7,
«Musical, Loop, Jazz, Soft, Piano») + SFX reales bajos + voz (ElevenLabs, Mateo). Base: tools/reel_v7/wooden/mix.py y v7-cuarto-de-video-spoelstra/mix.py.
La voz llega ya abierta (voz_open.wav): 0,2 s en 4,16; 0,45 s en 11,44; 0,4 s en 17,08 y 0,6 s en 22,27 (pausas de los viajes).
En el cierre (desde 27,09 s, fundido a negro de 0,5 s) se suma el audio de tools/reel_v6/outro/outro2.mp4 y «Musical, Loop, Logo, Calm, Piano 01» bajo (0,22);
la música de la historia va bajando.
python3 mix.py voz_open.wav outro2.mp4 out.wav   (necesita words.json)
Después: ffmpeg -i out.wav -af "volume=1.2dB,alimiter=limit=0.84:level=false" mix2.wav  (final −16,6 LUFS, pico −1,5 dBTP)."""
import sys, json, subprocess, numpy as np
SR = 48000
W = json.load(open('words.json')); T = lambda k: W[k][1]; E = lambda k: W[k][2]
OUT = round(E(63) + .6, 2); DUR = OUT + 4.0   # la voz acaba en 26,49 s; remate quieto hasta 27,09 y cierre de 4 s
FLY = [3.8, 11.41, 17.46, 23.18]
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
M = ld('mus.mp3'); LM = len(M) / SR   # 13,9 s
at = 0.0; k = 0
while at < DUR:
    put(mus, M, at, 1.0, fi=0 if k == 0 else 1.4, fo=1.4); at += LM - 1.4; k += 1
tt = np.arange(N) / SR; env = np.ones(N)
env *= 1 + .3 * np.clip((tt - (T(55) - .3)) / .4, 0, 1)                 # sube un poco con el remate
env *= np.clip(1 - (tt - OUT) / 2.6, 0, 1) * .85 + .15 * np.clip(1 - (tt - OUT) / 3.8, 0, 1)   # y baja bajo el cierre
mus *= env[:, None]
WH = pk(ld('whoosh.mp3')); CD = pk(on(ld('card.mp3'))); KI = pk(on(ld('kick.mp3'))); PA = pk(on(ld('paper.mp3')))
ST = pk(on(ld('stamp.mp3'))); MK = pk(on(ld('marker.mp3'))); SH = pk(on(ld('shutter.mp3'))); CR = pk(ld('crowd.mp3'))
for f in FLY: put(sfx, WH, f - .3, .07, dur=1.4, fi=.05, fo=.4)    # aire en cada viaje
for i, a in enumerate([0.0, .42, .9, 1.3]): put(sfx, CD, a + .2, .05)   # cuatro fichas con «0» que caen
put(sfx, CD, T(4) - .1, .035)                                       # ficha de alineación «20 ROSSI»
put(sfx, SH, T(10) - .2, .05, dur=.9, fo=.3)                        # Rossi en ficha (España, 1982)
put(sfx, ST, T(19) + .02, .07)                                      # sello «SANCIÓN»
for i in range(3): put(sfx, CD, T(22) - .05 + i * ((E(23) - .1 - T(22)) / 3), .03)   # contador de liga: 1, 2, 3
put(sfx, PA, T(27), .06, dur=1.6, fo=.5)                            # periódicos que se abren en abanico
put(sfx, SH, T(33) - .3, .05, dur=.9, fo=.3)                        # Bearzot en ficha
put(sfx, MK, T(35) - .1, .06)                                       # Rossi en punta en la pizarra
put(sfx, SH, T(41) - .55, .045, dur=.9, fo=.3)                      # portada Italia-Brasil
for a in [T(41), T(42), T(45), T(46), T(48), T(49)]: put(sfx, KI, a - .03, .05, dur=.45, fo=.15)   # balones: 3, 2 y 1
put(sfx, CR, T(45), .035, off=1.0, dur=1.6, fi=.3, fo=.8)           # grada lejana en Sarrià
put(sfx, SH, T(49) - .1, .04, dur=.9, fo=.3)                        # foto del gol en la final
put(sfx, SH, T(53) - .15, .04, dur=.9, fo=.3)                       # Bearzot a hombros
put(sfx, CR, T(53), .03, off=1.0, dur=1.3, fi=.3, fo=.9)            # aplauso lejano que se corta en la pausa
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
print('OUT %.2f  voz %.1f  música %.1f  sfx %.1f  pico %.2f' % (OUT, R(vox), R(mus * duck), R(sfx * vg), np.abs(mix).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[3]], input=mix.astype(np.float32).tobytes(), check=True)
