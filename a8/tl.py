src=open('./p2/tl.py').read().replace('p2/','a8/')
i=src.index("s('A')");j=src.index("json.dump")
exec(src[:i]+'''
s('A');w(.6);p('p1',.3);s('B');p('l1',.1);s('B2');p('g1',.32);s('C');w(.62);s('C1');p('l2',.06);s('C2');p('g2',.36)
s('D');p('j1',0);S['D2']=round(T['j1'][0]+T['j1'][1]*.5,3);w(.75);s('E');w(.35);p('p2',.12);s('F');p('j2',.1)
s('G');w(1.75);s('G2');p('g3',.28);s('H');w(1.05);s('I');p('k1',.06);s('J');p('t1',.08);s('K');w(.08);p('k2',.14);s('L');p('t2',.08);s('M');w(.85)
s('N');w(1.1);s('O');p('j3',.1);s('P');p('b1',.12);s('Q');w(.95);p('j4',.12);s('R');w(1.05);s('U');w(.12);p('p3',.12);s('V');w(.85);S['END']=round(t-.04,3)
for k in E:E[k]=[0.0 if v!=v else v for v in E[k]]
'''+src[j:])
