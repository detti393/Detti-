src=open('./p2/tl.py').read().replace('p2/','be/')
i=src.index("s('A')");j=src.index("json.dump")
exec(src[:i]+'''
w(.04);s('A');p('p1',.1);s('B');p('j1',.1);s('C');p('p2',.08);s('D');p('j2',.1)
s('E');p('l1',.1);s('F');w(.15);p('g1',.32)
s('G');p('p3',.1);s('H');w(1.9);s('I');w(.65)
s('J');w(.55);p('p4',.1);s('K');w(.95);s('M');w(.1);p('p5',.12);s('N');w(.75);s('O');w(.25);p('j3',.2);s('P');w(1.0);S['END']=round(t-.04,3)
S['A']=0.0
for k in E:E[k]=[0.0 if v!=v else v for v in E[k]]
'''+src[j:])
