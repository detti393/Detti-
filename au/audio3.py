import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","au/web/tl.json")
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

h=S['H'];z0=S['E']+.2;add(fx,engine(h-z0,62,92)*np.linspace(.1,1,int((h-z0)*sr)),z0,.9);add(fx,engine(h+.55-h+.05,110,300),h,.9);add(fx,turbo(.9,1800,4600),h,.7);add(fx,engine(S['I']-h-.55,300,240),h+.55,.55)
add(fx,engine(S['END']-S['M'],140,300)*np.linspace(1,.15,int((S['END']-S['M'])*sr)),S['M'],.5)
import musik2 as M2
import musik2 as MU

S_=lambda p,t,g,rate=1.,d=None,aus=.05,ab=0.:add(fx,M2.holen(p,rate,d,aus,ab),max(0,t),g)
fx*=.5

for A_,B_,g_ in((0,S['B'],.34),(S['B'],S['C'],.5),(S['C'],S['F'],.28),(S['F'],h+.6,.22),(S['J'],S['J']+1.,.4)):S_('campfire-1',A_,g_,1.,B_-A_,.1,.4)
S_('siren-1',0,.16,.95,S['B'],.2,1.);S_('siren-1',S['C'],.1,.95,S['E']-S['C'],.3,4.);S_('helicopter-1',0,.16,1.,min(3.9,S['C']),.3)
S_('035-explosion',0,.9);S_('cinematic-drum-big',0,.7,1.,1.4)
for i_,q_ in enumerate((.5,1.15,1.9,3.1,4.2,4.75,5.6,6.2)):S_('firework-%d'%(i_%4+1),q_,.3,1.+.05*(i_%3),1.,.3)
S_('034-explosion',en('p1')-.02,1.);S_('*-glass-break',en('p1')+.1,.35);S_('ground_slam-1',en('p1'),.6)
S_('heartbeat-1',S['E'],.5,1.,2.1,.2);S_('car_start-1',S['E']+.5,.35,.85,2.);S_('006-whoosh-slow',S['F']-.2,.6)
S_('riser-1s-strong',h-.45,.8);S_('*tire-screech',h-.05,.6,.95,.6);S_('car_crash-1',h+.53,1.);S_('035-explosion',h+.55,1.);S_('impactWood_heavy_002',h+.56,1.);S_('cinematic-slam-massive',h+.54,.9,1.,1.9);S_('clang-2',h+.95,.3);S_('001-whoosh-fast',h+1.0,.9)
S_('siren-1',S['I'],.42,1.,S['J']-S['I']+.6,.6,.3);S_('car_horn-1',S['I']+1.15,.45,.62,.8)
S_('spray-1',S['J'],.8,1.,1.5,.3);S_('water_flow-1',S['J'],.5,1.,1.6,.4);S_('hiss-1',S['J']+.3,.6,1.,1.2,.4);S_('cinematic-notification-success' if 0 else 'notification-success-sparkle',S['J']+.9,.35)
S_('cinematic-drum-big',en('j2')+.06,1.,1.,1.6);S_('034-explosion',en('j2')+.06,.25)
S_('firework-2',S['M']+.2,.28,1.,1.,.3);S_('firework-4',S['M']+.6,.25,1.,.9,.3);S_('car_start-1',S['M']-.1,.3,1.3,1.)
import musik3 as M3
from scipy.ndimage import uniform_filter1d
sosfiltfilt_=lambda x:uniform_filter1d(x,int(.6*sr))
d_=M3.drama(S['END'],[(0,S['C'],'druck'),(S['C'],en('p1')-.02,'druck'),(S['D'],S['E'],'druck'),(S['E'],S['F'],'warten'),(S['F'],h,'held'),(h+.55,S['J']+.9,'voll'),(S['J']+.9,en('j2')+.06,'sanft'),(en('j2')+.06,S['END']-.15,'voll')])
ML=np.zeros(N);MR=np.zeros(N);n_=min(N,len(d_));ML[:n_]=d_[:n_,0]*2.6;MR[:n_]=d_[:n_,1]*2.6
# Musik laeuft immer: leise Stellen sanft anheben (max. 14 dB)
_q=np.sqrt(np.maximum(1e-12,sosfiltfilt_(ML**2+MR**2)));_g=np.clip(.3/_q,1,5.);_g=np.maximum(0,sosfiltfilt_(_g));ML*=_g;MR*=_g
seg_=[(0,S['C'],0),(S['E'],S['F'],0),(S['F'],h,0),(h+.55,S['J'],0),(S['K'],S['L'],0),(S['M'],S['END'],0)]
def ec(x,wet,dec):
    ir=bp(nz(.35)*np.exp(-tt(.35)*dec),300,4500);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"au/vo/{k}.wav");r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*(.19/r)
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
sf.write('au/mix3.wav',np.clip(o,-1,1),sr);sf.write('au/mus3.wav',np.stack([ML,MR],1)*.3,sr);sf.write('au/fxx3.wav',fx*.4,sr)
g_=lambda z,a,b:round(float(20*np.log10(np.sqrt((z[int(a*sr):int(b*sr)]**2).mean())+1e-6)),1)
for x,y,z in seg_:print(round(x,1),z,'Mus',g_(ML*.3,x,y),'Fx',g_(fx*.4,x,y),'Stimme',g_(vo*1.5,x,y))
import os;os.makedirs('t2/be',exist_ok=True);mm=o.mean(1)
for k,(t,d) in T.items():sf.write(f't2/au/{k}.wav',np.concatenate([np.zeros(14000),mm[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
