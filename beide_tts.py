import sys;sys.path.insert(0,'.')
from stimme import *
A=[("p1",["Der Blitzer hat gekündigt!"],1.1,14),("g1",["Außendienst. Freitag, fünfzehn Uhr."],1.06,8),("l2",["Der hat uns doch gerade überholt?!"],1.12,15),("g2",["Der hat dich überrundet."],1.0,8),
("j1",["Ja Chef, bin gleich da! Steh bisschen im Verkehr!"],1.14,13),("p2",["Fahren Sie rechts ran!"],1.1,14),("j2",["Rechts? Ich bin doch nicht im Urlaub!"],1.1,14),("g3",["Sehr sauberes Einfädeln.","Sehr sauber eingefädelt."],1.0,8),
("j3",["So! Wo soll ich bohren?"],1.06,14),("b1",["Kollege, der Termin ist morgen."],1.05,11),("j4",["Dann hab ich ja noch Zeit."],1.0,7),("p3",["So! Der hält jetzt garantiert."],1.06,13)]
B=[("t1",["Da ist ja gar kein Motor drin!"],1.1,15),("j1",["Der fährt aus Überzeugung."],1.05,9),("t2",["Und wie viele Kilometer hat er?"],1.1,14),("j2",["Alle."],.95,8),("t3",["Dann bremsen Sie mal!"],1.08,13),
("j3",["Bremsen? Ich hab Termin!"],1.1,15),("l1",["Hat uns gerade der TÜF überholt?!"],1.12,15),("g1",["Der macht jetzt Hausbesuche."],1.0,8),("t4",["Durchgefallen!"],1.05,14),("j4",["Was?! Wieso das denn?!","Was? Wieso das denn?"],1.08,15),("t5",["Das Wischwasser ist leer."],1.0,9)]
for d,L in(('a9',A),('tv',B)):
    D={}
    for k,t,v,z in L:
        b=nimm(k,t,v,ziel=z,n=12);sf.write(f"{d}/vo/{k}.wav",b[6],48000);D[k]=[round(len(b[6])/48000,3),b[4]];print(d,k,'q',round(b[1],2),'U',round(b[2],1),'H',round(b[3]),D[k][0],b[4],'|',b[5],flush=True)
    json.dump(D,open(f'{d}/dur.json','w'));print('FERTIG',d,flush=True)
