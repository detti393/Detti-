import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","bo/web/tl.json")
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

cab(S['E'],S['G'],.1);cab(S['G'],S['H'],.1);cab(S['I'],S['K'],.14)
ls=S['L'];n_=int((ls-.03)*sr);zi=hp(nz(ls-.03),3500)*(.5+.5*np.linspace(0,1,n_)**2)*(.75+.25*np.sin(2*np.pi*17*tt(ls-.03))[:n_]);add(fx,zi*.10,0,1.)
k_=S['K'];add(fx,engine(.62,230,420),k_,.7);add(fx,turbo(.9,2200,5600),k_,.8);add(fx,engine(ls-k_-.6,400,300),k_+.6,.3)
x=.0
while x<k_:
    tick(x,.3 if x>S['I'] else .2,2400 if int(x*2)%2 else 1900);x+=.5 if x<S['G'] else .25
import musik2 as M2
import musik2 as MU

S_=lambda p,t,g,rate=1.,d=None,aus=.05,ab=0.:add(fx,M2.holen(p,rate,d,aus,ab),max(0,t),g)
fx*=.5

S_('siren-1',0,.3,1.,S['B'],.1,.3);S_('002-whoosh-fast',0,.7);S_('cinematic-drum-big',0,.5,1.,1.);S_('matchstick-1',0,.6)
for A_,B_,g_,o_ in((S['B'],S['C'],.1,2.),(S['C'],S['D'],.16,3.5),(S['D'],S['E'],.1,5.),(S['G'],S['H'],.12,7.),(S['H'],S['I'],.15,1.)):S_('siren-1',A_,g_,1.,B_-A_,.1,o_)
for k in range(int(S['E']/.185)):S_('footstep_concrete_00%d'%(k%3+1) if k%3!=0 else 'footstep_concrete_000',k*.185,.28,1.15)
S_('ding-2',S['B']+.3,.25);S_('003-whoosh-fast',S['E']+.3,.9);S_('siren-1',S['E']+.4,.25,1.1,.9,.4,1.)
S_('*tire-screech',S['G'],.4,1.1,.5);S_('car_horn-1',S['G']+.02,.3);S_('door-close' if 0 else '*-door-close',S['I']+.02,.6)
S_('*tire-screech',k_+.05,.5,1.,.5);S_('006-whoosh-slow',k_+.55,1.);S_('impactMetal_heavy_001',k_+.58,.6);S_('wind-1',k_+.7,.3,1.,1.3,.2)
for q in range(3):S_('cinematic-drum-big',k_+q*(ls-k_)/3,.6,1.,.7)
S_('riser-1s-strong',ls-1.,.7)
S_('splash-1',ls-.02,1.);S_('splash-3',ls+.12,.8,.8);S_('props-splash',ls,.9);S_('impact-deep-hard',ls,.8);S_('hiss-1',ls+.3,.8,1.,.9,.3);S_('hiss-2',ls+.5,.5,.8,.7,.3)
S_('bubbles-1',ls+.5,.5);S_('bubbles-2',S['M']+.1,.25);S_('ocean_wave-1',ls+.6,.14,1.,min(4.5,S['END']-ls-.6),.5)
S_('duck-1',S['O']+.18,.8);S_('duck-2',S['O']+.62,.6);S_('drip-1',S['N']+.05,.5)
for z in(.9,3.1,5.4,8.9):S_('firework-%d'%(int(z)%4+1),z,.13,1.,1.2,.3)
S_('firework-2',S['O']+.1,.22,1.,1.,.3)
ST2=[(M2.rim(),en('g1')+.03,1.),(M2.rim(),en('j3')+.04,1.)]
seg_=[(0,S['B'],2),(S['B'],S['F'],1),(S['G'],S['H'],1),(S['H'],S['K'],1),(S['K'],S['L']-.45,3)]
bl=[(0,S['F']),(S['G'],S['L']-.45)]
ML=np.zeros(N);MR=np.zeros(N)
def stufe(t):
    for x,y,z in seg_:
        if x-.01<=t<y-.01:return z
    return 0
for x,y in bl:
    l,r,_=MU.musik(S['END'],lambda t,x=x,y=y:stufe(t) if x-.01<=t<y-.01 else 0,anfang=x,dur=[]);n=min(N,len(l));ML[:n]+=l[:n];MR[:n]+=r[:n]
def bl_(n,d,t,g=1.):
    x=MU.brass(MU.A(n),d,g)+.6*MU.brass(MU.A(n-12),d,g);i=int(t*sr);x=x[:max(0,N-i)];ML[i:i+len(x)]+=x;MR[i:i+len(x)]+=x
for z_,t_,g_2 in ST2:
    i_=int(t_*sr);z_=z_[:max(0,N-i_)];ML[i_:i_+len(z_)]+=z_[:,0]*g_2;MR[i_:i_+len(z_)]+=z_[:,1]*g_2
def ec(x,wet,dec):
    ir=bp(nz(.35)*np.exp(-tt(.35)*dec),300,4500);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"bo/vo/{k}.wav");r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*(.19/r)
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
sf.write('bo/mix3.wav',np.clip(o,-1,1),sr);sf.write('bo/mus3.wav',np.stack([ML,MR],1)*.3,sr);sf.write('bo/fxx3.wav',fx*.4,sr)
g_=lambda z,a,b:round(float(20*np.log10(np.sqrt((z[int(a*sr):int(b*sr)]**2).mean())+1e-6)),1)
for x,y,z in seg_:print(round(x,1),z,'Mus',g_(ML*.3,x,y),'Fx',g_(fx*.4,x,y),'Stimme',g_(vo*1.5,x,y))
import os;os.makedirs('t2/be',exist_ok=True);mm=o.mean(1)
for k,(t,d) in T.items():sf.write(f't2/bo/{k}.wav',np.concatenate([np.zeros(14000),mm[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
