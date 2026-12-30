import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","p4/web/tl.json")
mid=src[src.index("def drill"):src.index("add(fx,drill(S['B']-.15,31)")]
exec(head+mid)
bpm=145;bt=60/bpm;K,C,Hh,Ho=kick(),clap(),hat(),hat(1);root=[43.65,43.65,51.91,38.89]
mel=[0,None,0,3,None,0,7,None,8,None,7,3,None,5,3,-2]
quiet=[(S['H2'],S['K']),(S['O'],S['R'])];q=lambda t:any(a-.02<=t<b-.02 for a,b in quiet)

hi=[(S['D'],S['F']),(S['G'],S['H']),(S['K'],S['O']),(S['R'],S['END'])]

def tuba(f,d):t=tt(d);x=sum(np.sin(2*np.pi*f*k*t)*a for k,a in((1,1),(2,.55),(3,.3),(4,.14)));return fade(x*np.exp(-t*3.2),.012,.05)*.6
def acc(fs,d):
    t=tt(d);x=sum(((f*c*t)%1-.5) for f in fs for c in(1,1.004));return fade(lp(x,1900)*np.exp(-t*5),.008,.05)*.22
def pizz(f,d=.32):t=tt(d);x=np.sin(2*np.pi*f*t+1.3*np.sin(2*np.pi*f*t)*np.exp(-t*22))+.3*np.sin(4*np.pi*f*t)*np.exp(-t*14);return fade(x*np.exp(-t*9),.003,.05)*.5
def brush():return bp(nz(.1),1500,6000)*np.exp(-tt(.1)*38)*.5
sk=lambda:(lambda t:np.sin(2*np.pi*(52*t+3.2*(1-np.exp(-t*38))))*np.exp(-t*13))(tt(.25))
ch=[(130.8,[261.6,329.6,392.]),(98.,[246.9,293.7,392.]),(110.,[261.6,329.6,440.]),(87.3,[261.6,349.2,440.])]
ml=[0,4,7,9,7,4,2,4, 2,None,-1,2,7,None,5,None, 4,0,4,7,9,None,7,4, 5,4,2,0,2,None,-5,None]
for b in range(int(S['END']/bt)+1):
    t=b*bt
    if t>S['END']-.9:break
    if q(t):continue
    f_=any(x-.02<=t<y for x,y in hi);r,c=ch[(b//4)%4]
    if b%2==0:add(mus,tuba(r*(1 if b%4==0 else .75),bt*.9),t,.55);add(mus,sk(),t,.6 if f_ else .4)
    else:add(mus,brush(),t,.55)
    add(mus,acc(c,bt*.42),t+bt*.5,.5)
    if f_:add(mus,brush(),t+bt*.5,.25)
    for h in(0,1):
        m=ml[(b*2+h)%32]
        if m is not None:add(mus,pizz(523.3*2**(m/12)),t+h*bt/2,.3 if f_ else .2)
def ep(f,d):t=tt(d);return fade((np.sin(2*np.pi*f*t+.9*np.sin(2*np.pi*f*2*t)*np.exp(-t*5))+.25*np.sin(4*np.pi*f*t))*np.exp(-t*2.6),.004,.08)
for a,b in quiet:
    t=a+.05;i=0;ch=[(261.6,329.6,392,493.9),(220,261.6,329.6,392),(293.7,349.2,440,523.3),(196,246.9,349.2,440)]
    while t<b-.15:
        c=ch[(i//4)%4]
        if i%4 in(0,3):
            for f in c:add(mus,ep(f,.5),t,.075)
        add(mus,ep(c[0]/2,.3),t,.16);add(mus,Hh,t+.1,.07);add(mus,ep(c[[2,3,1,2][i%4]]*2,.3),t+.12,.09);t+=.24;i+=1

def wind(d):return fade(bp(nz(d),250,1800)*(1+.3*np.sin(tt(d)*6)),.08,.1)*.55
def seg(a,b):return S[b]-S[a]

def sizz(d,g=1.):x=hp(nz(d),3500)*(.55+.45*(lp(nz(d),30)*18).clip(-1,1));return fade(x,.03,.08)*.35*g
def hum(d,a=1.,b=1.):t=tt(d);f=np.linspace(50*a,50*b,len(t));p=2*np.pi*np.cumsum(f)/sr;return fade(np.tanh(sum(np.sin(p*k)/k for k in(1,2,3,5,7))*1.6),.03,.05)
def crack(t0,g=.3):
    d=.9;x=bp(nz(d),700,6000)*np.exp(-tt(d)*7)*.5+boom(d,60)*.5;add(fx,lp(x,3500),t0,g)
    for z in rg.uniform(.15,.7,14):add(fx,hp(nz(.012),2500)*np.exp(-tt(.012)*300),t0+z,g*.5)
def rocket(d,pk=.3):x=lp(nz(d),700)*2.6+bp(nz(d),700,3500)*.45;return fade(np.tanh(x*1.4)*(.75+.25*lp(nz(d),12)*12).clip(.4,1.2),.03,.12)
add(fx,sizz(S['E']),0,.5);add(fx,hum(S['C']),0,.13);add(fx,hum(S['E']-S['C'],1,2.4),S['C'],.2)
for z in(0,.35,1.2,2.0,S['B']+.1,S['B']+.9):add(fx,hp(nz(.09),1800)*np.exp(-tt(.09)*35)*np.sign(np.sin(2*np.pi*100*tt(.09))),z,.55)
add(fx,whoosh(.25),S['B']-.12,.4);add(fx,whoosh(.25),S['C']-.12,.4)
for i in range(12):add(fx,boom(.1,130),S['C']+.25+i*.135,.28);add(fx,pop(380+i*45),S['C']+.25+i*.135,.22)
for k in range(3):z=S['D']+k*(S['E']-S['D'])/3;add(fx,boom(.5,50),z,.7);add(fx,ding(880*(1+(k==2)*.5)),z,.25)
d=S['E']-S['D'];t=tt(d);f=160*2**(t/d*3);add(fx,(np.sin(2*np.pi*np.cumsum(f)/sr)*.35+hp(nz(d),1500)*.3)*(t/d)**2,S['D'],.6)
add(fx,boom(2.2,29),S['E'],1.3);add(fx,rocket(S['F']-S['E']),S['E'],.75);add(fx,rocket(S['G']-S['F']),S['F'],.22);add(fx,rocket(S['H']-S['G']),S['G'],.3);add(fx,wind(S['H']-S['G']),S['G'],.35);add(fx,rocket(1.),S['H'],.5)
for z in(.3,.62,1.0,1.7,2.3,2.8,3.4,4.0,4.7,5.6,6.5):crack(S['E']+z,.3)
add(fx,whoosh(.5,150,3000,.5),S['H']-.1,.6)
for z in(S['H2'],S['I'],S['J'],S['K']):add(fx,ding(1318),z,.16);add(fx,hp(nz(.06),1500)*.3,z,.5)
add(fx,lp(nz(S['K']-S['H2']),200)*1.3,S['H2'],.25);add(fx,boom(.6,55),S['K']+.02,1.)
t=tt(.6);f=np.linspace(1500,300,len(t));add(fx,fade(np.sin(2*np.pi*np.cumsum(f)/sr))*.4,S['L'],.6);add(fx,rocket(.6),S['L'],.5);add(fx,boom(1.6,30),S['L']+.6,1.3)
t=tt(.5);add(fx,np.sin(2*np.pi*(120*t+14*np.sin(2*np.pi*7*t)))*np.exp(-t*6),S['L']+.7,.6)
for i in range(int((S['O']-S['N'])*13/6.283)):add(fx,bp(nz(.16),900,4000)*np.sin(np.pi*tt(.16)/.16),S['N']+.1+i*.483,.4)
for k in range(3):z=S['O']+.06+k*.17;add(fx,(np.sin(2*np.pi*190*tt(.1))+.5*bp(nz(.1),400,2200))*np.exp(-tt(.1)*50),z,1.)
for z in(.03,.2):add(fx,bp(nz(.13),1200,5000)*np.sin(np.pi*tt(.13)/.13)**.7,S['Q']+z,.5)
add(fx,boom(.8,45),S['R'],.8)
for z in(.05,.35,.8,1.2):crack(S['R']+z,.38)
for i in range(4):add(fx,ding(1568*2**((0,4,7,12)[i]/12)),S['R']+.1+i*.08,.16)
add(fx,sizz(S['END']-S['R']),S['R'],.4);d=1.25;add(fx,hum(d,1,1.9)*np.linspace(.1,1,int(d*sr)),S['END']-d,.3)
RADIO={'k1','k2','h1','h2'}
def room(x,wet,dec):
    ir=bp(nz(.6)*np.exp(-tt(.6)*dec),250,5000);w=fftconvolve(x,ir);w*=np.sqrt((x**2).mean())/np.sqrt((w**2).mean());return np.concatenate([x,np.zeros(len(w)-len(x))])+w*wet
for k,(t,_) in T.items():
    x,_s=sf.read(f"p4/vo/{k}.wav")
    if k in RADIO:x=bp(x,260,5200);add(fx,hp(nz(.04),1500)*.2,t-.05,.4)
    r=np.sqrt((x[abs(x)>.02]**2).mean());x=x*(.17/r)
    # weicher Kompressor statt Verzerrung
    e=np.sqrt(np.maximum(1e-9,lp(x**2,14)));x=x*np.minimum(1,(.19/np.maximum(e,1e-4))**.45)
    x=room(x,.10,13) if k in('l1','j1','o1','l2') else room(x,.22,6) if k=='m1' else x
    add(vo,x,t,1.)
env=np.sqrt(np.maximum(0,lp(vo**2,5)));du=1/(1+16*env)
o=vo*1.7+(mus*.42+fx*.5)*du
pk=np.abs(o);th=.8;o=np.where(pk>th,np.sign(o)*(th+(1-th)*np.tanh((pk-th)/(1-th))),o)
w=.1*(hp(mus,1500)+hp(fx,1500)*.6)*du;wr=np.roll(w,int(.011*sr));wl=np.roll(w,int(.004*sr))
sf.write('p4/mix.wav',np.clip(np.stack([o+wl,o+wr],1),-1,1),sr)
import os;os.makedirs('t2/m4',exist_ok=True)
for k,(t,d) in T.items():sf.write(f't2/m4/{k}.wav',np.concatenate([np.zeros(14000),o[int(t*sr):int((t+d+.05)*sr)],np.zeros(24000)]),sr)
