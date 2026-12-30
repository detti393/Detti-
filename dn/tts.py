import sys;sys.path.insert(0,'.')
from cand import *
from scipy.signal import resample_poly,butter,sosfilt
LE,JU,OM,KA,HO=1,5,4,8,3
def cands(t,ref,sids,v,n=9):
    r=[]
    for s in sids:
        for i in range(n):
            x,sr=say(t,s,v,(10,16,24)[i%3]);h=asr(x,sr);q=difflib.SequenceMatcher(None,N(h),N(ref)).ratio();m,e=f0(x,sr)
            clip=float((abs(x)>.985).mean());r.append((q*3+min(e,18)/18*.8-(e>26)*.5-clip*50,q,e,m,s,h,x,sr))
    r.sort(key=lambda a:-a[0]);return r
OP=9
import pyworld as pw
def act(x,sr,rng,up):
    """Betonung verstärken: Tonhöhenbewegung spreizen und Stimme anheben"""
    x=x.astype(np.float64);f,t=pw.harvest(x,sr,f0_floor=70,f0_ceil=700);sp=pw.cheaptrick(x,f,t,sr);ap=pw.d4c(x,f,t,sr);v=f>0
    if v.sum()<5:return x
    m=np.median(np.log2(f[v]));g=f.copy();n=np.linspace(0,1,len(f));g[v]=2**(m+(np.log2(f[v])-m)*rng+up/12+.10*np.sin(np.pi*n[v]));g=np.clip(g,0,900);return pw.synthesize(g,sp,ap,sr)
L=[("l1",LE,"Lauf!",.95,1.5,3),("j1",JU,"Was ist das denn?!",1.12,1.5,2),("l2",LE,"Ein Riesendöner!",1.05,1.6,2),("l3",LE,"Da vorne! Die Tür!",1.1,1.5,2),
("j2",JU,"Der macht alles platt!",1.12,1.5,2),("l4",LE,"Spring!",.95,1.5,3),("j3",JU,"Hilfe! Ich rutsche ab!",1.1,1.6,3),("l5",LE,"Ich hab dich!",1.05,1.5,2),
("j4",JU,"Achtung! Tomaten!",1.1,1.6,2),("j5",JU,"Oh nein! Mein Schuh!",1.1,1.6,2),("l6",LE,"Vergiss den Schuh!",1.12,1.5,2),("l7",LE,"Festhalten!",.98,1.6,3),
("j6",JU,"Die Tür geht zu!",1.1,1.6,3),("o1",OP,"Einmal mit alles?",.98,1.25,0),("l8",LE,"Ohne Zwiebeln!",1.0,1.5,1),("j7",JU,"Er ist wieder da!",1.1,1.6,3)]
def fin(x,sr):
    x=np.array(x,dtype=float);i=np.where(abs(x)>.01*abs(x).max())[0];x=x[max(0,i[0]-600):i[-1]+4500];n=300;x[:n]*=np.linspace(0,1,n);x[-3000:]*=np.linspace(1,0,min(3000,len(x)))**1
    x=resample_poly(x,160,147);return sosfilt(butter(2,70,'high',fs=48000,output='sos'),x)
D={}
for k,s_,t,v,rng,up in L:
    best=None
    for c in cands(t,t,[s_],v,12)[:5]:
        y=act(np.array(c[6]),c[7],rng,up);y/=max(abs(y).max(),1e-6);h=asr(y.astype(np.float32),c[7]);q=difflib.SequenceMatcher(None,N(h),N(t)).ratio();m_,e=f0(y,c[7]);sc=q*3+min(e,24)/24
        if best is None or sc>best[0]:best=(sc,y,c[7],q,e,h,c[2])
    x=fin(best[1],best[2]);x*=.85/abs(x).max();sf.write(f"dn/vo/{k}.wav",x,48000);D[k]=[round(len(x)/48000,3),t];print(k,round(best[3],2),'Umfang',round(best[6],1),'->',round(best[4],1),D[k][0],best[5],flush=True)
json.dump(D,open('dn/dur.json','w'));print(sum(v[0] for v in D.values()))
