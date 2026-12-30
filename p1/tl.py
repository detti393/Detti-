import json
D=json.load(open('dur.json'));D['h']=D['h1'];T={};t=0.12
def p(k,gap):
    global t
    T[k]=[round(t,3),D[k]];t+=D[k]+gap
S={'A':0}
p('a1',.12);S['A2']=t-.06;p('a2',.3);S['B']=t-.12;p('b1',.12);S['B2']=t-.06;p('b2',.3)
S['C']=t-.12;p('c1',.12);S['C2']=t-.06;p('c2',.3);S['D']=t-.12;p('d1',.12);S['D2']=t-.06;p('d2',.4)
S['E']=t-.1;p('e1',.12);S['E2']=t-.05;p('e2',.55);S['F']=t-.05
for k in('f1','f2','f3'):p(k,.12)
p('f4',2.0);S['G']=t-.1;p('g1',.15);S['G2']=t-.08;p('g2',.25);S['H']=t-.05;p('h',.35);S['H2']=t;t+=1.5;p('i1',.5);S['END']=t
json.dump({'T':T,'S':S,'txt':0},open('web/tl.json','w'));print(S)
