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
MU=max((6,9),key=lambda s:np.mean([c[0] for c in cands("Wissen Sie eigentlich, wie spät es ist?!","Wissen Sie eigentlich, wie spät es ist?",[s],1.,6)][:3]))
print('Müller-Stimme',MU)
L=[("l1",LE,"Wer hat das Raclette an den Starkstrom angeschlossen?!",1.06),("j1",JU,"Ich! Dann schmilzt der Käse schneller!",1.0),("o1",OM,"Ach was! Da passt noch Käse drauf!",.98),
("m1",MU,"Das melde ich der Hausverwaltung!",1.0),("l3",LE,"Oma! Wir fliegen!",.98),("o2",OM,"Dann mach das Fenster zu! Es zieht!",.98),
("k1",KA,"Houston? Da draußen fliegt ein Haus.",1.0),("h1",HO,"Haben die Raclette?",.96),("k2",KA,"Ja, haben sie.",.98),("h2",HO,"Sofort andocken!",.98),
("j2",JU,"Der Mond ist ja wirklich aus Käse!",1.0),("o3",OM,"Endlich! Nachschub!",.95),("m2",MU,"Wissen Sie eigentlich, wie spät es ist?!",1.0),("l4",LE,"Auf dem Mond? Keine Ahnung!",1.0),
("m3",MU,"Habt ihr noch Käse?",.92),("j3",JU,"Frohes neues Jahr!",.95)]
def fin(x,sr):
    x=np.array(x,dtype=float);i=np.where(abs(x)>.01*abs(x).max())[0];x=x[max(0,i[0]-600):i[-1]+4500];n=300;x[:n]*=np.linspace(0,1,n);x[-3000:]*=np.linspace(1,0,min(3000,len(x)))**1
    x=resample_poly(x,160,147);return sosfilt(butter(2,70,'high',fs=48000,output='sos'),x)
D={}
for k,s,t,v in L:
    c=cands(t,t,[s],v)[0];x=fin(c[6],c[7]);x*=.85/abs(x).max();sf.write(f"p4/vo/{k}.wav",x,48000);D[k]=[round(len(x)/48000,3),t];print(k,round(c[1],2),round(c[2],1),D[k][0],c[5],flush=True)
o=np.zeros(int(48000*2.0))
for i,w in enumerate(("Drei!","Zwei!","Eins!")):
    c=cands(w,w,[LE],.95,12)[0];x=fin(c[6],c[7]);x*=.85/abs(x).max();a=int(i*.64*48000);x=x[:len(o)-a];o[a:a+len(x)]+=x;print(w,c[5])
sf.write("p4/vo/l2.wav",o,48000);D["l2"]=[2.0,"3 2 1"]
json.dump(D,open('p4/dur.json','w'));print(sum(v[0] for v in D.values()))
