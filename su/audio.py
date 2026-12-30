import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","su/web/tl.json")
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
goal=S['G']
mute=[(S['F2']+.5,goal),(goal,S['H2']+.34)]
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
    late=t>=S['E2'];add(mus,sk(),t,.95)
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

def motor(d,f0=150,f1=150,g=1.):
    t=tt(d);f=np.linspace(f0,f1,len(t))*(1+.012*np.sin(2*np.pi*5.5*t));p=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(p*k_)/k_**.75 for k_ in(1,2,3,4,6,8))*.5+bp(nz(d),500,4200)*.9+np.sin(p*7.02)*.18;return fade(np.tanh(x*.9)*(.85+.15*np.sin(2*np.pi*23*t)),.03,.05)*g
def clack():return bp(nz(.05),700,4200)*np.exp(-tt(.05)*70)*1.2
def slurp(d=.32):t=tt(d);f=300*2**(t/d*2.4);return fade(np.sin(2*np.pi*np.cumsum(f)/sr)*.35+bp(nz(d),600,5000)*(t/d)**2*.7,.02,.02)
def rat(a_,b_,g=.22,n=7):
    for z in rg.uniform(a_,b_,int((b_-a_)*n)):add(fx,clack(),z,g);
    for z in np.arange(a_+.2,b_-.3,.62):add(fx,slurp(),z,g*1.2)
add(fx,motor(S['B'],145,170),0,.34);add(fx,motor(S['C']-S['B'],150,150),S['B'],.14);add(fx,motor(S['D']-S['C'],160,175),S['C'],.32);add(fx,motor(S['E']-S['D'],165,215),S['D'],.42);add(fx,motor(S['F']-S['E'],185,150),S['E'],.24);add(fx,motor(goal+.1-S['F'],140,265)*np.linspace(.35,1,int((goal+.1-S['F'])*sr)),S['F'],.5)
rat(0,S['B']);rat(S['C'],S['E'],.25,8);rat(S['F2'],goal,.28,10)
add(fx,roar(1.2,80),.0,.7);add(fx,boom(1.,38),0,1.);add(fx,roar(.8,66),S['A2'],.5);steps(0,S['D']);add(fx,whoosh(.3,300,6000,.6),S['A2']-.12,.5);add(fx,ding(1046),S['B']+.5,.3);add(fx,ding(1568),S['B']+.62,.3)
for z in(.2,.62):add(fx,boom(.2,95),S['C']+z,.45)
add(fx,clack(),S['C']+.72,1.);t=tt(.35);add(fx,fade(np.sin(2*np.pi*np.cumsum(700+500*np.sin(2*np.pi*9*t))/sr)*np.exp(-t*5))*.6,S['C']+.74,.6)
for k in range(3):add(fx,boom(.18,110),S['C']+1.05+k*.2,.4)
add(fx,whoosh(.5,300,5000,.8),S['D']-.15,.8);add(fx,roar(1.3,86),S['D']+.3,.45)
for k in range(8):heart(S['D']+.15+k*.46)
x=bp(nz(.35),1500,7500)*(1+np.sign(np.sin(2*np.pi*46*tt(.35))))*.5;add(fx,fade(x),S['D2']+.04,1.);add(fx,slurp(.5),S['D2']+.3,.7);add(fx,pop(260),S['D2']+.82,.8);add(fx,whoosh(.35,300,3000,.7),S['D3']+.6,.6);add(fx,boom(.3,80),S['D3']+1.05,.7)
add(fx,boom(.25,90),S['E']+.45,.7);add(fx,engine(S['E2']-S['E'],70,110),S['E'],.25);d=S['F']-S['E2'];add(fx,engine(d,150,340),S['E2'],.38);add(fx,skid(.35),S['E2'],.4);add(fx,turbo(d,1200,4600),S['E2'],.6);add(fx,boom(.8,42),S['E2'],.8);add(fx,whoosh(1.,250,5000,.4),S['E2']+.62,.7)
add(fx,boom(.3,75),S['F']+.02,.8)
for k in range(7):t=tt(.17);add(fx,fade(bp(np.sign(np.sin(2*np.pi*(210+20*k)*(1+.2*t)*t)),300,2600)*np.exp(-t*7))*.5,S['F']+.2+k*.42,.4)
for k in range(6):heart(S['F2']+.1+k*.32)
d=goal-S['F2'];t=tt(d);add(fx,(np.sin(2*np.pi*np.cumsum(220*2**(t/d*2.6))/sr)*.3+hp(nz(d),2500)*.25)*(t/d)**2,S['F2'],.7)
t=tt(.3);add(fx,np.sin(2*np.pi*np.cumsum(240+900*t/.3)/sr)*np.exp(-t*9),goal+.02,1.4);add(fx,boom(.7,48),goal+.02,1.);add(fx,motor(.75,230,18)*np.linspace(1,.1,int(.75*sr)),goal+.1,.5)
for i,n in enumerate((0,4,7,12)):add(fx,ding(784*2**(n/12)),goal+.88+i*.09,.28)
add(fx,whoosh(.34,100,1500,.9),S['H'],.7);add(fx,boom(1.8,26),S['H']+.31,1.6);add(fx,bp(nz(.6),150,1800)*np.exp(-tt(.6)*7),S['H']+.31,.7)
for k in range(7):add(fx,clack(),S['H']+.4+k*.07,.25)
add(fx,whoosh(.34,200,3000,.9),S['H2'],.6);add(fx,boom(.6,55),S['H2']+.33,1.2);add(fx,bp(np.sign(np.sin(2*np.pi*100*tt(.35)))*nz(.35),1500,8000)*np.exp(-tt(.35)*8),S['H2']+.34,.8);add(fx,motor(S['I']-S['H2']-.36,30,165),S['H2']+.36,.5)
d=S['END']-S['I'];add(fx,motor(d,165,175),S['I'],.42);rat(S['I'],S['END']);add(fx,roar(1.3,84),S['I'],.8);steps(S['I'],S['END'])
def ec(x,wet,dec):
    ir=bp(nz(.6)*np.exp(-tt(.6)*dec),300,4500);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"su/vo/{k}.wav");r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*((.235 if k in("l1","l7","j3","l6") else .2)/r);e=np.sqrt(np.maximum(1e-9,lp(x**2,14)));x=x*np.minimum(1,(.2/np.maximum(e,1e-4))**.5)
    if k=='o1':x=ec(x,.5,4)
    x=ec(x,.16 if k in('l1','j2','j3','l6','j6','o1','j7') else .08,9);add(vo,x,t,1.)
env=np.sqrt(np.maximum(0,lp(vo**2,6)));du=1/(1+34*env)
o=vo*1.75+(mus*.36+fx*.46)*du;pk=np.abs(o);th=.8;o=np.where(pk>th,np.sign(o)*(th+(1-th)*np.tanh((pk-th)/(1-th))),o)
w=.1*(hp(mus,1500)+hp(fx,1500)*.6)*du;sf.write('su/mix.wav',np.clip(np.stack([o+np.roll(w,190),o+np.roll(w,520)],1),-1,1),sr)
import os;os.makedirs('t2/dn',exist_ok=True)
for k,(t,d) in T.items():sf.write(f't2/su/{k}.wav',np.concatenate([np.zeros(14000),o[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
