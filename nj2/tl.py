src=open('./p2/tl.py').read().replace('p2/','nj2/')
i=src.index("s('A')");j=src.index("json.dump")
exec(src[:i]+'''
s('A');w(.5);s('A2');p('f1',.1);s('B');p('j1',.12);s('C');p('l1',.1);s('C2');w(.22);p('g1',.34)
s('D');w(.75);s('E');p('p1',.1);p('p2',.12);s('F');w(1.35);s('G');w(.45);p('j2',.55);s('H');w(1.9)
s('I');w(1.0);p('j3',.12);s('J');p('f2',.15);s('K');w(.95);p('j4',.4);s('L');w(.95);S['END']=round(t-.04,3)
for k in E:E[k]=[0.0 if v!=v else v for v in E[k]]
'''+src[j:])
