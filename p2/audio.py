import re
src=open('./audio.py').read()
# Grundfunktionen übernehmen
head=src[:src.index("bt=60/142")].replace("web/tl.json","p2/web/tl.json")
mid=src[src.index("def drill"):src.index("add(fx,drill(S['B']-.15,31)")]
exec(head+mid)
bpm=150;bt=60/bpm;K,C,Hh,Ho=kick(),clap(),hat(),hat(1);root=[43.65,43.65,51.91,38.89]
mel=[0,None,0,3,None,0,7,None,8,None,7,3,None,5,3,-2]
quiet=[(S['K'],S['L']),(S['M'],S['P'])];q=lambda t:any(a-.02<=t<b-.02 for a,b in quiet)
hi=[(S['B2'],S['D']),(S['H'],S['K']),(S['L'],S['M']),(S['P'],S['END']-.55)]
for b in range(int(S['END']/bt)+1):
    t=b*bt
    if t>S['END']-.6:break
    if q(t):continue
    f_=any(x-.02<=t<y for x,y in hi)
    add(mus,K,t,.8);add(mus,K,t+bt*.5,.5 if f_ else .0)
    if b%2:add(mus,C,t,.4)
    for h,g in((0,.28),(.25,.12),(.5,.3),(.75,.12)):add(mus,Hh,t+h*bt,g)
    if f_:add(mus,Ho,t+.5*bt,.2)
    f=root[(b//4)%4];add(mus,bass(f,bt*.72),t,.48 if f_ else .36);add(mus,bass(f,bt*.25),t+.75*bt,.3)
    for k in range(4):
        m=mel[(b*4+k)%16]
        if m is not None and not q(t+k*bt/4):add(mus,bell(349.2*2**(m/12)),t+k*bt/4,.26 if f_ else .11)
# Fahrstuhlmusik im Cockpit
def ep(f,d):t=tt(d);return fade((np.sin(2*np.pi*f*t+.9*np.sin(2*np.pi*f*2*t)*np.exp(-t*5))+.25*np.sin(4*np.pi*f*t))*np.exp(-t*2.6),.004,.08)
for a,b in quiet:
    t=a+.05;i=0;ch=[(261.6,329.6,392,493.9),(220,261.6,329.6,392),(293.7,349.2,440,523.3),(196,246.9,349.2,440)]
    while t<b-.15:
        c=ch[(i//4)%4]
        if i%4 in(0,3):
            for f in c:add(mus,ep(f,.5),t,.075)
        add(mus,ep(c[0]/2,.3),t,.16);add(mus,Hh,t+.1,.07);add(mus,ep(c[[2,3,1,2][i%4]]*2,.3),t+.12,.09);t+=.24;i+=1
def engine(d,f0,f1,g=1.):
    t=tt(d);f=np.linspace(f0,f1,len(t))*(1+.012*np.sin(t*31));p=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(p*k+k)/k**.8 for k in(1,2,3,4,6))+.4*lp(nz(d),1500);return fade(lp(np.tanh(x*.9),2300),.04,.06)*g
def wind(d):return fade(bp(nz(d),250,1800)*(1+.3*np.sin(tt(d)*6)),.08,.1)*.55
def seg(a,b):return S[b]-S[a]
add(fx,engine(S['H'],92,104),0,.15);add(fx,wind(S['J']),0,.12)
add(fx,engine(seg('B2','D'),150,235),S['B2'],.2);add(fx,whoosh(.4,300,6000,.6),S['B2']-.2,.6);add(fx,boom(.7,48),S['B2'],.7)
hn=T['j1'][0]+T['j1'][1]
def horn2(d):t=tt(d);return fade(lp(sum(np.sign(np.sin(2*np.pi*f*t)) for f in(392,494)),3000)*.4,.008,.03)
for t_,d in((.0,.09),(.13,.09),(.26,.24)):add(fx,horn2(d),hn+t_,.5)
# Relais-Klick zur Lichthupe
t=0
while t<S['H']:
    p=(t*5.2)%2
    if p<1.45 and int(p*2.07)%2==0 and (p*2.07)%1<.05*2.07:add(fx,hp(nz(.012),2500)*np.exp(-tt(.012)*350),t,.22)
    t+=1/60
jt=T['t1'][0]-.28;add(fx,jet(1.1,.62),jt-.6,.6);add(fx,screech(.35),jt+.08,.22);add(fx,boom(.6,45),jt+.1,.6);add(fx,jet(S['H']-jt,.05),jt+.3,.12)
ld=T['l4'][0]+T['l4'][1]+.42;add(fx,jet(1.7,.6),ld-.95,.7);add(fx,boom(1.6,29),ld,1.1);add(fx,screech(.7),ld+.02,.3);add(fx,lp(nz(S['H']-ld),260)*1.5,ld,.35)
bing=lambda t_:(add(fx,ding(784),t_,.25),add(fx,ding(622),t_+.18,.25));bing(T['k1'][0]-.3)
add(fx,engine(seg('H','I')+.42,120,330),S['H'],.27);add(fx,screech(.5),S['H'],.16)
b0=S['I']+.42
for k in range(9):add(fx,bp(nz(.04),300,2500)*np.exp(-tt(.04)*70),S['I']+.12+k*.034,.6)
add(fx,boom(2.0,31),b0,1.25);x=nz(1.8);add(fx,(lp(x,900)*2.2+bp(x,900,4200)*.5)*np.exp(-tt(1.8)*2.6),b0,.75)
d=S['J']-b0;add(fx,wind(d),b0,.5);add(fx,engine(d,330,210),b0,.13)
add(fx,whoosh(.5,200,5000,.4),S['J']-.15,.5);d=seg('J','K');add(fx,lp(nz(d),420)*1.6,S['J'],.4);add(fx,engine(d,170,250),S['J'],.16)
for t_ in(S['J']+.62,):add(fx,horn2(.09),t_-.55,.3)
for a in('K','M','O'):e={'K':'L','M':'N','O':'P'}[a];add(fx,lp(nz(seg(a,e)),200)*1.3,S[a],.22)
for t_ in(S['K']+.04,T['o2'][0]):add(fx,ding(1046),t_,.12)
d=seg('L','M');add(fx,jet(d,.6),S['L'],.6);add(fx,engine(d,260,190),S['L'],.3)
for t_ in(.1,.24,.38):add(fx,horn2(.1),S['L']+t_,.42)
for k in range(3):t_=S['M']+.06+k*.17;y=(np.sin(2*np.pi*210*tt(.09))+.5*bp(nz(.09),500,2500))*np.exp(-tt(.09)*55);add(fx,y,t_,.9)
add(fx,jet(seg('N','O'),.1),S['N'],.3)
add(fx,whoosh(.35,300,5000,.7),S['P']-.2,.5);d=S['END']-S['P']-.5;add(fx,engine(d,150,190),S['P'],.16);add(fx,wind(d),S['P'],.25)
for t_ in(0,.13):add(fx,horn2(.08),S['P']+.02+t_,.3)
st=T['m4'][0]+T['m4'][1]*.64;add(fx,boom(.5,60),st,.9);add(fx,bp(nz(.08),300,3000)*np.exp(-tt(.08)*40),st,.8)
for k in range(3):add(fx,boom(.12,90),S['END']-.86+k*.1,.4)
d=.52;t=tt(d);f=np.linspace(1500,420,len(t));add(fx,fade(np.sin(2*np.pi*np.cumsum(f)/sr))*.4,S['END']-d,.6)
RADIO={'t1','t2','k1'}
for k,(t,_) in T.items():
    x,_s=sf.read(f"p2/vo/{k}.wav");x=hp(x,85)
    x=x+.35*bp(x,2200,5200)
    if k in RADIO:x=np.tanh(bp(x,420,3400)*3)*.75+nz(len(x)/sr)[:len(x)]*.008;add(fx,hp(nz(.05),1500)*.3,t-.05,.4)
    r=np.sqrt((x[abs(x)>.02]**2).mean());x=np.tanh(x*(.24/r))
    if k in('j3','m3'):
        ir=bp(nz(.9)*np.exp(-tt(.9)*6),300,4000);w=fftconvolve(x,ir);x=np.concatenate([x,np.zeros(len(w)-len(x))])+w/abs(w).max()*.22
    add(vo,x,t,1.)
env=np.sqrt(np.maximum(0,lp(vo**2,7)));du=1/(1+9*env)
o=np.tanh((vo*1.5+(mus*.5+fx*.7)*du)*.95)
w=.12*(hp(mus,3000)+hp(fx,1500)*.6)*du;wr=np.roll(w,int(.011*sr));wl=np.roll(w,int(.004*sr))
sf.write('p2/mix.wav',np.clip(np.stack([o+wl,o+wr],1),-1,1),sr)
for i,k in enumerate(['A','B','C','D','E','F','G','H','J','K','L','N','O','P']):
    ks=list(S);n=['B','C','D','E','F','G','H','J','K','L','N','O','P','END'][i];sf.write(f't2/s_{i:02d}.wav',np.concatenate([np.zeros(9000),o[int(S[k]*sr):int(S[n]*sr)],np.zeros(16000)]),sr)
