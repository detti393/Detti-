src=open('./p2/tl.py').read().replace('p2/','tv/')
i=src.index("s('A')");j=src.index("json.dump")
exec(src[:i]+'''
w(.05);s('A');p('t1',.12);s('B');w(.1);p('j1',.28)
s('C');p('t2',.1);s('D');w(.55);p('j2',.4)
s('E');p('t3',.1);s('F');p('j3',.08)
s('G');w(1.25);s('H');w(1.9)
s('I');p('l1',.1);s('J');w(.18);p('g1',.32)
s('K');w(1.0);s('L');p('t4',.1);s('M');p('j4',.12);s('N');w(.35);p('t5',.12);s('O');w(1.55);S['END']=round(t-.04,3)
S['A']=0.0
for k in E:E[k]=[0.0 if v!=v else v for v in E[k]]
'''+src[j:])
