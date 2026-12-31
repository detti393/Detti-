src=open('./p2/tl.py').read().replace('p2/','a9/')
i=src.index("s('A')");j=src.index("json.dump")
exec(src[:i]+'''
s('A');w(.42);p('p1',.12);s('B');s('B2');p('g1',.14);s('C');s('C1');p('l2',.06);s('C2');w(.12);p('g2',.3)
s('D');p('j1',.08);s('D2');s('E');w(.3);p('p2',.1);s('F');p('j2',.1)
s('G');w(1.75);s('G2');p('g3',.25);s('H');s('I');s('J');s('K');s('L');s('M')
s('N');w(1.0);s('O');p('j3',.1);s('P');p('b1',.12);s('Q');w(.95);p('j4',.12);s('R');s('U');w(.08);p('p3',.1);s('V');w(.8);S['END']=round(t-.04,3)
for k in E:E[k]=[0.0 if v!=v else v for v in E[k]]
'''+src[j:])
