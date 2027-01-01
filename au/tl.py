src=open('./p2/tl.py').read().replace('p2/','au/')
i=src.index("s('A')");j=src.index("json.dump")
exec(src[:i]+'''
w(.06);s('A');p('f1',.1);s('B');p('l1',.1);s('C');p('p1',.1);w(.2);s('D');p('f2',.15)
s('E');w(.15);p('p2',.2);s('F');w(1.0);s('G');w(.1);p('j1',.3)
s('H');w(1.9);s('I');p('f3',.1);s('J');w(1.5)
s('K');w(.25);p('l2',.25);s('L');w(.3);p('j2',.5);s('M');w(1.15);S['END']=round(t-.04,3)
S['A']=0.0
for k in E:E[k]=[0.0 if v!=v else v for v in E[k]]
'''+src[j:])
