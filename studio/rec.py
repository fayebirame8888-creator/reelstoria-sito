import os,sys
from playwright.sync_api import sync_playwright
# uso: python3 rec.py /percorso/assoluto/scena.html [secondi da controllare...]
PAGE=sys.argv[1]
ts=[float(x) for x in sys.argv[2:]]
FPS=30
os.makedirs('f',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':540,'height':960},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+PAGE)
    if ts:
        for t in ts:
            pg.evaluate(f"render({t})");pg.screenshot(path=f"chk_{t}.png")
    else:
        for i in range(int(FPS*67.2)):
            pg.evaluate(f"render({i/FPS})");pg.screenshot(path=f"f/f{i:04d}.jpg",type='jpeg',quality=90)
    print("DONE",errs[:3]);b.close()
