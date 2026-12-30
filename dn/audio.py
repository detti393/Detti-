import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","dn/web/tl.json")
mid=src[src.index("def drill"):src.index("add(fx,drill(S['B']-.15,31)")]
exec(head+mid)
bpm=172;bt=60/bpm;K,C,Hh,Ho=kick(),clap(),hat(),hat(1);root=[43.65,43.65,51.91,38.89]
mel=[0,None,0,3,None,0,7,None,8,None,7,3,None,5,3,-2]
def engine(d,f0,f1,g=1.):
    t=tt(d);f=np.linspace(f0,f1,len(t))*(1+.012*np.sin(t*31));p=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(p*k+k)/k**.8 for k in(1,2,3,4,6))+.4*lp(nz(d),1500);return fade(lp(np.tanh(x*.9),2300),.04,.06)*g
def wind(d):return fade(bp(nz(d),250,1800)*(1+.3*np.sin(tt(d)*6)),.08,.1)*.55

def seg(a,b):return S[b]-S[a]
def horn2(d):t=tt(d);return fade(lp(sum(np.sign(np.sin(2*np.pi*f*t)) for f in(392,494)),3000)*.4,.008,.03)


en=lambda k:T[k][0]+T[k][1]
goal=S['I2']+1.49
mute=[(S['I2']+.33,S['I2']+1.2),(goal,S['M']),]
q=lambda t:any(a-.02<=t<b-.02 for a,b in mute)
def pb(f,d):
    t=tt(d);fr=f*(1+.5*np.exp(-t*60));p=2*np.pi*np.cumsum(fr)/sr;x=np.sin(p)+.5*np.sin(2*p)*np.exp(-t*9)+.35*(((p/(2*np.pi))%1)-.5)*np.exp(-t*14);return fade(np.tanh(x*1.6)*np.exp(-t*3.4),.004,.04)*.75
def pizz(f,d=.28):t=tt(d);return fade((np.sin(2*np.pi*f*t+1.5*np.sin(2*np.pi*f*t)*np.exp(-t*24))+.3*np.sin(4*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*10),.003,.05)*.5
def snap():return (bp(nz(.13),1100,5200)*np.exp(-tt(.13)*30)+.4*bp(nz(.13),1100,5200)*np.exp(-np.abs(tt(.13)-.014)*120))*1.1
sk=lambda:(lambda t:np.sin(2*np.pi*(47*t+3.4*(1-np.exp(-t*36))))*np.exp(-t*9.5))(tt(.3))

def turbo(d,a=2200,b_=5200):t=tt(d);f=np.linspace(a,b_,len(t));return fade(np.sin(2*np.pi*np.cumsum(f)/sr)*.12,.05,.05)
def bov():return bp(nz(.22),2500,8500)*np.exp(-tt(.22)*13)*.8
def skid(d):t=tt(d);x=sum(np.sin(2*np.pi*np.cumsum(f*(1+.02*np.sin(t*43+f))) /sr) for f in(930,1240,1710));return fade(bp(np.tanh(x+nz(d)*1.2),700,4500),.03,.12)*.45
def siren(d):t=tt(d);f=np.where((t*1.35)%1<.5,440,585);p=2*np.pi*np.cumsum(f)/sr;return fade(lp(np.sign(np.sin(p))+.4*np.sin(2*p),2400)*.4,.02,.1)
def spark(t0,n=22,g=.35):
    for z in rg.uniform(0,.9,n):add(fx,hp(nz(.014),3000)*np.exp(-tt(.014)*280),t0+z,g)
def fly(d,pk,f0=300,f1=150):
    t=tt(d);k=1/(1+np.exp((t-pk)*30));f=f1+(f0-f1)*k;p=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(p*m)/m**.7 for m in(1,2,3,5))+.8*lp(nz(d),2500);e=1/(1+((t-pk)/.09)**2);return np.tanh(x)*e

def lead(f,d=.15):t=tt(d);x=sum(np.sign(np.sin(2*np.pi*f*k_*t))for k_ in(1,1.006));return fade(lp(x,3200)*np.exp(-t*9)*.22,.003,.03)
R_=[55.,55.,65.4,49.]
ml=[0,0,12,0,0,10,0,8,0,0,7,0,8,10,12,15]
for b_ in range(int(S['END']/bt)+1):
    t=b_*bt
    if t>S['END']-.02:break
    if q(t):continue
    late=t>=S['H'];add(mus,sk(),t,.95)
    if b_%2:add(mus,snap(),t,.6)
    if late and b_%2==0:add(mus,sk(),t+bt*.5,.6)
    for s_ in range(4):
        u=t+s_*bt/4
        if q(u):continue
        add(mus,pb(R_[(b_//4)%4]*(2 if s_==2 else 1),bt*.24),u,.55);add(mus,hat(1 if s_==2 else 0),u,(.2,.1,.26,.12)[s_])
        if s_%2==0:n=ml[(b_*2+s_//2)%16];add(mus,lead(220*2**((n+(2 if late else 0))/12)),u,.24 if late else .17)
def heart(t0):
    for d_,g in((0,1.),(.13,.7)):add(fx,boom(.22,48),t0+d_,g)
def rumble(a_,b_,g):d=b_-a_;t=tt(d);add(fx,fade(lp(nz(d),170)*2.6*(1+.5*np.sin(2*np.pi*3.3*t)),.05,.05),a_,g)
def roar(d=.9,f=70):t=tt(d);fr=f*(1+.35*np.sin(np.pi*t/d))*(1+.05*np.sin(2*np.pi*27*t));p=2*np.pi*np.cumsum(fr)/sr;x=sum(np.sin(p*k_)/k_**.6 for k_ in range(1,9));return fade(lp(np.tanh((x+nz(d)*.7)*(1+.5*np.sin(2*np.pi*31*t))),1700),.06,.25)*.8
def steps(a_,b_,g=.26):
    t=a_
    while t<b_:add(fx,bp(nz(.05),180,1600)*np.exp(-tt(.05)*60),t,g*2);t+=.165
def metal(d=.5,f=310):t=tt(d);return sum(np.sin(2*np.pi*f*r_*t)*np.exp(-t*(5+i*2)) for i,r_ in enumerate((1,1.51,2.27,3.1,4.6)))*.4+bp(nz(d),800,5000)*np.exp(-t*20)
def squish():t=tt(.4);return bp(nz(.4),250,1900)*np.exp(-t*10)*(1+.6*np.sin(2*np.pi*24*t))*1.4
def scream(d):return 0
rumble(0,S['B'],.5);rumble(S['B'],S['C'],.25);rumble(S['C'],S['D'],.5);rumble(S['F'],S['I2'],.45);rumble(S['N'],S['END'],.55)
add(fx,roar(1.1),.0,.75);add(fx,roar(.8,60),S['A2'],.6);add(fx,boom(1.2,36),0,1.);steps(0,S['C']);steps(S['C']+.1,S['D']);steps(S['D'],S['E']);steps(S['F'],S['G']);steps(S['I'],S['I2']+.3)
for z in(.35,.9,1.35):add(fx,metal(.5,250+z*60),z,.35)
add(fx,whoosh(.3,300,6000,.6),S['A2']-.12,.5);add(fx,ding(1046),S['B']+.35,.3);add(fx,ding(1568),S['B']+.47,.3)
for z in(.30,.98):add(fx,whoosh(.35,400,3500,.5),S['C']+z-.1,.5)
for z in(.74,1.42,1.95,2.03):add(fx,metal(.7,190),S['C']+z,.7);add(fx,boom(.7,42),S['C']+z,.8)
for z in(.1,.62,1.14):add(fx,whoosh(.3,300,2600,.5),S['D']+z,.45);add(fx,boom(.2,95),S['D']+z+.3,.4)
add(fx,lp(nz(S['F']-S['D']),600)*(1+.6*np.sin(2*np.pi*5*tt(S['F']-S['D'])))*.8,S['D'],.25)
for k in range(9):add(fx,pop(170+rg.integers(0,160)),S['D']+k*.52,.35)
for k in range(4):heart(S['E']+.1+k*.46)
add(fx,roar(1.2,75),S['E']+.9,.6);add(fx,whoosh(.4,300,3000,.7),S['E2']+.3,.5);add(fx,roar(.8,60),S['E2']+.45,.6)
for z in(.12,.5,.85,1.2,1.62,1.95,2.2):
    t=tt(.4);add(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(1300,420,len(t)))/sr))*.3,S['F']+z-.4,.4);add(fx,squish(),S['F']+z,.6);add(fx,boom(.6,48),S['F']+z,.75)
add(fx,boom(.35,70),S['G']+.36,.9);add(fx,skid(.35),S['G']+.3,.3);add(fx,roar(1.2,72),S['G']+.5,.7)
for k in range(5):heart(S['G2']-.1+k*.36)
add(fx,roar(1.1,82),S['G2']+.7,.65);add(fx,hp(nz(.4),1500)*np.linspace(0,1,int(.4*sr))**2,S['H']-.1,.4);add(fx,boom(1.2,38),S['H']+.28,1.1)
d=S['I']-S['H']-.28;t=tt(d);x=lp(nz(d),900)*2.2+bp(nz(d),900,4500)*.7;add(fx,fade(np.tanh(x)*(.8+.2*np.sin(t*60)),.02,.1),S['H']+.28,.55);add(fx,turbo(d,900,3600),S['H']+.28,.6);add(fx,whoosh(1.0,250,5000,.4),S['H2']+.42,.7);add(fx,metal(.4,420),S['H2']+1.52,.5)
for k in range(4):t=tt(.16);add(fx,lp(np.sign(np.sin(2*np.pi*880*t)),3000)*.35*np.exp(-t*6),S['I']+k*.28,.4)
d=goal-S['I'];t=tt(d);add(fx,fade(bp(np.sign(np.sin(2*np.pi*(62+6*t)*t)),100,1200))*.4,S['I'],.35)
add(fx,skid(.6),S['I2']+.28,.4)
for k in range(3):heart(S['I2']+.36+k*.3)
t=tt(.85);add(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(130,44,len(t)))/sr))*.7,S['I2']+.35,.6);add(fx,whoosh(.25,300,7000,.9),S['I2']+1.2,.8)
add(fx,metal(1.3,140),goal,1.3);add(fx,boom(1.6,30),goal,1.4)
def pant(t0,g=.3):
    for k in range(2):add(fx,bp(nz(.16),900,3800)*np.sin(np.pi*tt(.16)/.16)**1.3,t0+k*.21,g)
pant(S['J']+.12);pant(S['J']+.55);add(fx,ding(2093),S['K']+.02,.35);add(fx,ding(2637),S['K']+.14,.3)
add(fx,lp(nz(S['L']-S['K']),220),S['K'],.1)
for h in(.05,.32,.56):add(fx,metal(.9,150),S['M']+h,1.2);add(fx,boom(.8,36),S['M']+h,1.2)
add(fx,boom(1.4,31),S['N'],1.4);x=nz(.9);add(fx,(lp(x,900)*2+bp(x,900,4500)*.6)*np.exp(-tt(.9)*4),S['N'],.9);add(fx,roar(.95,74),S['N']+.05,.8);steps(S['N'],S['END'])
def ec(x,wet,dec):
    ir=bp(nz(.6)*np.exp(-tt(.6)*dec),300,4500);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"dn/vo/{k}.wav");r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*((.235 if k in("l1","l7","l4","j4") else .2)/r);e=np.sqrt(np.maximum(1e-9,lp(x**2,14)));x=x*np.minimum(1,(.2/np.maximum(e,1e-4))**.5)
    x=ec(x,.16 if k in('l1','l4','j3','l7','j7','l8','o1') else .08,9);add(vo,x,t,1.)
env=np.sqrt(np.maximum(0,lp(vo**2,6)));du=1/(1+34*env)
o=vo*1.75+(mus*.36+fx*.46)*du;pk=np.abs(o);th=.8;o=np.where(pk>th,np.sign(o)*(th+(1-th)*np.tanh((pk-th)/(1-th))),o)
w=.1*(hp(mus,1500)+hp(fx,1500)*.6)*du;sf.write('dn/mix.wav',np.clip(np.stack([o+np.roll(w,190),o+np.roll(w,520)],1),-1,1),sr)
import os;os.makedirs('t2/dn',exist_ok=True)
for k,(t,d) in T.items():sf.write(f't2/dn/{k}.wav',np.concatenate([np.zeros(14000),o[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
