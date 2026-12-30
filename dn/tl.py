src=open('./p2/tl.py').read().replace('p2/','dn/')
i=src.index("s('A')");j=src.index("json.dump")
exec(src[:i]+'''
s('A');p('l1',.12);p('j1',.1);s('A2');p('l2',.25);s('B');p('l3',.2);s('C');w(.75);p('j2',.05);w(.35)
s('D');w(.3);p('l4',.05);w(.75);s('E');p('j3',.1);w(.25);s('E2');p('l5',.05);w(.55)
s('F');p('j4',.05);w(1.5);s('G');p('j5',.08);s('G2');w(.35);p('l6',.1);w(.3)
s('H');p('l7',.1);s('H2');w(1.7);s('I');p('j6',.1);s('I2');w(1.75);s('J');w(.95);s('K');w(.25);p('o1',.12);s('L');p('l8',.35)
s('M');w(.8);s('N');p('j7',.12);S['END']=round(t-.04,3)
for k in E:E[k]=[0.0 if v!=v else v for v in E[k]]
'''+src[j:])
