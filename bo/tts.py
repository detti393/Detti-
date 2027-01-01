import sys;sys.path.insert(0,'.')
from stimme import *
L=[("p1",["Halt! Stehen bleiben, Böller!"],1.12,15),("x1",["Ich hab doch ein Prüfzeichen!"],1.1,15),("p2",["Deine Zündschnur brennt!"],1.1,15),("x2",["Deshalb renn ich ja!"],1.1,15),
("l1",["War das gerade ein Böller?!"],1.1,15),("g1",["Mit sehr kurzer Zündschnur."],1.0,8),("j1",["Steig ein! Ich kenn eine Abkürzung!"],1.12,14),("p3",["Nicht ins Auto!"],1.1,15),
("x3",["Wie lange noch?!"],1.1,15),("j2",["Drei Sekunden!"],1.08,13),("x4",["Puh. Das war knapp."],1.0,12),("j3",["Tja. Mein Termin ist ins Wasser gefallen.","Mein Termin ist ins Wasser gefallen."],1.0,9)]
D={}
for k,t,v,z in L:
    b=nimm(k,t,v,ziel=z,n=12);sf.write(f"bo/vo/{k}.wav",b[6],48000);D[k]=[round(len(b[6])/48000,3),b[4]];print(k,'q',round(b[1],2),'U',round(b[2],1),'H',round(b[3]),D[k][0],b[4],'|',b[5],flush=True)
json.dump(D,open('bo/dur.json','w'));print('FERTIG',flush=True)
