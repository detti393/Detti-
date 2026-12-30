src=open('./p2/tl.py').read().replace('p2/','su/')
i=src.index("s('A')");j=src.index("json.dump")
exec(src[:i]+'''
s('A');p('l1',.08);p('j1',.12);s('A2');p('l2',.2);s('B');p('l3',.2);s('C');w(.75);p('j2',.1);w(.25)
s('D');p('j3',.1);w(.2);s('D2');p('j4',.12);s('D3');p('l4',.1);w(.55)
s('E');p('l5',.12);s('E2');w(.25);p('j5',.05);w(1.25);s('F');w(.55);p('l6',.1);s('F2');p('j6',.05);w(1.15)
s('G');w(.9);p('l7',.2);s('H');w(.6);p('o1',.15);s('H2');w(.75);s('I');p('j7',.1);S['END']=round(t-.04,3)
for k in E:E[k]=[0.0 if v!=v else v for v in E[k]]
'''+src[j:])
