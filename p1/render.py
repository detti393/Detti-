import sys,subprocess,os,math
from playwright.sync_api import sync_playwright
names=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.ready',timeout=60000)
    S=g.evaluate('window.S');K=['A','B','C','D','E','F','G','H','END'];fr=lambda k:math.ceil(S[k]*30-1e-6)
    for n in names:
        a,z=fr(n),fr(K[K.index(n)+1]);tmp=f'seg/{n}.tmp.mp4'
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-threads','1','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
        for f in range(a,z):
            g.evaluate(f'draw({f/30})');ff.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff.stdin.close();assert ff.wait()==0;os.replace(tmp,f'seg/{n}.mp4');print(n,z-a,flush=True)
