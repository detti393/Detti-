import sys;sys.path.insert(0,'.')
from stimme import *
L=[("f1",["Wir kommen nicht durch! Die ganze Straße brennt!"],1.16,15),("l1",["Hilfe! Ich bin hier oben!"],1.12,16),("p1",["Alle in Deckung!"],1.12,15),("f2",["Da oben ist noch jemand!"],1.14,15),
("p2",["Moment. Was ist das für ein Licht?"],1.0,10),("j1",["Ich hab da oben einen Termin."],.98,7),("f3",["Der Weg ist frei! Los, los, los!"],1.16,15),("l2",["Danke! Wer bist du?"],1.02,12),("j2",["Außendienst."],.92,6)]
D={}
for k,t,v,z in L:
    b=nimm(k,t,v,ziel=z,n=14);sf.write(f"au/vo/{k}.wav",b[6],48000);D[k]=[round(len(b[6])/48000,3),b[4]];print(k,'q',round(b[1],2),'U',round(b[2],1),'H',round(b[3]),D[k][0],b[4],'|',b[5],flush=True)
json.dump(D,open('au/dur.json','w'));print('FERTIG',flush=True)
