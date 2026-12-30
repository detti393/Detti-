import re
s=open('./dn/tts.py').read();i=s.index("L=[(");j=s.index("def fin");k=s.index("D={}")
exec(s[:i]+s[j:k])
import json
D=json.load(open('dn/dur.json'))
for k_,s_,vs,ref in [("l1",LE,["Lauf! Lauf!","Lauf weg!","Los, lauf!"],None),("l7",LE,["Festhalten!","Halt dich fest!"],None),("l8",LE,["Ohne Zwiebeln!","Aber ohne Zwiebeln!"],None)]:
    d0=D[k_][0];res=[]
    for t in vs:
        for v in(.92,1.05):
            for i_ in range(7):
                x,sr=say(t,s_,v,(12,20)[i_%2])
                for rng,up in((1.25,1.5),(1.45,2)):
                    y=act(np.array(x),sr,rng,up);y/=max(abs(y).max(),1e-6);h=asr(y.astype(np.float32),sr);q=difflib.SequenceMatcher(None,N(h),N(t)).ratio();z=fin(y,sr);d=len(z)/48000;res.append((q*3-abs(d-d0)*1.6+min(f0(y,sr)[1],20)/50,q,d,t,h,z))
    res.sort(key=lambda a:-a[0]);b=res[0];z=b[5]*.85/abs(b[5]).max();sf.write(f"dn/vo/{k_}_neu.wav",z,48000);print(k_,'alt',d0,'neu',round(b[2],2),b[3],'|',b[4],round(b[1],2),flush=True)
