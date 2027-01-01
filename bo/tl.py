src=open('./p2/tl.py').read().replace('p2/','bo/')
i=src.index("s('A')");j=src.index("json.dump")
exec(src[:i]+'''
w(.04);s('A');p('p1',.1);s('B');p('x1',.1);s('C');p('p2',.06);s('D');p('x2',.12)
s('E');p('l1',.1);s('F');w(.12);p('g1',.3)
s('G');w(.1);p('j1',.1);s('H');p('p3',.08);s('I');w(.15);p('x3',.1);s('J');p('j2',.1)
s('K');w(2.15);s('L');w(1.35);s('M');p('x4',.2);s('N');w(.2);p('j3',.25);s('O');w(1.05);S['END']=round(t-.04,3)
S['A']=0.0
for k in E:E[k]=[0.0 if v!=v else v for v in E[k]]
'''+src[j:])
