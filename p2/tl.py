import json,soundfile as sf,numpy as np
D=json.load(open('p2/dur.json'));T={};S={};E={};t=.04
def p(k,gap=.1):
    global t
    x,_=sf.read(f'p2/vo/{k}.wav');d=len(x)/48000;T[k]=[round(t,3),round(d,3)]
    e=[float(np.sqrt((x[i*1600:(i+1)*1600]**2).mean())) for i in range(int(d*30)+1)];m=max(e);E[k]=[round(v/m,2) for v in e];t+=d+gap
def s(k):S[k]=round(t-.04,3)
def w(d):
    global t;t+=d
s('A');p('l1');s('B');p('m1',.12);S['B2']=round(T['m1'][0]+T['m1'][1]*.43,3)
s('C');p('j1',.45);s('D');p('l2',.08);p('m2',.12);s('E');p('l3',.3);p('t1',.15)
s('F');p('l4',.75);p('k1',.15);s('G');p('m3',.1);s('H');p('j2',.45);s('I');w(.75);p('j3',.75)
s('J');w(.55);p('o1',.08);s('K');p('k2',.08);p('o2',.1);s('L');w(.75);s('M');w(.62);p('j4',.45);s('N');w(.15);p('t2',.2)
s('O');p('k3',.1);s('P');w(.2);p('l5',.12);s('Q');p('m4',.75);S['END']=round(t,3)
json.dump(dict(T=T,S=S,E=E),open('p2/web/tl.json','w'));print(S)
