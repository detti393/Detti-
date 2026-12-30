import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","nj2/web/tl.json")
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
mute=[(S['H'],S['END'])]
q=lambda t:any(a-.02<=t<b-.02 for a,b in mute)
def pb(f,d):
    t=tt(d);fr=f*(1+.5*np.exp(-t*60));p=2*np.pi*np.cumsum(fr)/sr;x=np.sin(p)+.5*np.sin(2*p)*np.exp(-t*9)+.35*(((p/(2*np.pi))%1)-.5)*np.exp(-t*14);return fade(np.tanh(x*1.6)*np.exp(-t*3.4),.004,.04)*.75
def pizz(f,d=.28):t=tt(d);return fade((np.sin(2*np.pi*f*t+1.5*np.sin(2*np.pi*f*t)*np.exp(-t*24))+.3*np.sin(4*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*10),.003,.05)*.5
def snap():return (bp(nz(.13),1100,5200)*np.exp(-tt(.13)*30)+.4*bp(nz(.13),1100,5200)*np.exp(-np.abs(tt(.13)-.014)*120))*1.1
sk=lambda:(lambda t:np.sin(2*np.pi*(47*t+3.4*(1-np.exp(-t*36))))*np.exp(-t*9.5))(tt(.3))
R_=[49.,49.,58.27,43.65];BL=[0,None,None,0,None,12,None,0,None,7,None,0,10,None,7,None]
ml=[12,None,15,None,None,14,12,None,None,None,7,None,10,None,None,None, 12,None,15,None,None,19,17,None,15,None,14,None,None,12,None,None]
hot=[(0,S['A2']),(S['D'],S['E']),(S['F'],S['H']+.75)]
for b_ in range(int(S['END']/bt)+1):
    t=b_*bt
    if t>S['END']-.3:break
    f_=any(x-.02<=t<y for x,y in hot)
    if not q(t):
        add(mus,sk(),t,.85 if f_ else .65)
        if b_%2:add(mus,snap(),t,.55)
    for s_ in range(4):
        u=t+s_*bt/4;i=(b_*4+s_)%16
        if q(u) or u>S['END']-.2:continue
        n=BL[i]
        if n is not None:add(mus,pb(R_[(b_//4)%4]*2**(n/12),bt*.42),u,.62)
        add(mus,hat(1 if s_==2 and f_ else 0),u,(.24,.09,.26,.12)[s_])
        m=ml[(b_*4+s_)%32]
        if m is not None:add(mus,pizz(392*2**((m-12)/12)),u,.3 if f_ else .2)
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
add(fx,fly(.8,.3),0,1.);add(fx,engine(.62,200,330),0,.5);add(fx,skid(.4),.05,.4);add(fx,boom(1.2,36),.05,.9);add(fx,turbo(.6),0,.8)
x=.0
while x<S['H']+.7:
    late=x>S['F'];tick(x,.3 if not late else .42,2400 if int(x*2)%2 else 1900);x+=.5 if x<S['D'] else .25
for z in np.arange(.8,S['H'],1.35):fwk(z+rg.uniform(-.2,.2),.16);whist(z-.55,.5,.05)
add(fx,whoosh(.3,300,6000,.6),S['A2']-.12,.5);cab(S['B'],S['D'],.12);add(fx,bp(nz(.12),900,3500)*np.exp(-tt(.12)*20),S['B'],.4)
add(fx,engine(.5,230,190),S['C'],.35);add(fx,skid(.4),S['C']+.15,.4);add(fx,horn2(.09),S['C']+.5,.3);add(fx,horn2(.16),S['C']+.64,.3)
add(fx,whoosh(.4,200,6000,.8),S['D']-.12,.7);add(fx,fly(.8,.29,380,160),S['D'],1.3);add(fx,hp(nz(.08),2500)*np.exp(-tt(.08)*50),S['D']+.26,1.);add(fx,boom(.9,40),S['D']+.27,.8)
for k in range(3):add(fx,pop(900+k*140),S['D']+.42+k*.08,.4)
add(fx,(lambda t:fade(np.sin(2*np.pi*np.cumsum(np.linspace(900,300,len(t)))/sr))*.3)(tt(.3)),T['p2'][0]-.14,.5)
f=S['F'];add(fx,engine(.44,220,380),f,.8);add(fx,turbo(1.2,2000,5400),f,.9);b0=f+.42;add(fx,boom(1.7,32),b0,1.3);add(fx,bp(nz(1.),500,4000)*np.exp(-tt(1.)*4),b0,.6);add(fx,engine(.95,380,300),b0,.5)
g=S['G'];add(fx,fade(bp(nz(S['H']-g),900,5000)*.5,.08,.08),g,.45);add(fx,engine(S['H']-g,260,320),g,.2);whist(g,.9,.2);o2=en('j2');add(fx,turbo(.6,1800,5600),o2,1.);add(fx,fly(.75,.4,420,190),o2,1.2)
h=S['H'];L_=S['I']-h
for k in range(3):tick(h+.02+k*.25,.9,3000)
add(fx,bell(),h+.75,1.2);add(fx,bell(196),h+1.3,.9);add(fx,boom(1.3,30),h+.75,1.2)
t=tt(L_);add(fx,fade(np.sin(2*np.pi*np.cumsum(180*2**(t/L_*3)*(1+.03*np.sin(2*np.pi*9*t)))/sr)*.3+bp(nz(L_),400,6000)*(t/L_)*.6),h,.6)
r=h+.75+(L_-.75)*.42;t=tt(.35);add(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(420,140,len(t)))/sr)+.4*np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(420,140,len(t)))/sr)))*.4,r,.8)
z=S['I'];add(fx,whoosh(.3,300,7000,.8),z-.1,.8);add(fx,skid(.65),z+.12,1.);add(fx,boom(.5,55),z+.5,.8);add(fx,engine(.5,300,70),z,.6);fwk(z+.5,.35)
for k in range(5):add(fx,ding(1046*2**([0,4,7,12,16][k]/12)),T['j3'][0]-.1+k*.07,.22)
t=tt(.4);fr=np.cumsum(np.linspace(900,3,len(t)))/sr;add(fx,fade(bp(nz(.4),500,3500)*np.sin(np.pi*t/.4)*1.1),S['J']-.02,.6)
add(fx,lp(nz(S['L']-S['K']),500)*.6,S['K'],.12)
for k in range(5):add(fx,bp(nz(.04),3800,5200)*np.exp(-tt(.04)*60),S['K']+.22+k*.1,.22)
t=tt(.16);add(fx,sum(np.sin(2*np.pi*130*k*t)/k for k in(1,2,3))*np.exp(-t*12),en('j4')+.08,1.);add(fx,boom(.5,60),en('j4')+.08,.8)
add(fx,bp(nz(.06),800,3500)*np.exp(-tt(.06)*50),S['L']+.2,1.);v=S['END']-S['L']
for i,n in enumerate(()):add(fx,fade(lp(np.sign(np.sin(2*np.pi*233*2**(n/12)*(1+(.012*np.sin(2*np.pi*6*tt(.2)) if i==3 else 0))*tt(.2))),1500)*.5,.01,.04),S['L']+.12+i*.2,.45)
import musik as MU
ST={}
seg_=[(0,S['A2'],3),(S['A2'],S['C2'],1),(S['D'],S['E'],3),(S['E'],T['p2'][0]-.05,1),(S['F'],S['G'],3),(S['G'],T['j2'][0]-.05,2),(T['j2'][0]-.05,en('j2'),1),(en('j2'),S['H'],3),(S['I'],T['j3'][0]-.1,3),(T['j3'][0]-.1,S['J']-.05,1)]
bl=[(0,S['C2']),(S['D'],T['p2'][0]-.05),(S['F'],S['H']),(S['I'],S['J']-.05)]
ML=np.zeros(N);MR=np.zeros(N)
def stufe(t):
    for x,y,z in seg_:
        if x-.01<=t<y-.01:return z
    return 0
for x,y in bl:
    l,r,_=MU.musik(S['END'],lambda t,x=x,y=y:stufe(t) if x-.01<=t<y-.01 else 0,anfang=x,dur=[(S['I'],S['END'])]);n=min(N,len(l));ML[:n]+=l[:n];MR[:n]+=r[:n]
def bl_(n,d,t,g=1.):
    x=MU.brass(MU.A(n),d,g)+.6*MU.brass(MU.A(n-12),d,g);i=int(t*sr);x=x[:max(0,N-i)];ML[i:i+len(x)]+=x;MR[i:i+len(x)]+=x
for i,n in enumerate((-4,-5,-6,-7)):bl_(n,.17 if i<3 else .3,S['L']+.1+i*.19,.8)
def ec(x,wet,dec):
    ir=bp(nz(.35)*np.exp(-tt(.35)*dec),300,4500);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"nj2/vo/{k}.wav");r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*(.19/r)
    add(vo,ec(x,.05 if k!='j4' else .02,14),t,1.)
e=np.sqrt(np.maximum(0,lp(vo**2,5)));e=np.minimum(1,e/.09)
for a_ in range(1):
    k_=int(.05*sr);e=np.maximum(e,np.concatenate([e[k_:],np.zeros(k_)]))
dm=1-.66*e;df=1-.62*e
from scipy.signal import sosfiltfilt
mk=lambda x:x-.35*e*bp(x,900,4200)
w=.12*hp(fx,1500)*df
o=np.stack([vo*1.5+mk(ML)*.48*dm+fx*.26*df+np.roll(w,190),vo*1.5+mk(MR)*.48*dm+fx*.26*df+np.roll(w,520)],1)
pk=abs(o).max(1);th=.8;gn=np.where(pk>th,(th+(1-th)*np.tanh((pk-th)/(1-th)))/np.maximum(pk,1e-6),1.);o=o*gn[:,None]
sf.write('nj2/mix.wav',np.clip(o,-1,1),sr);sf.write('nj2/mus.wav',np.stack([ML,MR],1)*.3,sr);sf.write('nj2/fxx.wav',fx*.4,sr)
g_=lambda z,a,b:round(float(20*np.log10(np.sqrt((z[int(a*sr):int(b*sr)]**2).mean())+1e-6)),1)
for x,y,z in seg_:print(round(x,1),z,'Mus',g_(ML*.3,x,y),'Fx',g_(fx*.4,x,y),'Stimme',g_(vo*1.5,x,y))
import os;os.makedirs('t2/nj2',exist_ok=True);mm=o.mean(1)
for k,(t,d) in T.items():sf.write(f't2/nj2/{k}.wav',np.concatenate([np.zeros(14000),mm[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
