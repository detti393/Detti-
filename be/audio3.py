import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","be/web/tl.json")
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

cab(0,S['B'],.12);cab(S['B'],S['E'],.11);cab(S['E'],S['G'],.1)
add(fx,engine(S['B'],150,240),0,.5);add(fx,turbo(S['B'],1600,3000),0,.4)
h=S['H'];add(fx,engine(S['I']-h,190,420),h,.6);add(fx,turbo(S['I']-h,2000,5200),h,.6);add(fx,lp(nz(S['I']-h),200)*1.4,h,.4)
cab(S['I'],S['J'],.12)
import musik2 as M2
import musik2 as MU

S_=lambda p,t,g,rate=1.,d=None,aus=.05,ab=0.:add(fx,M2.holen(p,rate,d,aus,ab),max(0,t),g)
fx*=.5

S_('siren-1',0,.38,1.,S['B'],.1,.3);S_('002-whoosh-fast',0,.8);S_('*tire-screech',.02,.55,1.,.9);S_('cinematic-drum-big',0,.5,1.,1.)
S_('siren-1',S['B'],.13,1.,S['C']-S['B'],.1,2.5);S_('siren-1',S['C'],.2,1.,S['D']-S['C'],.1,4.6);S_('siren-1',S['D'],.12,1.,S['E']-S['D'],.1,6.)
S_('006-whoosh-slow',S['E']+.15,1.);S_('siren-1',S['E']+.25,.45,1.1,1.1,.5,1.);S_('car_horn-1',S['E']+.1,.35);S_('004-whoosh-fast',S['E']+.55,.6);S_('tire_skid-2',S['E']+.3,.4,1.,.8,.2)
S_('cinematic-metal-big',S['G']+.02,.45,1.,1.2);S_('siren-1',S['G'],.1,1.,S['H']-S['G'],.1,3.)
S_('riser-1s-strong',h-.35,.6);S_('car_crash-2',h+.42,.8);S_('*tire-screech',h+.5,.75,.95,1.2,.2);S_('impactWood_heavy_002',h+.44,.8);S_('cinematic-slam-big',h+.42,.5,1.,1.4);S_('001-whoosh-fast',h+.95,1.);S_('siren-1',h+.9,.3,1.,1.,.3,1.)
S_('tambourine-1',S['I']+.02,.25);S_('porcelain-1',S['I']+.1,.22,1.3);S_('porcelain-3',S['I']+.38,.2,1.3)
S_('tire_skid-3',S['J']-.03,.9);S_('*tire-screech',S['J']+.05,.6,1.1,.7);S_('siren-1',S['J'],.3,1.,S['K']-S['J'],.3,5.);S_('cinematic-thunder-big',S['J']+.1,.35,1.,1.6)
S_('heartbeat-1',S['K']+.05,.9,1.,S['M']-S['K'],.1);S_('riser-1s-soft',S['K']-.05,.5)
S_('notification-success-sparkle',S['N']+.05,.5);S_('ding-1',S['N']+.02,.5)
S_('drink-1',S['P']+.2,.9);S_('crowd-1',S['P']+.1,.22,1.,1.0,.3,2.);S_('applause-1',S['P']+.05,.3,1.,1.,.3)
for k in range(7):
    z=.6+k*1.9
    if z<S['K'] or z>S['O']:S_('firework-%d'%(k%4+1),z,.16,1.,1.2,.3)
for z in(S['O']+.3,S['O']+1.4,S['P']+.4):S_('firework-%d'%(1+int(z*3)%4),z,.25,1.,1.2,.3)
ST2=[(M2.rim(),en('g1')+.03,1.),(M2.rim(),en('j3')+.06,.9)]
seg_=[(0,S['B'],2),(S['B'],S['F'],1),(S['G'],S['H'],1),(S['H'],S['I'],3),(S['I'],S['J'],1),(S['J'],S['K']-.05,2),(S['O'],S['P'],1),(S['P'],S['END'],3)]
bl=[(0,S['F']),(S['G'],S['K']-.05),(S['O'],S['END'])]
ML=np.zeros(N);MR=np.zeros(N)
def stufe(t):
    for x,y,z in seg_:
        if x-.01<=t<y-.01:return z
    return 0
for x,y in bl:
    l,r,_=MU.musik(S['END'],lambda t,x=x,y=y:stufe(t) if x-.01<=t<y-.01 else 0,anfang=x,dur=[(S['O'],S['END'])]);n=min(N,len(l));ML[:n]+=l[:n];MR[:n]+=r[:n]
def bl_(n,d,t,g=1.):
    x=MU.brass(MU.A(n),d,g)+.6*MU.brass(MU.A(n-12),d,g);i=int(t*sr);x=x[:max(0,N-i)];ML[i:i+len(x)]+=x;MR[i:i+len(x)]+=x
for z_,t_,g_2 in ST2:
    i_=int(t_*sr);z_=z_[:max(0,N-i_)];ML[i_:i_+len(z_)]+=z_[:,0]*g_2;MR[i_:i_+len(z_)]+=z_[:,1]*g_2
def ec(x,wet,dec):
    ir=bp(nz(.35)*np.exp(-tt(.35)*dec),300,4500);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"be/vo/{k}.wav");r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*(.19/r)
    add(vo,ec(x,.05 ,14),t,1.)
e=np.sqrt(np.maximum(0,lp(vo**2,5)));e=np.minimum(1,e/.09)
for a_ in range(1):
    k_=int(.05*sr);e=np.maximum(e,np.concatenate([e[k_:],np.zeros(k_)]))
dm=1-.66*e;df=1-.62*e
from scipy.signal import sosfiltfilt
mk=lambda x:x-.35*e*bp(x,900,4200)
w=.12*hp(fx,1500)*df
o=np.stack([vo*1.5+mk(ML)*.48*dm+fx*.26*df+np.roll(w,190),vo*1.5+mk(MR)*.48*dm+fx*.26*df+np.roll(w,520)],1)
pk=abs(o).max(1);th=.8;gn=np.where(pk>th,(th+(1-th)*np.tanh((pk-th)/(1-th)))/np.maximum(pk,1e-6),1.);o=o*gn[:,None]
sf.write('be/mix3.wav',np.clip(o,-1,1),sr);sf.write('be/mus3.wav',np.stack([ML,MR],1)*.3,sr);sf.write('be/fxx3.wav',fx*.4,sr)
g_=lambda z,a,b:round(float(20*np.log10(np.sqrt((z[int(a*sr):int(b*sr)]**2).mean())+1e-6)),1)
for x,y,z in seg_:print(round(x,1),z,'Mus',g_(ML*.3,x,y),'Fx',g_(fx*.4,x,y),'Stimme',g_(vo*1.5,x,y))
import os;os.makedirs('t2/be',exist_ok=True);mm=o.mean(1)
for k,(t,d) in T.items():sf.write(f't2/be/{k}.wav',np.concatenate([np.zeros(14000),mm[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
