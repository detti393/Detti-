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
L=[("l1",LE,"Lauf weg!",.98,1.3,2),("j1",JU,"Der Staubsauger kommt!",1.12,1.5,2),("l2",LE,"Der saugt alles ein!",1.1,1.5,2),("l3",LE,"Schnell! Zieh den Stecker!",1.12,1.5,2),
("j2",JU,"Aua! Lego!",1.0,1.5,2),("j3",JU,"Hilfe! Der saugt mich ein!",1.12,1.6,3),("j4",JU,"Meine Hose!",1.0,1.6,3),("l4",LE,"Halt dich fest!",1.05,1.5,2),
("l5",LE,"Schnell, steig ein!",1.1,1.5,2),("j5",JU,"Schneller! Schneller!",1.12,1.6,3),("l6",LE,"Ziehen! Fester!",1.05,1.5,2),("j6",JU,"Ich kann nicht mehr!",1.1,1.6,3),
("l7",LE,"Geschafft!",1.0,1.5,2),("o1",OP,"Wer hat den Stecker gezogen?",1.0,1.3,0),("j7",JU,"Oh nein! Nicht schon wieder!",1.12,1.6,3)]
def fin(x,sr):
    x=np.array(x,dtype=float);i=np.where(abs(x)>.01*abs(x).max())[0];x=x[max(0,i[0]-600):i[-1]+4500];n=300;x[:n]*=np.linspace(0,1,n);x[-3000:]*=np.linspace(1,0,min(3000,len(x)))**1
    x=resample_poly(x,160,147);return sosfilt(butter(2,70,'high',fs=48000,output='sos'),x)
D={}
for k,s_,t,v,rng,up in L:
    best=None
    for c in cands(t,t,[s_],v,9)[:4]:
        y=act(np.array(c[6]),c[7],rng,up);y/=max(abs(y).max(),1e-6);h=asr(y.astype(np.float32),c[7]);q=difflib.SequenceMatcher(None,N(h),N(t)).ratio();m_,e=f0(y,c[7]);sc=q*3+min(e,24)/24
        if best is None or sc>best[0]:best=(sc,y,c[7],q,e,h,c[2])
    x=fin(best[1],best[2]);x*=.85/abs(x).max();sf.write(f"su/vo/{k}.wav",x,48000);D[k]=[round(len(x)/48000,3),t];print(k,round(best[3],2),'Umfang',round(best[6],1),'->',round(best[4],1),D[k][0],best[5],flush=True)
json.dump(D,open('su/dur.json','w'));print(sum(v[0] for v in D.values()))
