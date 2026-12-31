import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","a9/web/tl.json")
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
# A
add(fx,fly(.75,.22),0,1.1);add(fx,boom(1.9,31),.13,1.2);x=nz(1.5);add(fx,(lp(x,900)*2+bp(x,900,4500)*.6)*np.exp(-tt(1.5)*3),.13,.7);spark(.2,34);add(fx,whoosh(.32,300,6000,.6),.44,.6)
for z in(.95,1.3,1.75):t=tt(.18);add(fx,np.sin(2*np.pi*(1500*t))*np.exp(-t*25)*bp(nz(.18),1500,6000),z,.25)
# B Auto innen
def cab(a,b_,g=.13):d=b_-a;add(fx,lp(nz(d),320)*1.5,a,g*1.6);add(fx,engine(d,88,94),a,g)
cab(S['B'],S['D']);add(fx,skid(.45),S['B'],.3)
add(fx,bp(nz(.35),900,3500)*np.sin(np.pi*tt(.35)/.35)**.5,en('g1')-.02,.22)
def ticks(a,b_,sp=1.3,g=.3):
    t=a;la=0
    while t<b_:
        p=(t*sp*5.2)%2;on=1 if p<1.45 and np.sin(p*np.pi*2.07)>-.1 else 0
        if on and not la:add(fx,hp(nz(.014),2200)*np.exp(-tt(.014)*320),t,g)
        la=on;t+=1/120
ticks(S['C1'],S['D']);add(fx,engine(seg('C1','D'),190,240),S['C1'],.1);add(fx,horn2(.09),S['C1']+.05,.3);add(fx,horn2(.16),S['C1']+.19,.3);add(fx,ding(660),S['C'],.12)
# D
add(fx,engine(seg('D','E'),205,255),S['D'],.17);add(fx,turbo(seg('D','E')),S['D'],.5);add(fx,ding(1175),en('j1')+.12,.3);add(fx,ding(1568),en('j1')+.24,.3)
# E
add(fx,siren(seg('E','F')),S['E'],.3);add(fx,siren(seg('F','G')),S['F'],.1);add(fx,siren(1.75),S['G'],.16);add(fx,whoosh(.4,200,4000,.8),S['E'],.4)
add(fx,engine(seg('F','G'),215,260),S['F'],.17);add(fx,bov(),en('j2')-.02,.5)
# G
add(fx,engine(.45,240,360),S['G'],.42)
for k in range(9):add(fx,bp(nz(.04),300,2500)*np.exp(-tt(.04)*70),S['G']+.15+k*.028,.6)
b0=S['G']+.42;add(fx,boom(1.6,33),b0,1.1);add(fx,bp(nz(1.),500,4000)*np.exp(-tt(1.)*4),b0,.5)
d=.68;t=tt(d);add(fx,fade(lp(nz(d),500)*1.8+np.sin(2*np.pi*np.cumsum(np.linspace(110,48,len(t)))/sr)*.5),b0+.1,.55);add(fx,whoosh(.16,300,7000,.9),b0+.64,.7);add(fx,fly(.75,.3,340,170),b0+.72,.9);add(fx,skid(.3),S['G2']+.1,.0)
add(fx,fly(.6,.12,250,130),S['G2'],.4);cab(S['G2'],S['H'],.05)
# N
t=tt(.38);add(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(1500,420,len(t)))/sr))*.35,S['N'],.6);add(fx,boom(1.4,30),S['N']+.37,1.3);add(fx,bp(nz(.5),250,3000)*np.exp(-tt(.5)*9),S['N']+.37,.7);add(fx,skid(.5),S['N']+.45,.55)
for k in range(5):add(fx,pop(500+k*60),S['N']+.5+k*.09,.2)
def dr(d):t=tt(d);h=np.maximum(0,np.sin(2*np.pi*34*t))**3;return fade(lp(np.tanh(bp(nz(d),300,3800)*h*1.5+.5*np.sign(np.sin(2*np.pi*150*t))*(.4+.6*h)),5200),.02,.05)
add(fx,bp(nz(.09),200,1500)*np.exp(-tt(.09)*30),S['O'],.8);add(fx,dr(.3),en('j3')-.12,.4)
t=tt(.5);add(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(190,95,len(t)))/sr)+.4*np.sin(4*np.pi*np.cumsum(np.linspace(190,95,len(t)))/sr))*.35,en('b1')+.02,.5)
add(fx,lp(nz(seg('Q','R')),500)*np.sin(np.pi*tt(seg('Q','R'))/seg('Q','R')),S['Q'],.10);add(fx,hp(nz(.03),2000)*np.exp(-tt(.03)*120),S['Q']+.86,.25)
for k in range(6):add(fx,ding(2100+k*90)[:4000],S['U']+.1+k*.29,.10)
v=seg('V','END');add(fx,engine(v,120,330)*np.linspace(.05,1,int(v*sr))**1.7,S['V'],1.1);add(fx,turbo(v,1200,5600)*np.linspace(0,1,int(v*sr)),S['V'],1.);add(fx,ding(1760),S['V']-.22,.2)

x=.0
while x<S['N']+.4:
    tick(x,.22 if x<S['G'] else .4,2400 if int(x*2)%2 else 1900);x+=.5 if x<S['F'] else .25
add(fx,bell(392,1.6),S['N']+.45,.6)

import musik2 as M2
import musik2 as MU

S_=lambda p,t,g,rate=1.,d=None,aus=.05,ab=0.:add(fx,M2.holen(p,rate,d,aus,ab),max(0,t),g)
fx*=.5

S_('002-whoosh-fast',0,.9);S_('034-explosion',.13,1.);S_('car_crash-2',.18,.9);S_('*-glass-break',.32,.6);S_('cinematic-slam-big',.12,.5,1.,1.2)
S_('car_horn-1',S['C1']+.03,.4,1.05,.12);S_('car_horn-1',S['C1']+.2,.45,1.05,.3);S_('tire_skid-2',S['C1']+.0,.3,1.,.6,.2)
S_('phone-ring-modern',S['D']-.02,.3,1.,.5,.1)
S_('siren-1',S['E'],.4,1.,S['G']-S['E']-.6,.5);S_('door-open' if False else '*-door-open',S['E']+.02,.3)
S_('car_start-1',S['F'],.25,1.2,1.6,.3);S_('tire_skid-3',S['G']+.0,.5,1.,.5,.1)
b1=S['G']+.42
S_('ground_slam-1',b1-.02,1.);S_('035-explosion',b1,.7);S_('*-slide-whistle',b1+.08,.28,1.);S_('006-whoosh-slow',b1+.3,.8)
S_('*-fall-tone',S['N'],.5,1.,.4);S_('car_crash-1',S['N']+.37,1.);S_('impactMetal_heavy_002',S['N']+.38,.8);S_('clang-3',S['N']+.66,.35);S_('bell-1',S['N']+.52,.5)
S_('drill-1',en('j3')-.1,.55,1.,.45,.1);S_('*-page-turn',S['P']+.03,.3)
S_('crickets-1',S['Q']+.05,.4,1.,.95,.2);S_('impactGeneric_light_000',S['Q']+.86,.7)
S_('hammer-1',S['U']+.05,.4);S_('hammer-2',S['V']-.12,.4)
S_('*-camera-shutter',S['V']+.02,.6);S_('riser-1s-strong',S['V']-.2,.6,1.);S_('car_start-1',S['V'],.35,1.5,.8)
ST2=[(M2.rim(),en('g2')+.03,.9),(M2.fail(.14,.45),en('b1')+.1,.95)]
ST={}
seg_=[(0,T['p1'][0]-.05,3),(T['p1'][0]-.05,S['C2']+.05,1),(S['D'],S['E'],1),(S['E'],T['p2'][0]-.05,2),(T['p2'][0]-.05,en('j2')-.0,1),(S['G'],S['G2'],3),(S['N'],S['O'],3),(S['O'],en('j3'),1),(S['U'],S['V'],1)]
bl=[(0,S['C2']+.05),(S['D'],en('j2')),(S['G'],S['G2']),(S['N'],en('j3')),(S['U'],S['V'])]
ML=np.zeros(N);MR=np.zeros(N)
def stufe(t):
    for x,y,z in seg_:
        if x-.01<=t<y-.01:return z
    return 0
for x,y in bl:
    l,r,_=MU.musik(S['END'],lambda t,x=x,y=y:stufe(t) if x-.01<=t<y-.01 else 0,anfang=x,dur=[(S['N'],S['O'])]);n=min(N,len(l));ML[:n]+=l[:n];MR[:n]+=r[:n]
def bl_(n,d,t,g=1.):
    x=MU.brass(MU.A(n),d,g)+.6*MU.brass(MU.A(n-12),d,g);i=int(t*sr);x=x[:max(0,N-i)];ML[i:i+len(x)]+=x;MR[i:i+len(x)]+=x
for z_,t_,g_2 in ST2:
    i_=int(t_*sr);z_=z_[:max(0,N-i_)];ML[i_:i_+len(z_)]+=z_[:,0]*g_2;MR[i_:i_+len(z_)]+=z_[:,1]*g_2
def ec(x,wet,dec):
    ir=bp(nz(.35)*np.exp(-tt(.35)*dec),300,4500);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"a9/vo/{k}.wav");r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*(.19/r)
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
sf.write('a9/mix3.wav',np.clip(o,-1,1),sr);sf.write('a9/mus3.wav',np.stack([ML,MR],1)*.3,sr);sf.write('a9/fxx3.wav',fx*.4,sr)
g_=lambda z,a,b:round(float(20*np.log10(np.sqrt((z[int(a*sr):int(b*sr)]**2).mean())+1e-6)),1)
for x,y,z in seg_:print(round(x,1),z,'Mus',g_(ML*.3,x,y),'Fx',g_(fx*.4,x,y),'Stimme',g_(vo*1.5,x,y))
import os;os.makedirs('t2/a9',exist_ok=True);mm=o.mean(1)
for k,(t,d) in T.items():sf.write(f't2/a9/{k}.wav',np.concatenate([np.zeros(14000),mm[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
