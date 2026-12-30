import sys;sys.path.insert(0,'.')
import os;os.chdir('.')
from st import *
import json
from scipy.signal import resample_poly
LE,MU,JU,KA,HO,OM=1,9,5,7,3,2
L=[("l1",LE,"Wer hat das Raclette an den Starkstrom angeschlossen?!",1.12),
("j1",JU,"Ich! Dann schmilzt der Käse schneller!",1.12),
("o1",OM,"Da passt noch Käse drauf!",1.05),
("l2",LE,"Drei! Zwei! Eins!",1.0),
("m1",MU,"Das melde ich der Hausverwaltung!",1.1),
("l3",LE,"Oma! Wir fliegen!",1.05),("o2",OM,"Dann mach das Fenster zu. Es zieht!",1.05),
("k1",KA,"Houston? Da draußen fliegt ein Haus.",1.08),("h1",HO,"Haben die Raklett?",1.05),("k2",KA,"Ja.",.95),("h2",HO,"Sofort andocken!",1.05),
("j2",JU,"Der Mond ist ja wirklich aus Käse!",1.08),("o3",OM,"Endlich! Nachschub!",1.0),
("m2",MU,"Wissen Sie eigentlich, wie spät es ist?!",1.1),("l4",LE,"Auf dem Mond? Keine Ahnung.",1.08),
("m3",MU,"Habt ihr noch Käse?",.95),
("j3",JU,"Frohes Neues!",1.0)]
D={}
for k,s,t,v in L:
    x,sr=say(t,s,v-.05,8);i=np.where(abs(x)>.006*abs(x).max())[0];x=x[max(0,i[0]-300):i[-1]+3000];x=resample_poly(x,160,147);x=resample_poly(x,107,100) if s==OM else x
    # Pausen >0.22s kürzen
    e=np.convolve(abs(x),np.ones(960)/960,'same')>.004;keep=np.ones(len(x),bool);r=0
    for n,b in enumerate(e):
        r=0 if b else r+1
        if r>int(.2*48000):keep[n]=False
    x=x[keep];x=x/abs(x).max()*.9;sf.write(f"p3/vo/{k}.wav",x,48000);D[k]=[round(len(x)/48000,3),t]
json.dump(D,open('p3/dur.json','w'));print({k:v[0] for k,v in D.items()},sum(v[0] for v in D.values()))
