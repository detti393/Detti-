"""Passat-Polka mit echten Instrumenten-Aufnahmen (GeneralUser GS) – gleiche Eigenkomposition wie musik.py"""
import numpy as np,json,subprocess,os,tempfile,glob
from musik import TH,CH,MAJ,F
sr=48000;H=os.path.dirname(os.path.abspath(__file__));rg=np.random.default_rng(5)
TUB,AKK,TRP,BRS,KLA,GLO,PIZ,POS,PAU,DR=0,1,2,3,4,5,6,7,8,9
PROG=[(TUB,58),(AKK,21),(TRP,56),(BRS,61),(KLA,71),(GLO,9),(PIZ,45),(POS,57),(PAU,47)]
PAN={TUB:64,AKK:88,TRP:46,BRS:76,KLA:42,GLO:96,PIZ:40,POS:84,PAU:64,DR:64};VOL={TUB:112,AKK:84,TRP:104,BRS:92,KLA:104,GLO:84,PIZ:118,POS:104,PAU:110,DR:108}
def render(ev,dur):
    cc=[[c,10,v] for c,v in PAN.items()]+[[c,7,v] for c,v in VOL.items()]+[[c,91,46 if c!=TUB else 22] for c in PAN]
    a=tempfile.mktemp('.json');b=tempfile.mktemp('.raw');json.dump(dict(prog=PROG,cc=cc,ev=ev,dur=dur),open(a,'w'));subprocess.run(['node',H+'/snd/spiel.mjs',a,b],check=True);x=np.fromfile(b,dtype=np.float32).reshape(-1,2).astype(float);os.remove(a);os.remove(b);return x
def noten(ev,c,n,t,d,v):t=max(0,t);ev.append([t,1,c,int(n),int(np.clip(v,1,127))]);ev.append([t+d,0,c,int(n),0])
def musik(END,stufe,bpm=152,dur=(),anfang=0.):
    ev=[];bt=60/bpm;ls=ph=0;hu=lambda:float(rg.normal(0,.005));vv=lambda v:v+rg.integers(-6,7)
    for b in range(int((END-anfang)/bt)+1):
        t=anfang+b*bt;s=stufe(t+.02)
        if s==0:ls=ph=0;continue
        if s==3 and ls<3:noten(ev,DR,49,t,1,112);noten(ev,PAU,45,t,.5,110);ph=0
        m=any(x<=t<y for x,y in dur);M=lambda n:MAJ.get(n,n) if m else n
        bar=ph//2;ro,ak=CH[bar%8];h=ph%2;ro=ro if h==0 else ro+(-5 if ro>-26 else 7)
        n=69+ro
        while n<34:n+=12
        noten(ev,TUB,n,t+hu(),bt*.45,vv((0,84,100,116)[s]))
        for k in ak:noten(ev,AKK,69+M(k),t+bt/2+hu(),bt*.26,vv((0,70,88,104)[s]))
        if s>=2:
            noten(ev,DR,36,t,.1,vv(108));noten(ev,DR,38,t+bt/2,.1,vv(86 if s==2 else 104))
            for q in range(4):noten(ev,DR,42,t+q*bt/4+hu(),.05,vv((70,40,58,42)[q]))
            if s==3:noten(ev,DR,54,t+bt/2,.05,72)
        else:noten(ev,DR,36,t,.1,58);noten(ev,DR,37,t+bt/2,.1,52)
        for e in range(2):
            i=(ph*2+e)%32;x=TH[i]
            if x is None:continue
            u=t+e*bt/2+hu();ln=bt/2*(1.7 if TH[(i+1)%32] is None else .82);p=69+M(x)
            if s==1:noten(ev,PIZ,p,u,.2,vv(92));(i%4==0) and noten(ev,KLA,p-12,u,ln,vv(58))
            if s==2:noten(ev,PIZ,p,u,.2,vv(100));noten(ev,KLA,p,u,ln,vv(92))
            if s==3:noten(ev,TRP,p,u,ln,vv(114));noten(ev,KLA,p+12,u,ln,vv(84));noten(ev,GLO,p+12,u,.3,vv(80));noten(ev,BRS,p-12,u,ln,vv(92))
        if s==3 and ph%2==0:noten(ev,POS,69+M(ak[0]),t,bt*1.5,vv(78));noten(ev,POS,69+M(ak[2]),t,bt*1.5,vv(74))
        if s==3 and ph%16==15:
            for q,f in enumerate((50,47,45,41)):noten(ev,DR,f,t+q*bt/4,.2,104)
        ls=s;ph+=1
    x=render(ev,END+2);N=int(END*sr);x*=2.6;return x[:N,0],x[:N,1],None
def rim():
    ev=[];noten(ev,DR,38,0,.1,104);noten(ev,DR,45,.14,.1,108);noten(ev,DR,36,.3,.1,118);noten(ev,DR,49,.3,.8,100);return render(ev,1.4)*1.6
def fail(g=.17,last=.55):
    ev=[]
    for i,n in enumerate((65,64,63,62)):
        noten(ev,POS,n,i*g,g*.85 if i<3 else last,112);noten(ev,TUB,n-24,i*g,g*.8 if i<3 else last,104)
    t0=3*g
    for k in range(int(last*60)):ev.append([t0+k/60,2,POS,int(8192+1500*np.sin(k/60*2*np.pi*6)-3500*max(0,k/60-.25)/last),0])
    return render(ev,t0+last+.6)*2.4
_c={}
def smp(p):
    """echte Aufnahme laden: Suchmuster -> 48 kHz mono, Pegel vereinheitlicht"""
    if p not in _c:
        f=sorted(glob.glob(f'{H}/snd/x_*/package/**/{p}.*',recursive=True));f=[x for x in f if x.endswith(('.mp3','.wav','.flac'))]
        if not f:raise SystemExit('fehlt: '+p)
        r=subprocess.run(['ffmpeg','-v','error','-i',f[0],'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout;x=np.frombuffer(r,dtype=np.float32).astype(float)
        i=np.where(abs(x)>.02*abs(x).max())[0];x=x[max(0,i[0]-60):];_c[p]=x/abs(x).max()*.9
    return _c[p]
def holen(p,rate=1.,d=None,aus=.05,ab=0.):
    x=smp(p)[int(ab*sr):]
    if rate!=1:n=int(len(x)/rate);x=np.interp(np.arange(n)*rate,np.arange(len(x)),x)
    if d:x=x[:int(d*sr)]
    x=x.copy();m=min(len(x),int(aus*sr));x[-m:]*=np.linspace(1,0,m);return x
