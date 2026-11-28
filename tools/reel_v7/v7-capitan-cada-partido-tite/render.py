"""Render v7 sin disco intermedio: capturas JPEG por tubería a ffmpeg.
  python3 render.py still t1 t2 ...      → /tmp/st-<t>.png
  python3 render.py video out.mp4 DUR    (30 fps)"""
import sys, subprocess, threading, http.server, functools, socketserver
from playwright.sync_api import sync_playwright
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory='.')
H.log_message = lambda *a: None
srv = socketserver.TCPServer(('127.0.0.1', 0), H); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.on('console', lambda m: print('console:', m.text) if m.type == 'error' else None)
    pg.goto(f'http://127.0.0.1:{port}/reel.html'); pg.wait_for_function('window.ready', timeout=120000)
    if sys.argv[1] == 'still':
        for t in sys.argv[2:]: pg.evaluate(f'frame({t})'); pg.screenshot(path=f'/tmp/st-{t}.png')
    else:
        out, dur = sys.argv[2], float(sys.argv[3]); n = round(dur * 30)
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f'frame({i / 30})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=95))
            if i % 100 == 0: print(f'{i}/{n}', flush=True)
        ff.stdin.close(); ff.wait()
    b.close()
