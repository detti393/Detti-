import sys;sys.path.insert(0,'.')
from stimme import *
L=[("p1",["Alle Einheiten! Verfolgt den roten Passat!"],1.14,15),("j1",["Was wollen die denn? Ich hab Termin!"],1.12,14),("p2",["Halten Sie sofort an!"],1.1,15),
("j2",["In Berlin? Da find ich nie wieder einen Parkplatz!"],1.14,14),("l1",["Was hat der denn verbrochen?!"],1.1,15),("g1",["Der war pünktlich. In Berlin."],1.0,8),("p3",["Hier kommt keiner durch!"],1.08,14),
("p4",["Jetzt haben wir ihn!"],1.05,14),("p5",["Ihr Kaffee steht noch auf dem Dach."],1.02,9),("j3",["Oh. Der ist ja noch warm.","Der ist ja noch warm."],1.0,10)]
D={}
for k,t,v,z in L:
    b=nimm(k,t,v,ziel=z,n=12);sf.write(f"be/vo/{k}.wav",b[6],48000);D[k]=[round(len(b[6])/48000,3),b[4]];print(k,'q',round(b[1],2),'U',round(b[2],1),D[k][0],b[4],'|',b[5],flush=True)
json.dump(D,open('be/dur.json','w'));print('FERTIG',flush=True)
