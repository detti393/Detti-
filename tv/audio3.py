import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","tv/web/tl.json")
mid=src[src.index("def drill"):src.index("add(fx,drill(S['B']-.15,31)")]
exec(head+mid)
bpm=150;bt=60/bpm;K,C,Hh,Ho=kick(),clap(),hat(),hat(1);root=[43.65,43.65,51.91,38.89]
mel=[0,None,0,3,None,0,7,None,8,None,7,3,None,5,3,-2]
def engine(d,f0,f1,g=1.):
    t=tt(d);f=np.linspace(f0,f1,len(t))*(1+.012*np.sin(t*31));p=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(p*k+k)/k**.8 for k in(1,2,3,4,6))+.4*lp(nz(d),1500);return fade(lp(np.tanh(x*.9),2300),.04,.06)*g
def wind(d):return fade(bp(nz(d),250,1800)*(1+.3*np.sin(tt(d)*6)),.08,.1)*.55

def seg(a,b):return S[b]-S[a]
def horn2(d):t=tt(d);return fade(lp(sum(np.sign(np.sin(2*np.pi*f*t)) for f in(392,494)),3000)*.4,.008,.03)

en=lambda k:T[k][0]+T[k][1]
def turbo(d,a=2200,b_=5200):t=tt(d);f=np.linspace(a,b_,len(t));return fade(np.sin(2*np.pi*np.cumsum(f)/sr)*.12,.05,.05)
def bov():return bp(nz(.22),2500,8500)*np.exp(-tt(.22)*13)*.8
def skid(d):t=tt(d);x=sum(np.sin(2*np.pi*np.cumsum(f*(1+.02*np.sin(t*43+f))) /sr) for f in(930,1240,1710));return fade(bp(np.tanh(x+nz(d)*1.2),700,4500),.03,.12)*.45
def siren(d):t=tt(d);f=np.where((t*1.35)%1<.5,440,585);p=2*np.pi*np.cumsum(f)/sr;return fade(lp(np.sign(np.sin(p))+.4*np.sin(2*p),2400)*.4,.02,.1)
def spark(t0,n=22,g=.35):
    for z in rg.uniform(0,.9,n):add(fx,hp(nz(.014),3000)*np.exp(-tt(.014)*280),t0+z,g)
def fly(d,pk,f0=300,f1=150):
    t=tt(d);k=1/(1+np.exp((t-pk)*30));f=f1+(f0-f1)*k;p=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(p*m)/m**.7 for m in(1,2,3,5))+.8*lp(nz(d),2500);e=1/(1+((t-pk)/.09)**2);return np.tanh(x)*e

def cab(a,b_,g=.13):d=b_-a;add(fx,lp(nz(d),320)*1.5,a,g*1.6);add(fx,engine(d,88,94),a,g)
def tick(t0,g=.4,f=2400):add(fx,(np.sin(2*np.pi*f*tt(.05))+bp(nz(.05),1500,6000))*np.exp(-tt(.05)*110),t0,g)
def fwk(t0,g=.3):
    add(fx,boom(.7,60),t0,g);add(fx,bp(nz(.9),900,6000)*np.exp(-tt(.9)*6),t0,g*.5)
    for z in rg.uniform(.15,1.,26):add(fx,hp(nz(.012),3000)*np.exp(-tt(.012)*280),t0+z,g*.5)
def whist(t0,d=.7,g=.2):t=tt(d);add(fx,fade(np.sin(2*np.pi*np.cumsum(900+1500*t/d+60*np.sin(2*np.pi*18*t))/sr))*.5,t0,g)
def bell(f=196,d=2.6):t=tt(d);return sum(a_*np.sin(2*np.pi*f*r_*t)*np.exp(-t*k_) for r_,a_,k_ in((1,.6,1.2),(2,.8,2),(2.4,.5,2.6),(3,.35,3.4),(4.5,.25,5),(6.7,.12,8)))*.5

def servo(a,d,f0,f1,g):t=tt(d);add(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,len(t)))/sr)*.4+bp(nz(d),800,3000)*.2),a,g)
def halle(a,b_,g=.1):add(fx,lp(nz(b_-a),260)*1.4,a,g)
add(fx,boom(.5,70),0,.8);add(fx,bp(nz(.2),500,3500)*np.exp(-tt(.2)*16),0,.6);servo(.0,.35,300,620,.3);halle(0,S['D']);halle(S['E'],S['F'])
add(fx,ding(1320),S['C']+.02,.2);t=tt(.18);add(fx,sum(np.sin(2*np.pi*150*k*t)/k for k in(1,2,3))*np.exp(-t*12),S['C']+.02,.5)
for k in range(9):tick(S['D']+k*.047,.35,1500+k*110)
add(fx,ding(1568),S['D']+.42,.5);add(fx,ding(2093),S['D']+.5,.4);add(fx,boom(.6,55),S['D']+.42,.7)
add(fx,ding(1320),T['t3'][0],.2);add(fx,engine(S['G']-S['F'],110,260),S['F'],.25);add(fx,turbo(S['G']-S['F'],1200,3600),S['F'],.6)
add(fx,horn2(.12),S['F']+.8,.2)
g=S['G'];add(fx,engine(S['H']-g,240,420),g,.7);add(fx,turbo(S['H']-g,2400,5600),g,.9);add(fx,skid(S['H']-g),g,.45);add(fx,lp(nz(S['H']-g),300)*np.linspace(.3,2,int((S['H']-g)*sr)),g,.7)
for k in range(16):add(fx,bp(nz(.05),500,5000)*np.exp(-tt(.05)*70),g+.15+k*.066,.35)
h=S['H'];add(fx,boom(1.7,32),h,1.3);add(fx,bp(nz(.9),400,4000)*np.exp(-tt(.9)*4),h,.7);add(fx,engine(S['I']-h,300,360),h,.4);add(fx,fade(bp(nz(S['I']-h),900,5000)*.5,.05,.1),h,.5);add(fx,lp(nz(S['I']-h),200)*1.6,h,.5)
for k in range(14):add(fx,bp(nz(.06),900,5000)*np.exp(-tt(.06)*60),h+.2+k*.12,.2)
add(fx,fly(1.1,.5,250,110),S['I']-.02,1.4);add(fx,boom(.9,40),S['I']+.4,.6);add(fx,horn2(.1),S['I']+.1,.3);cab(S['I'],S['K'],.1)
k_=S['K'];add(fx,whoosh(.35,200,5000,.8),k_-.15,.7);add(fx,skid(.5),k_,.9);add(fx,boom(1.2,34),k_+.35,1.1)
for k in range(8):add(fx,bp(nz(.05),1200,6000)*np.exp(-tt(.05)*60)+.3*ding(1800+k*130)[:int(.05*sr)],k_+.45+k*.07*(1+k*.06),.35)
add(fx,bp(nz(.09),200,2500)*np.exp(-tt(.09)*40),S['L']+.03,1.2);add(fx,boom(.5,60),S['L']+.03,.9);t=tt(.5);add(fx,fade(lp(np.sign(np.sin(2*np.pi*130*t))+np.sign(np.sin(2*np.pi*138*t)),900))*.4,S['L']+.05,.35)
add(fx,bp(nz(.35),900,3500)*np.sin(np.pi*tt(.35)/.35)**.5,S['N']+.05,.1)
o_=S['O'];t=tt(.35);add(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(1300,420,len(t)))/sr))*.3,o_+.4,.5);add(fx,hp(nz(.03),2000)*np.exp(-tt(.03)*120),o_+.86,.4)
for k in range(3):add(fx,pop(520-k*40),o_+1.02+k*.12,.35)

import musik2 as M2
import musik2 as MU

S_=lambda p,t,g,rate=1.,d=None,aus=.05,ab=0.:add(fx,M2.holen(p,rate,d,aus,ab),max(0,t),g)
fx*=.5

S_('impactMetal_heavy_000',0,.8);S_('mechanical-latch-heavy',.05,.5)
S_('notification-failure-thud',S['C']+.02,.5)
S_('data-countup-short',S['D'],.6,1.,.45);S_('money-register',S['D']+.4,.8);S_('cinematic-drum-big',S['D']+.42,.5,1.,1.)
S_('click-button-firm',T['t3'][0]+.05,.6)
S_('car_start-1',S['F']-.05,.34,1.15);S_('riser-1s-strong',S['H']-1.0,.6)
S_('*tire-screech',S['G']+.05,.75,1.,1.3);S_('generator-1',S['G'],.4,1.3,1.4);S_('*-servo',S['G']+.1,.3)
for k in range(5):S_('clang-%d'%(k%4+1),S['G']+.3+k*.19,.28,1.2)
S_('035-explosion',S['H']-.03,1.);S_('cinematic-slam-massive',S['H']-.02,.7,1.,1.8);S_('scream-1',S['H']+.12,.55,1.05,1.5,.2);S_('wind-1',S['H'],.35,1.2,1.9,.2);S_('tire_skid-1',S['H']+.5,.4,1.,1.2,.2)
S_('car_horn-1',S['I']+.08,.45);S_('006-whoosh-slow',S['I']+.0,1.);S_('airplane-1',S['I'],.4,1.5,1.0,.3)
S_('*tire-screech',S['K']-.02,.7,1.1,.6);S_('car_crash-1',S['K']+.3,1.);S_('porcelain-2',S['K']+.62,.5);S_('clang-2',S['K']+.8,.35)
S_('gavel-1',S['L']+.02,.9,1.,.4);S_('*-stamp',S['L']+.02,.8);S_('*-wrong',S['L']+.06,.35,1.,.6)
S_('page_turn-1',S['N']+.05,.35)
S_('crickets-1',S['O']+.1,.35,1.,1.4,.3);S_('impactGeneric_light_000',S['O']+.86,.8);S_('drip-2',S['O']+1.1,.6);S_('drip-3',S['O']+1.36,.6)
ST2=[(M2.rim(),en('g1')+.04,1.),(M2.fail(),S['O']+.36,1.)]
ST={}
seg_=[(0,S['F'],1),(S['F'],S['G'],2),(S['G'],S['I'],3),(S['I'],S['K'],1),(S['K'],S['L'],2),(S['L'],S['O']+.3,1)]  # Musik laeuft immer durch
bl=[(0,S['O']+.3)]
ML=np.zeros(N);MR=np.zeros(N)
def stufe(t):
    for x,y,z in seg_:
        if x-.01<=t<y-.01:return z
    return 0
for x,y in bl:
    l,r,_=MU.musik(S['END'],lambda t,x=x,y=y:stufe(t) if x-.01<=t<y-.01 else 0,anfang=x,dur=[(S['H'],S['I'])]);n=min(N,len(l));ML[:n]+=l[:n];MR[:n]+=r[:n]
def bl_(n,d,t,g=1.):
    x=MU.brass(MU.A(n),d,g)+.6*MU.brass(MU.A(n-12),d,g);i=int(t*sr);x=x[:max(0,N-i)];ML[i:i+len(x)]+=x;MR[i:i+len(x)]+=x
for z_,t_,g_2 in ST2:
    i_=int(t_*sr);z_=z_[:max(0,N-i_)];ML[i_:i_+len(z_)]+=z_[:,0]*g_2;MR[i_:i_+len(z_)]+=z_[:,1]*g_2
from scipy.ndimage import uniform_filter1d
_u=lambda x:uniform_filter1d(x,int(.6*sr))
_q=np.sqrt(np.maximum(1e-12,_u(ML**2+MR**2)));_g=np.maximum(0,_u(np.clip(.3/_q,1,3.)));ML*=_g;MR*=_g
def ec(x,wet,dec):
    ir=bp(nz(.35)*np.exp(-tt(.35)*dec),300,4500);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"tv/vo/{k}.wav");r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*(.19/r)
    add(vo,ec(x,.05 ,14),t,1.)
e=np.sqrt(np.maximum(0,lp(vo**2,5)));e=np.minimum(1,e/.09)
for a_ in range(1):
    k_=int(.05*sr);e=np.maximum(e,np.concatenate([e[k_:],np.zeros(k_)]))
dm=1-.42*e;df=1-.62*e
from scipy.signal import sosfiltfilt
mk=lambda x:x-.35*e*bp(x,900,4200)
w=.12*hp(fx,1500)*df
o=np.stack([vo*1.5+mk(ML)*.48*dm+fx*.26*df+np.roll(w,190),vo*1.5+mk(MR)*.48*dm+fx*.26*df+np.roll(w,520)],1)
pk=abs(o).max(1);th=.8;gn=np.where(pk>th,(th+(1-th)*np.tanh((pk-th)/(1-th)))/np.maximum(pk,1e-6),1.);o=o*gn[:,None]
sf.write('tv/mix3.wav',np.clip(o,-1,1),sr);sf.write('tv/mus3.wav',np.stack([ML,MR],1)*.3,sr);sf.write('tv/fxx3.wav',fx*.4,sr)
g_=lambda z,a,b:round(float(20*np.log10(np.sqrt((z[int(a*sr):int(b*sr)]**2).mean())+1e-6)),1)
for x,y,z in seg_:print(round(x,1),z,'Mus',g_(ML*.3,x,y),'Fx',g_(fx*.4,x,y),'Stimme',g_(vo*1.5,x,y))
import os;os.makedirs('t2/tv',exist_ok=True);mm=o.mean(1)
for k,(t,d) in T.items():sf.write(f't2/tv/{k}.wav',np.concatenate([np.zeros(14000),mm[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
