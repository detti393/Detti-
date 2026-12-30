import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","a8/web/tl.json")
mid=src[src.index("def drill"):src.index("add(fx,drill(S['B']-.15,31)")]
exec(head+mid)
bpm=135;bt=60/bpm;K,C,Hh,Ho=kick(),clap(),hat(),hat(1);root=[43.65,43.65,51.91,38.89]
mel=[0,None,0,3,None,0,7,None,8,None,7,3,None,5,3,-2]
def engine(d,f0,f1,g=1.):
    t=tt(d);f=np.linspace(f0,f1,len(t))*(1+.012*np.sin(t*31));p=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(p*k+k)/k**.8 for k in(1,2,3,4,6))+.4*lp(nz(d),1500);return fade(lp(np.tanh(x*.9),2300),.04,.06)*g
def wind(d):return fade(bp(nz(d),250,1800)*(1+.3*np.sin(tt(d)*6)),.08,.1)*.55

def seg(a,b):return S[b]-S[a]
def horn2(d):t=tt(d);return fade(lp(sum(np.sign(np.sin(2*np.pi*f*t)) for f in(392,494)),3000)*.4,.008,.03)

en=lambda k:T[k][0]+T[k][1]
mute=[(en('g1')-.55,S['C']),(T['g2'][0]+.2,S['D']),(T['g3'][0]-.05,S['H']),(S['J'],S['M']),(S['P']+.0,S['R']+.12)]
q=lambda t:any(a-.02<=t<b-.02 for a,b in mute)
def pb(f,d):
    t=tt(d);fr=f*(1+.5*np.exp(-t*60));p=2*np.pi*np.cumsum(fr)/sr;x=np.sin(p)+.5*np.sin(2*p)*np.exp(-t*9)+.35*(((p/(2*np.pi))%1)-.5)*np.exp(-t*14);return fade(np.tanh(x*1.6)*np.exp(-t*3.4),.004,.04)*.75
def pizz(f,d=.28):t=tt(d);return fade((np.sin(2*np.pi*f*t+1.5*np.sin(2*np.pi*f*t)*np.exp(-t*24))+.3*np.sin(4*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*10),.003,.05)*.5
def snap():return (bp(nz(.13),1100,5200)*np.exp(-tt(.13)*30)+.4*bp(nz(.13),1100,5200)*np.exp(-np.abs(tt(.13)-.014)*120))*1.1
sk=lambda:(lambda t:np.sin(2*np.pi*(47*t+3.4*(1-np.exp(-t*36))))*np.exp(-t*9.5))(tt(.3))
R_=[49.,49.,58.27,43.65];BL=[0,None,None,0,None,12,None,0,None,7,None,0,10,None,7,None]
ml=[12,None,15,None,None,14,12,None,None,None,7,None,10,None,None,None, 12,None,15,None,None,19,17,None,15,None,14,None,None,12,None,None]
hot=[(0,S['B']),(S['D'],S['G2']),(S['M'],S['P']),(S['R'],S['END'])]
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
ticks(S['C'],S['D']);add(fx,engine(seg('C1','D'),190,240),S['C1'],.1);add(fx,horn2(.09),S['C1']+.05,.3);add(fx,horn2(.16),S['C1']+.19,.3);add(fx,ding(660),S['C'],.12)
# D
add(fx,engine(seg('D','E'),205,255),S['D'],.17);add(fx,turbo(seg('D','E')),S['D'],.5);add(fx,bov(),S['D2']-.1,.4);add(fx,ding(1175),en('j1')+.12,.3);add(fx,ding(1568),en('j1')+.24,.3)
# E
add(fx,siren(seg('E','F')),S['E'],.3);add(fx,siren(seg('F','G')),S['F'],.1);add(fx,siren(1.75),S['G'],.16);add(fx,whoosh(.4,200,4000,.8),S['E'],.4)
add(fx,engine(seg('F','G'),215,260),S['F'],.17);add(fx,bov(),en('j2')-.02,.5)
# G
add(fx,engine(.45,240,360),S['G'],.42)
for k in range(9):add(fx,bp(nz(.04),300,2500)*np.exp(-tt(.04)*70),S['G']+.15+k*.028,.6)
b0=S['G']+.42;add(fx,boom(1.6,33),b0,1.1);add(fx,bp(nz(1.),500,4000)*np.exp(-tt(1.)*4),b0,.5)
d=.68;t=tt(d);add(fx,fade(lp(nz(d),500)*1.8+np.sin(2*np.pi*np.cumsum(np.linspace(110,48,len(t)))/sr)*.5),b0+.1,.55);add(fx,whoosh(.16,300,7000,.9),b0+.64,.7);add(fx,fly(.75,.3,340,170),b0+.72,.9);add(fx,skid(.3),S['G2']+.1,.0)
add(fx,fly(.6,.12,250,130),S['G2'],.4);cab(S['G2'],S['H'],.05)
# H
def plane(a,b_,g):add(fx,lp(nz(b_-a),420)*1.7,a,g);add(fx,bp(nz(b_-a),1700,2300)*.35,a,g*.6)
plane(S['H'],S['I'],.4);plane(S['I'],S['J'],.14);plane(S['K'],S['L'],.12);plane(S['M'],S['N'],.4);add(fx,fly(1.05,.6,280,230),S['H'],.6);ticks(S['H'],S['J'],1.3,.3);add(fx,horn2(.09),S['H']+.62,.4);add(fx,horn2(.2),S['H']+.76,.4)
def sq(t0):add(fx,bp(nz(.09),800,4000)*np.exp(-tt(.09)*18),t0,.45)
for z in(S['J'],en('t1'),S['L'],en('t2')):sq(z)
add(fx,lp(nz(seg('J','K')),180),S['J'],.2);add(fx,lp(nz(seg('L','M')),180),S['L'],.2)
add(fx,fly(.85,.22,350,180),S['M'],1.);add(fx,bov(),S['M'],.5)
# N
t=tt(.38);add(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(1500,420,len(t)))/sr))*.35,S['N'],.6);add(fx,boom(1.4,30),S['N']+.37,1.3);add(fx,bp(nz(.5),250,3000)*np.exp(-tt(.5)*9),S['N']+.37,.7);add(fx,skid(.5),S['N']+.45,.55)
for k in range(5):add(fx,pop(500+k*60),S['N']+.5+k*.09,.2)
def dr(d):t=tt(d);h=np.maximum(0,np.sin(2*np.pi*34*t))**3;return fade(lp(np.tanh(bp(nz(d),300,3800)*h*1.5+.5*np.sign(np.sin(2*np.pi*150*t))*(.4+.6*h)),5200),.02,.05)
add(fx,bp(nz(.09),200,1500)*np.exp(-tt(.09)*30),S['O'],.8);add(fx,dr(.3),en('j3')-.12,.4)
t=tt(.5);add(fx,fade(np.sin(2*np.pi*np.cumsum(np.linspace(190,95,len(t)))/sr)+.4*np.sin(4*np.pi*np.cumsum(np.linspace(190,95,len(t)))/sr))*.35,en('b1')+.02,.5)
add(fx,lp(nz(seg('Q','R')),500)*np.sin(np.pi*tt(seg('Q','R'))/seg('Q','R')),S['Q'],.10);add(fx,hp(nz(.03),2000)*np.exp(-tt(.03)*120),S['Q']+.86,.25)
# R
z=S['R'];add(fx,engine(.2,60,75),z,.3);add(fx,boom(.6,45),z+.16,.8);add(fx,engine(seg('R','U')-.14,90,300),z+.14,.6);add(fx,turbo(seg('R','U')-.14,1500,5200),z+.14,.8)
for k in range(14):add(fx,bp(nz(.03),900,5000)*np.exp(-tt(.03)*90),z+.25+k*.055,.25)
for k in range(6):add(fx,ding(2100+k*90)[:4000],S['U']+.1+k*.29,.10)
v=seg('V','END');add(fx,engine(v,120,330)*np.linspace(.05,1,int(v*sr))**1.7,S['V'],1.1);add(fx,turbo(v,1200,5600)*np.linspace(0,1,int(v*sr)),S['V'],1.);add(fx,ding(1760),S['V']-.22,.2)
def ec(x,wet,dec):
    ir=bp(nz(.6)*np.exp(-tt(.6)*dec),300,4500);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"a8/vo/{k}.wav")
    if k=='p2':x=bp(x,380,4200)
    if k[0]=='t':x=bp(x,240,5600)
    r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*(.175/r);e=np.sqrt(np.maximum(1e-9,lp(x**2,14)));x=x*np.minimum(1,(.19/np.maximum(e,1e-4))**.45)
    if k=='p2':x=ec(np.tanh(x*2.2)/1.9,.3,5)
    elif k[0] in 'lgj' and k not in('j3','j4'):x=ec(x,.09,16)
    add(vo,x,t,1.)
env=np.sqrt(np.maximum(0,lp(vo**2,5)));du=1/(1+14*env)
o=vo*1.7+(mus*.40+fx*.52)*du;pk=np.abs(o);th=.8;o=np.where(pk>th,np.sign(o)*(th+(1-th)*np.tanh((pk-th)/(1-th))),o)
w=.1*(hp(mus,1500)+hp(fx,1500)*.6)*du;sf.write('a8/mix.wav',np.clip(np.stack([o+np.roll(w,190),o+np.roll(w,520)],1),-1,1),sr)
import os;os.makedirs('t2/a8',exist_ok=True)
for k,(t,d) in T.items():sf.write(f't2/a8/{k}.wav',np.concatenate([np.zeros(14000),o[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
