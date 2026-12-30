import sys;sys.path.insert(0,'.')
import os;os.chdir('.')
from st import *
import json
from scipy.signal import resample_poly
LE,MU,JU,KA,KO,TO=1,9,5,7,3,6
L=[("l1",LE,"Warum blinkt der hinter mir?!",1.1),("m1",MU,"Nicht hinsehen! Das ist ein Hilti Passat!",1.12),
("j1",JU,"Ich hab in vier Minuten Termin!",1.12),("l2",LE,"Ich fahr schon zweihundert!",1.12),("m2",MU,"Für den parkst du!",1.05),
("l3",LE,"Dann fahr ich halt rechts!",1.12),("t1",TO,"Besetzt!",1.),("l4",LE,"Dann links!",1.05),
("k1",KA,"Meine Damen und Herren, wir landen kurz auf der A drei.",1.12),("m3",MU,"Rettungsgasse!",1.),
("j2",JU,"Endlich! Eine Rampe!",1.08),("j3",JU,"Termin ist Termin!",1.),
("o1",KO,"Kapitän? Hinter uns ist ein Passat.",1.08),("k2",KA,"Auf elftausend Metern?",1.08),("o2",KO,"Er macht Lichthupe.",1.05),
("j4",JU,"Nehmen Sie ein Paket für den Nachbarn an?",1.08),("t2",TO,"Sorry! War nicht zu Hause!",1.08),
("k3",KA,"Und wer blinkt da jetzt?",1.08),("l5",LE,"Erste Fahrstunde! Läuft!",1.08),("m4",MU,"Schulterblick vergessen. Durchgefallen!",1.08)]
D={}
for k,s,t,v in L:
    x,sr=say(t,s,v-.05,8);i=np.where(abs(x)>.006*abs(x).max())[0];x=x[max(0,i[0]-300):i[-1]+3000];x=resample_poly(x,160,147)
    # Pausen >0.22s kürzen
    e=np.convolve(abs(x),np.ones(960)/960,'same')>.004;keep=np.ones(len(x),bool);r=0
    for n,b in enumerate(e):
        r=0 if b else r+1
        if r>int(.2*48000):keep[n]=False
    x=x[keep];x=x/abs(x).max()*.9;sf.write(f"p2/vo/{k}.wav",x,48000);D[k]=[round(len(x)/48000,3),t]
json.dump(D,open('p2/dur.json','w'));print({k:v[0] for k,v in D.items()},sum(v[0] for v in D.values()))
