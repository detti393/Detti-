import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
J=json.load(open('web/tl.json'));T,S=J['T'],J['S'];sr=48000;N=int(S['END']*sr);rg=np.random.default_rng(4)
mus=np.zeros(N);fx=np.zeros(N);vo=np.zeros(N)
def add(b,x,t,g=1.):
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*sr))/sr
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
lp=lambda x,a:sosfilt(butter(2,a,'low',fs=sr,output='sos'),x);hp=lambda x,a:sosfilt(butter(2,a,'high',fs=sr,output='sos'),x)
nz=lambda d:rg.standard_normal(int(d*sr))
def fade(x,a=.005,b=.03):
    x=x.copy();n=int(a*sr);m=int(b*sr);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def kick():t=tt(.32);return np.tanh(2.2*np.sin(2*np.pi*(48*t+22*(1-np.exp(-t*32))/6*1.6))*np.exp(-t*9))
def clap():t=tt(.22);return bp(nz(.22),900,4500)*np.exp(-t*20)*1.6
def hat(o=0):d=.18 if o else .05;t=tt(d);return hp(nz(d),7500)*np.exp(-t*(18 if o else 75))*.55
def bass(f,d):t=tt(d);p=2*np.pi*(f*t+f*.25*(1-np.exp(-t*30))/30);return fade(np.tanh(3.2*np.sin(p)*np.exp(-t*1.8))*.8)
def bell(f,d=.24):t=tt(d);x=np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.481*t));return fade(np.tanh(bp(x,f*.8,f*6)*1.4)*np.exp(-t*11))
bt=60/142;K,C,Hh,Ho=kick(),clap(),hat(),hat(1);root=[43.65,43.65,51.91,38.89]
mel=[0,None,0,3,None,0,7,None,8,None,7,3,None,5,3,-2]
nb=int(S['G']/bt)
for b in range(nb+1):
    t=b*bt;full=t>=S['F']-.1;e=S['E']<=t<S['F']-.1
    if t>=S['G']-.05:break
    if not e:
        add(mus,K,t,.85)
        if full or b%4==3:add(mus,K,t+bt*.5,.6 if full else .4)
        if b%2:add(mus,C,t,.45 if full else .3)
        for h in(0,.5):add(mus,Hh,t+h*bt,.3)
        if full:add(mus,Hh,t+.25*bt,.2);add(mus,Hh,t+.75*bt,.2);add(mus,Ho,t+.5*bt,.25)
        f=root[(b//4)%4];add(mus,bass(f,bt*.72),t,.5 if full else .36);add(mus,bass(f*(1.5 if b%4==2 else 1),bt*.3),t+bt*.7,.35)
    for q in range(4):
        m=mel[(b*4+q)%16]
        if m is not None and(full or(b//8)%2==0 or e):add(mus,bell(349.2*2**(m/12)*(1 if not full else 1.0)),t+q*bt/4,.3 if full else .1)
# fx
def drill(d,f=33):
    t=tt(d);ph=2*np.pi*f*t;ham=np.maximum(0,np.sin(ph))**3;x=bp(nz(d),300,3800)*ham*1.5+.5*np.sign(np.sin(2*np.pi*(128+6*np.sin(t*9))*t))*(.4+.6*ham);return fade(lp(np.tanh(x),5200),.02,.06)
def boom(d=1.1,f=42):t=tt(d);return fade(np.tanh(2.5*np.sin(2*np.pi*(f*t+70*(1-np.exp(-t*18))/18))*np.exp(-t*4)+lp(nz(d),700)*np.exp(-t*9)*1.6))
def whoosh(d,lo=300,hi=5000,pk=.7):
    x=nz(d);t=np.linspace(0,1,len(x));e=np.where(t<pk,(t/pk)**2.5,((1-t)/(1-pk))**1.5);return bp(x,lo,hi)*e
def jet(d,pk=.75):
    x=nz(d);t=np.linspace(0,1,len(x));e=np.where(t<pk,(t/pk)**3,((1-t)/(1-pk))**.8);w=lp(x,1800)*2.2+bp(x,2200,3200)*.7;return np.tanh(w*1.5)*e
def horn(d):t=tt(d);x=sum(np.sign(np.sin(2*np.pi*f*t))+.6*np.sin(2*np.pi*f*2*t) for f in(415,523));return fade(lp(x,2600)*.35,.01,.04)
def pop(f=600):t=tt(.09);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*30)
def screech(d):t=tt(d);f=1150+130*np.sin(t*11)+60*np.sin(t*37);x=np.sin(2*np.pi*np.cumsum(f)/sr);return fade(bp(np.tanh(3*x+nz(d)*.7),800,4000),.05,.2)*.6
def ding(f):t=tt(.7);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*7)
def alarm(d):t=tt(d);return fade(np.sign(np.sin(2*np.pi*2050*t))*(np.sin(2*np.pi*24*t)>0)*.3)
add(fx,drill(S['B']-.15,31)*np.where(tt(S['B']-.15)<S['A2'],.7,1.),0,.34)
for k in 'BC':add(fx,whoosh(.34,pk=.85),S[k]-.02,.4);add(fx,boom(),S[k]+.27,.75)
add(fx,horn(.13),S['B']+.75,.0);add(fx,screech(1.7),S['B2'],.17);add(fx,horn(.14),S['B2']+1.25,.28);add(fx,horn(.3),S['B2']+1.45,.28)
add(fx,ding(1568),T['b2'][0]+T['b2'][1]*.8,.5);add(fx,boom(.5,60),T['b2'][0]+T['b2'][1]*.8,.5)
h=(S['D']-S['C2'])/2;add(fx,jet(h+.35,.6),S['C2']-.1,.35);add(fx,jet(h+.3,.7),S['C2']+h-.05,.55);add(fx,boom(1.2,36),S['C2']+h+.35,.8);add(fx,alarm(h),S['C2']+h,.13)
for i in range(4):add(fx,boom(.5,34),S['D']+(np.pi*(i+.0))/6.5*1.0+.12,.6)
add(fx,whoosh(.42,100,1500,.9),S['D2'],.5);add(fx,boom(1.5,30),S['D2']+.38,1.);add(fx,bp(nz(.9),200,2500)*np.exp(-tt(.9)*5),S['D2']+.4,.5)
d=S['F']-S['E2'];t=tt(d);f=180*2**(t/d*3.2);r=(np.sin(2*np.pi*np.cumsum(f)/sr)*.35+hp(nz(d),1500)*.3)*(t/d)**2;add(fx,r,S['E2'],.7)
add(fx,boom(1.6,34),S['F']-.02,1.)
for i,k in enumerate(('f1','f2','f3','f4')):add(fx,boom(.6,55),T[k][0]-.05,.55)
add(fx,drill(.5,38),T['f1'][0],.25);add(fx,horn(.3),T['f2'][0]+.1,.2);add(fx,jet(.6),T['f3'][0],.3);add(fx,drill(1.8,36),S['G']-1.9,.16)
for i in range(3):add(fx,lp(nz(.12),900)*np.exp(-tt(.12)*35),S['G']+.15+i*.42,1.3)
add(fx,boom(1.3,30),S['G2'],.7);add(fx,boom(1.2,40),S['H'],.8)
def cr(t0,n=4,f=4300):
    for i in range(n):t=tt(.045);add(fx,np.sin(2*np.pi*f*t)*np.sin(np.pi*t/.045)**2,t0+i*.065,.11)
for x in np.arange(S['H2']+.15,S['END']-.7,.62):cr(x);cr(x+.3,3,4650)
for i in range(4):add(fx,pop(520+i*110),S['H2']+.3+i*.13,.35)
add(fx,ding(2093),T['i1'][0]+.38,.18);add(fx,drill(.46,31)*np.linspace(.3,1,int(.46*sr)),S['END']-.46,.32)
for k,(t,_) in T.items():
    x,_s=sf.read(f"tts/{'h1' if k=='h' else k}.wav");x=hp(x,90)
    if k=='h':
        n=np.arange(len(x)); x=np.tanh(x*2.2)*.95;ir=nz(1.4)*np.exp(-tt(1.4)*4);ir=bp(ir,300,4000);w=fftconvolve(x,ir);x=np.concatenate([x,np.zeros(len(w)-len(x))])+w/abs(w).max()*.35
    else:x=np.tanh(x*1.5)*.85
    add(vo,x,t,1.)
env=np.sqrt(np.maximum(0,lp(vo**2,6)));du=1/(1+7*env)
o=vo*1.15+(mus*.62+fx*.8)*du;o=np.tanh(o*.95)
o[-240:]*=np.linspace(1,.4,240)
pan=np.zeros(N);w=.12*(hp(mus,3000)*du);k=int(.011*sr);wr=np.roll(w,k)
sf.write('mix.wav',np.clip(np.stack([o+w,o+wr],1),-1,1),sr)
