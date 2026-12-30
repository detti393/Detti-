import sys,time,os
from playwright.sync_api import sync_playwright
out=sys.argv[1];ts=sys.argv[2:];os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    g=b.new_page(viewport={'width':1080,'height':1920});g.on('console',lambda m:print(m.text[:300]));g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://localhost:8129/index.html');g.wait_for_function('window.ready',timeout=25000)
    S=g.evaluate('Object.assign({},Object.fromEntries(Object.entries(window.TT).map(([k,v])=>[k,v[0]])),window.S)')
    for i,x in enumerate(ts):
        k,*d=x.split('+');t=(S[k] if k in S else float(k))+(float(d[0]) if d else 0)
        a=time.time();g.evaluate(f'draw({t})');g.screenshot(path=f'{out}/{i:02d}.jpg',type='jpeg',quality=92);print(x,round(time.time()-a,2))
