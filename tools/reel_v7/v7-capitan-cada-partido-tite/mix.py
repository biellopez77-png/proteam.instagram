"""Mezcla v7 · «Un capitán cada partido» (Tite, Brasil 2016–2018) (se ejecuta en el sandbox de Higgsfield, donde están los mp3 de Epidemic Sound).
Música real (Epidemic: «Musical, Loop, Piano, Sentimental, Fast 01» → «… Fast 02», encadenadas con un fundido de 1,4 s;
distinta de la del último v7 de Marta A, que usó «Calm Piano, Dreamy, Intro 01/02/03») + SFX reales bajos + voz (ElevenLabs, Mateo).
Base: tools/reel_v7/v7-walkie-luis-enrique-2022/mix.py.
python3 mix.py voz.mp3 outro2.mp4 sting.mp3 out.wav   (necesita words.json; sting = Epidemic «Musical, Loop, Logo, Calm, Piano 01»)"""
import sys, json, subprocess, numpy as np
SR = 48000; OUT = 28.0; DUR = OUT + 4.0   # la voz acaba en 27,40 s; a 28,0 empieza el fundido de 0,5 s al cierre (outro2.mp4, 4,0 s; su voz entra a 28,3)
W = json.load(open('words.json')); T = lambda k: W[k][1]; E = lambda k: W[k][2]
def ld(f, ch=2, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', f] + (['-af', af] if af else []) + ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).reshape(-1, ch).copy()
N = int(DUR * SR); mus = np.zeros((N, 2)); sfx = np.zeros((N, 2)); vox = np.zeros((N, 2)); sti = np.zeros((N, 2))
def put(buf, x, at, g=1.0, off=0.0, dur=None, fi=0.0, fo=0.0):
    x = x[int(off * SR):]; x = x[:int(dur * SR)] if dur else x; x = x.copy()
    if fi: n = min(len(x), int(fi * SR)); x[:n] *= np.linspace(0, 1, n)[:, None]
    if fo: n = min(len(x), int(fo * SR)); x[-n:] *= np.linspace(1, 0, n)[:, None]
    i = int(max(0, at) * SR); j = min(N, i + len(x))
    if i < N: buf[i:j] += g * x[:j - i]
pk = lambda x: x / (np.abs(x).max() + 1e-9)
# música: dos piezas de la misma serie, encadenadas con un fundido de 1,4 s (sin cortes); baja al cierre
put(mus, ld('mus1.mp3'), 0.0, 1.0, dur=24.4, fi=.3, fo=1.4)
put(mus, ld('mus2.mp3'), 23.0, 1.0, fi=1.4, fo=2.0)
tt = np.arange(N) / SR; env = np.ones(N)
env *= 1 - .35 * np.clip((tt - E(37)) / .2, 0, 1) * np.clip((E(40) + .1 - tt) / .2, 0, 1)   # silencio breve en el re-hook «¿Y quién mandaba?»
env *= 1 - .3 * np.clip((tt - E(54)) / .15, 0, 1) * np.clip((T(55) + .1 - tt) / .15, 0, 1)   # pausa de «Mundial...»
env *= 1 + .3 * np.clip((tt - E(62)) / 1.0, 0, 1) * np.clip((OUT + .6 - tt) / .8, 0, 1)      # sube tras «once» y baja al cierre
mus *= env[:, None]
WH = pk(ld('whoosh.mp3')); SL = pk(ld('slide.mp3')); MK = pk(ld('marker.mp3')); SH = pk(ld('shutter.mp3'))
CA = pk(ld('card.mp3')); CN = pk(ld('counter.mp3')); RB = pk(ld('rubber.mp3'))
for f in [3.3, 11.7, 17.0, 21.3, 23.1]: put(sfx, WH, f - .05, .07, dur=1.3, fi=.05, fo=.4)   # aire en cada viaje
# A · el brazalete salta de un brazo a otro (goma elástica, muy baja)
for k in [7, 9, 10]: put(sfx, RB, T(k) - .05, .035)
put(sfx, SL, E(10) - .2, .03)                                               # rótulo «UN CAPITÁN DISTINTO»
# B · franja de campo, brazalete, ficha de Miranda, marcador y tres fichas
put(sfx, MK, T(11) - .1, .03, dur=.6, fi=.02, fo=.2)
put(sfx, CA, T(14), .03)                                                    # el brazalete se posa en el centro
put(sfx, SL, T(15) - .15, .045); put(sfx, SH, T(15), .07)                   # ficha de Miranda + obturador
put(sfx, RB, T(16) + .05, .025)                                             # el brazalete pasa a Miranda
put(sfx, CA, T(18) - .1, .03)                                               # marcador
for k in [20, 22, 23]: put(sfx, CA, T(k) - .1, .06)                         # tres fichas que se reparten como cartas
# C · Alisson y el contador
put(sfx, SL, T(25) - .1, .04)
put(sfx, SL, T(29) - .25, .04); put(sfx, SH, T(29) - .1, .06)
put(sfx, CN, T(30), .06, dur=E(34) - T(30) + .1, fo=.3)                     # contador mecánico de 4 a 15
# D · foto de grupo y once «C»
put(sfx, SL, T(41) - .2, .045); put(sfx, SH, T(41), .06)
for i in range(11): put(sfx, CA, T(45) - .05 + i * .055, .018)
# E · polaroid del Mundial con cuatro «C»
put(sfx, SL, T(51) - .3, .045); put(sfx, SH, T(51), .06)
for i in range(4): put(sfx, CA, T(51) + .1 + i * .12, .025)
# F · brazalete blanco
put(sfx, SL, T(55) - .1, .035)
put(vox, np.repeat(ld(sys.argv[1], 1), 2, 1), 0.0)
put(vox, ld(sys.argv[2]), OUT, dur=4.0)                       # audio del cierre «Dale like y síguenos…» (su voz empieza a los 0,3 s)
put(sti, ld(sys.argv[3]), OUT, .22, dur=4.0, fi=.3, fo=1.2)   # sting de piano bajo
e = np.abs(vox[:, 0]); hop = 480; ev = np.array([e[i:i + hop].max() for i in range(0, N, hop)])
ev = np.minimum(1, ev / (np.percentile(ev[ev > 0], 90) + 1e-9)); sm = np.zeros_like(ev)
for i in range(1, len(ev)): a2 = .45 if ev[i] > sm[i - 1] else .05; sm[i] = sm[i - 1] + a2 * (ev[i] - sm[i - 1])
duck = np.interp(np.arange(N), np.arange(len(sm)) * hop, 1 - .42 * sm)[:, None]
R = lambda x: 20 * np.log10(np.sqrt((x[:int(OUT * SR)] ** 2).mean()) + 1e-12)
vg = 10 ** ((-19 - R(vox)) / 20); vox *= vg
mg = 10 ** ((-31 - R(mus)) / 20); mus *= mg
mix = vox + mus * duck + sfx * vg + sti * vg
mix /= max(1, np.abs(mix).max() / .9)
fo = int((DUR - .6) * SR); mix[fo:] *= np.linspace(1, 0, N - fo)[:, None]
print('voz %.1f  música %.1f  sfx %.1f  pico %.2f' % (R(vox), R(mus * duck), R(sfx * vg), np.abs(mix).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', sys.argv[4]], input=mix.astype(np.float32).tobytes(), check=True)
