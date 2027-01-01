"""Ton fuer 'Klo im Weltall': eigene Musik (GeneralUser GS), CC0-Geraeusche, ElevenLabs-Stimme kl/vo/stimme.wav"""
import sys,os,json,subprocess,tempfile,numpy as np,soundfile as sf
sys.path.insert(0,'.');import musik2 as M2
from scipy.ndimage import uniform_filter1d
sr=48000;J=json.load(open('kl/web/tl.json'));S,W=J['S'],J['W'];END=S['END'];N=int((END+.02)*sr)
def at(w):
    n,_,k=w.partition('#');k=int(k or 0);return [x[1] for x in W if x[0].strip('.,?!:')==n][k]
rg=np.random.default_rng(5);bpm=120;b=60/bpm;ev=[];n=M2.noten
PZ,MA,BS,CL,ST,GL,FG,DR=0,1,2,3,4,5,6,9
PROG=[(PZ,45),(MA,12),(BS,32),(CL,71),(ST,48),(GL,9),(FG,70)]
v=lambda x:x+rg.integers(-6,7)
AK=[(57,60,64),(57,60,64),(53,57,60),(52,56,59),(57,60,64),(50,53,57),(52,56,59),(57,60,64)];BA=[45,45,41,40,45,38,40,45]
ME=[(0,76),(1,72),(1.5,76),(2.5,77),(3,76),(4,74),(5,71),(5.5,74),(6.5,76),(7,74),(8,72),(9,69),(9.5,72),(10.5,74),(11,72),(12,71),(13,68),(14,71),(15,64)]
def teil(a,z,st,tr=0):
    i=0
    while a+i*b/2<z-.05:
        t=a+i*b/2;bar=int(i//8);c=AK[bar%8];q=i%8
        if q%2==0:n(ev,BS,BA[bar%8]-12+(7 if q==4 else 0)+tr+12,t,b*.45,v(96))
        if q%2==1:[n(ev,PZ,k+12+tr,t,.2,v(70)) for k in c]
        if st>=1:n(ev,MA,c[(i*2)%3]+24*(q%3==0)+12+tr,t,.2,v(62))
        if st>=1:
            n(ev,DR,42,t,.1,v(50 if q%2 else 66))
            if q in(0,4):n(ev,DR,36,t,.1,v(92))
            if q in(2,6):n(ev,DR,37 if st<2 else 38,t,.1,v(74))
        if st>=2:[n(ev,ST,k+12+tr,t,b*.48,58) for k in c] if q%8==0 else None
        i+=1
    for o in range(4):
        for p,k in ME:
            t=a+(o*16+p)*b
            if t<z-.1:
                n(ev,CL,k+tr,t,b*.55,v(84));
                if st>=2:n(ev,GL,k+12+tr,t,.3,v(60))
def leise(a,z,ks=(45,52,57,60,64)):
    for k in ks:n(ev,ST,k,a,z-a,66)
    i=0
    while a+i*b<z-.1:n(ev,PZ,(57,60,64,60)[i%4]+12,a+i*b,.25,v(72));n(ev,BS,45,a+i*b,.3,70);i+=1
teil(0,S['G'],1);teil(S['G'],S['H'],1,0)
leise(S['G'],S['H'],(44,50,53,59));teil(S['H'],S['H2'],2,0);leise(S['H2'],S['I'],(40,47,52,56,59))
for k in(53,60,64,69,72):n(ev,ST,k,S['I'],S['J']-S['I'],76)
for i,k in enumerate((84,88,91,96,91,88,84,88)):n(ev,GL,k,S['I']+.15+i*.33,.8,70)
teil(S['J'],at('machst')-.2,1,0);teil(at('machst')-.2,S['K'],2,2);leise(S['K'],at('trinkst'),(45,51,57,60));
for i in range(int((S['L']-at('trinkst'))/b)+1):n(ev,PZ,57+i,at('trinkst')+i*b,.3,90);n(ev,BS,33+i,at('trinkst')+i*b,.3,90)
teil(S['L'],END-.9,2,3)
for k in(48,60,64,67,72,84):n(ev,ST,k,END-1.3,1.2,92);n(ev,PZ,k,END-1.3,.4,110)
n(ev,DR,49,at('Prost'),1,96)
cc=[[c,7,x] for c,x in((PZ,108),(MA,92),(BS,112),(CL,84),(ST,78),(GL,74),(FG,90),(DR,88))]+[[c,91,46] for c in range(7)]+[[PZ,10,50],[CL,10,76],[MA,10,88]]
a_=tempfile.mktemp('.json');b_=tempfile.mktemp('.raw');json.dump(dict(prog=PROG,cc=cc,ev=[[float(e[0]),*map(int,e[1:])] for e in ev],dur=END+2),open(a_,'w'));subprocess.run(['node',M2.H+'/snd/spiel.mjs',a_,b_],check=True)
m=np.fromfile(b_,dtype=np.float32).reshape(-1,2).astype(float)[:N];m=np.pad(m,((0,N-len(m)),(0,0)));p=np.sqrt(uniform_filter1d((m**2).sum(1),int(.8*sr)));m*=(np.clip(np.median(p)/np.maximum(p,1e-4),.7,2.2)**.8)[:,None];m*=.1/np.sqrt((m**2).mean())
fx=np.zeros(N)
def s(pat,t,g,rate=1.,d=None,aus=.05,ab=0.):
    x=M2.holen(pat,rate,d,aus,ab);i=int(max(0,t)*sr);x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g
e=json.load(open('kl/fx.json'))
for z in e:
    t=eval(z[1]);s(z[0],t,*z[2:])
fx=np.tanh(fx*1.1)/1.1
V=np.zeros(N);ok=os.path.exists('kl/vo/stimme.wav')
if ok:
    x,r=sf.read('kl/vo/stimme.wav');x=x if x.ndim==1 else x.mean(1);assert r==sr;V[:min(N,len(x))]=x[:N];V*=.16/np.sqrt((V[abs(V)>.02]**2).mean())
h=np.sqrt(np.maximum(0,uniform_filter1d(V**2,int(.09*sr))));h=np.minimum(1,uniform_filter1d(h,int(.12*sr))/.07)[:,None]
o=V[:,None]+m*(1-.58*h)*.55+fx[:,None]*(1-.55*h)*.55
sf.write('kl/mus.wav',m*.8,sr);sf.write('kl/fx.wav',fx*.5,sr);sf.write('kl/mix.wav',np.tanh(o),sr)
subprocess.run('ffmpeg -v error -y -i kl/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 kl/fin.wav',shell=True,check=True)
db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-6)))
print('Stimme:',ok,'Musik je s:',[db(m[i*sr:(i+1)*sr]*.62) for i in range(int(END))]);print('FX je s:',[db(fx[i*sr:(i+1)*sr]*.62) for i in range(int(END))])
