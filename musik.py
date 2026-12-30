"""Turbo-Polka fürs Passat-Universum (Eigenkomposition). Instrumente ohne Fremdsamples, stereo, mit Raum."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,lfilter
sr=48000;rg=np.random.default_rng(11);tt=lambda d:np.arange(int(d*sr))/sr;nz=lambda d:rg.standard_normal(int(d*sr))
F=lambda x,k,a,o=2:sosfilt(butter(o,a,k,fs=sr,output='sos'),x)
def env(x,a,r):x=x.copy();n=max(1,int(a*sr));m=max(1,int(r*sr));x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def saw(f,t,n=14):
    f=np.broadcast_to(f,t.shape);p=2*np.pi*np.cumsum(f)/sr;return sum(np.sin(p*k)/k*(f*k<16000) for k in range(1,n))
def brass(f,d,v=1.):
    t=tt(d);vb=1+.006*np.sin(2*np.pi*5.6*t)*np.clip((t-.12)/.1,0,1);sc=1-.04*np.exp(-t*45);x=0
    for dt in(.9965,1,1.0035):x=x+saw(f*dt*vb*sc,t)
    b=np.exp(-t*7);lo=F(x,'low',min(1100+f,3000));hi=F(x,'low',min(5200,f*9));x=lo*(1-b)+hi*b;return env(np.tanh(x*.55)*(.75+.25*b),.012,min(.06,d/3))*.6*v
def tuba(f,d,v=1.):t=tt(d);x=.6*np.sin(2*np.pi*f*t)+.8*np.sin(4*np.pi*f*t)+.5*np.sin(6*np.pi*f*t)+.3*np.sin(8*np.pi*f*t)+.15*np.sin(12*np.pi*f*t);return env(np.tanh(x*1.4)*np.exp(-t*3.2),.008,.05)*.4*v
def akk(fs,d,v=1.):
    t=tt(d);x=0
    for f in fs:
        for dt in(.997,1.004):x=x+np.tanh(3*np.sin(2*np.pi*f*dt*t))*.5+.25*saw(f*dt,t,9)
    return env(F(F(x,'low',3400),'high',260),.01,.04)*np.exp(-t*4)*.26*v
def pluck(f,d=.6,v=1.):
    n=int(sr/f);b=F(rg.uniform(-1,1,n),'low',min(6500,f*12));x=np.zeros(int(d*sr));x[:n]=b;y=lfilter([1],np.r_[1,np.zeros(n-1),-.4975,-.4975],x);return env(y/max(abs(y).max(),1e-6),.001,.08)*.5*v
def glock(f,v=1.):t=tt(.9);return env(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,1,5),(2.76,.45,9),(5.4,.2,16))),.001,.05)*.22*v
def kick(v=1.):t=tt(.26);return (np.tanh(1.8*np.sin(2*np.pi*(50*t+2.6*(1-np.exp(-t*38))))*np.exp(-t*12))+.12*F(nz(.26),'high',2500)*np.exp(-t*260))*.6*v
def snare(v=1.):t=tt(.2);return (F(nz(.2),'band',[1400,8500])*np.exp(-t*24)*.75+np.sin(2*np.pi*(195*t+.5*(1-np.exp(-t*50))))*np.exp(-t*26)*.6)*.6*v
def shk(v=1.):t=tt(.07);return F(nz(.07),'high',6000)*np.sin(np.pi*np.minimum(1,t/.05))**2*.16*v
def tom(f,v=1.):t=tt(.3);return np.sin(2*np.pi*(f*t+1.2*(1-np.exp(-t*25))))*np.exp(-t*10)*.7*v
def crash(v=1.):t=tt(1.8);return F(nz(1.8),'high',3200)*np.exp(-t*2.6)*.3*v
A=lambda n:440*2**(n/12)
TH=[-5,0,3,2,0,-5,0,None,5,8,7,5,2,-1,2,None,-5,0,3,7,8,7,3,None,5,3,2,-1,0,None,0,None]
CH=[(-24,(-12,-9,-5)),(-24,(-12,-9,-5)),(-19,(-7,-4,0)),(-29,(-13,-10,-5)),(-24,(-12,-9,-5)),(-21,(-9,-5,0)),(-19,(-7,-4,-1)),(-24,(-12,-9,-5))]
MAJ={-9:-8,3:4,8:9,-4:-3,2:2,-1:-1}
def raum(L,R,wet,sek=.9,dec=6.5):
    t=tt(sek);o=[]
    for x in(L,R):
        ir=F(rg.standard_normal(len(t))*np.exp(-t*dec),'band',[280,6000]);ir/=np.sqrt((ir**2).sum());o.append(x+fftconvolve(x,ir)[:len(x)]*wet)
    return o
def musik(END,stufe,bpm=152,dur=(),anfang=0.):
    """stufe(t)->0 Stille,1 leise unter Dialog,2 mittel,3 volles Thema; dur: Zeitbereiche in Dur"""
    N=int(END*sr);L=np.zeros(N+sr*3);R=L.copy();bt=60/bpm
    def add(x,t,pan=0.,g=1.):
        i=int(max(0,t)*sr)
        if i>=N:return
        L[i:i+len(x)]+=x*g*np.cos((pan+1)*np.pi/4)*1.2;R[i:i+len(x)]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
    ls=0;ph=0
    for b in range(int((END-anfang)/bt)+1):
        t=anfang+b*bt;s=stufe(t+.02);hu=lambda:rg.normal(0,.0035)
        if s==0:ls=0;ph=0;continue
        if s>=2 and ls<s:
            if s==3:add(crash(.8),t,.2);ph=0
        m=any(x<=t<y for x,y in dur);M=lambda n:MAJ.get(n,n) if m else n
        bar=ph//2;ro,ak=CH[bar%8];h=ph%2;ro=ro if h==0 else ro+(-5 if ro>-26 else 7)
        add(tuba(A(ro),bt*.62,1.),t+hu(),0,(.0,.62,.8,.95)[s]);add(akk([A(M(n)) for n in ak],bt*.34),t+bt/2+hu(),.35,(.0,.55,.85,1.)[s])
        if s>=2:add(kick(),t,0,(0,0,.8,1)[s]);add(snare(.8 if s==2 else 1),t+bt/2,-.05,.75)
        else:add(kick(.5),t,0,.6)
        for q in range(4):add(shk((1.,.5,.8,.5)[q]),t+q*bt/4+hu(),-.4,(0,.7,1,1.1)[s])
        for e in range(2):
            i=(ph*2+e)%32;n=TH[i]
            if n is None:continue
            u=t+e*bt/2+hu();ln=bt/2*(1.75 if TH[(i+1)%32] is None else .92)
            if s==1:add(pluck(A(M(n)),.45),u,-.3,.34)
            if s==2:add(pluck(A(M(n)+12),.5),u,-.3,.5);add(brass(A(M(n)-12),ln*.7),u,.25,.35)
            if s==3:add(brass(A(M(n)),ln),u,-.22,.85);add(brass(A(M(n)-12),ln),u,.28,.6);add(glock(A(M(n)+24)),u,.5,.55)
        if s==3 and ph%16==15:
            for q,f in enumerate((210,170,130,100)):add(tom(f),t+q*bt/4,(-.4,-.1,.2,.4)[q],.6)
        ls=s;ph+=1
    L,R=raum(L,R,.2);return L[:N],R[:N],add
