import sys;sys.path.insert(0,'.')
from stimme import *
L=[("f1",["Wo bleibst du?! In zwei Minuten ist Neujahr!"],1.12,14),("j1",["Ganz ruhig, Schatz! Nur noch vierhundertachtzig Kilometer!","Ganz ruhig, Schatz. Nur noch vierhundertachtzig Kilometer!"],1.14,13),
("l1",["Oh nein! Nicht der schon wieder!"],1.12,15),("g1",["Zwölf Uhr ist auch ein Termin."],1.0,8),("p1",["Zweitausendsiebenundzwanzig?!","Zweitausendsiebenundzwanzig?"],1.08,14),
("p2",["Ist das das Tempo, oder das Jahr?!","Ist das das Tempo oder das Jahr?"],1.06,14),("j2",["Mach Platz! Ich hab Termin!"],1.1,14),("j3",["Geschafft! Frohes neues Jahr!"],1.05,15),
("f2",["Du bist ein ganzes Jahr zu spät!"],1.06,14),("j4",["Stau."],.9,5)]
D={}
for k,t,v,z in L:
    b=nimm(k,t,v,ziel=z);sf.write(f"nj2/vo/{k}.wav",b[6],48000);D[k]=[round(len(b[6])/48000,3),t[0]];print(k,'q',round(b[1],2),'Umfang',round(b[2],1),'Tonhöhe',round(b[3]),D[k][0],b[5],flush=True)
json.dump(D,open('nj2/dur.json','w'));print('FERTIG',flush=True)
