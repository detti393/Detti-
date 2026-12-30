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
PO,GU,PI,TW,BA=6,9,7,3,8
L=[("p1",PO,"Der Blitzer hat gekündigt!",1.1),("l1",LE,"Was war das denn?!",1.08),("g1",GU,"Außendienst. Freitag, fünfzehn Uhr.",1.08),
("l2",LE,"Der hat uns doch gerade überholt?!",1.14),("g2",GU,"Der hat dich überrundet.",1.05),
("j1",JU,"Ja Chef, bin gleich da! Steh bisschen im Verkehr!",1.16),("p2",PO,"Fahren Sie rechts ran!",1.08),("j2",JU,"Rechts? Ich bin doch nicht im Urlaub!",1.12),
("g3",GU,"Sehr sauberes Einfädeln.",1.03),("k1",PI,"Tower, wir werden von einem Kombi bedrängt!",1.14),("t1",TW,"Ist er rot?",1.02),("k2",PI,"Ja.",1.0),("t2",TW,"Dann lassen Sie ihn vorbei.",1.08),
("j3",JU,"So! Wo soll ich bohren?",1.08),("b1",BA,"Kollege, der Termin ist morgen.",1.06),("j4",JU,"Dann hab ich ja noch Zeit.",.98),("p3",PO,"So! Der hält jetzt garantiert.",1.08)]
def fin(x,sr):
    x=np.array(x,dtype=float);i=np.where(abs(x)>.01*abs(x).max())[0];x=x[max(0,i[0]-600):i[-1]+4500];n=300;x[:n]*=np.linspace(0,1,n);x[-3000:]*=np.linspace(1,0,min(3000,len(x)))**1
    x=resample_poly(x,160,147);return sosfilt(butter(2,70,'high',fs=48000,output='sos'),x)
D={}
for k,s,t,v in L:
    c=(sorted(cands(t,t,[s],v),key=lambda a:-(a[1]*3-a[2]*.06))if s==GU else cands(t,t,[s],v))[0];x=fin(c[6],c[7]);x*=.85/abs(x).max();sf.write(f"a8/vo/{k}.wav",x,48000);D[k]=[round(len(x)/48000,3),t];print(k,round(c[1],2),round(c[2],1),D[k][0],c[5],flush=True)
json.dump(D,open('a8/dur.json','w'));print(sum(v[0] for v in D.values()))
