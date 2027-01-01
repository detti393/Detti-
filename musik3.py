"""Dramatische Filmmusik mit Passat-Thema (Eigenkomposition), Instrumente GeneralUser GS"""
import numpy as np,json,subprocess,tempfile,os
import musik2 as M2
sr=48000;rg=np.random.default_rng(3)
CE,TR,HO,BR,CH_,TI,TA,PI,DRU=0,1,2,3,4,5,6,7,9
PROG=[(CE,48),(TR,44),(HO,60),(BR,61),(CH_,52),(TI,47),(TA,116),(PI,0)]
def drama(END,tl,bpm=132):
    """tl: (Start, Ende, Art) mit Art druck|warten|held|voll|sanft"""
    ev=[];n=M2.noten;bt=60/bpm;v=lambda x:x+rg.integers(-5,6)
    bass=[38,38,34,36];akk=[(62,65,69),(62,65,69),(58,62,65),(60,64,67)];th=[(69,1),(74,1),(77,1),(76,1),(74,1),(69,1),(74,2)]
    for a,b,art in tl:
        N=int((b-a)/bt+.01)
        if art=='druck':
            for i in range(N*2):n(ev,CE,bass[(i//8)%4]+(12 if i%4==3 else 0),a+i*bt/2,bt*.34,v(104 if i%4==0 else 82))
            for i in range(N):
                if i%4 in(0,3):n(ev,TA,45 if i%4==0 else 50,a+i*bt,.5,v(112 if i%4==0 else 88))
                if i%4==2:n(ev,TA,52,a+(i+.5)*bt,.3,v(74))
            for k in(74,77):n(ev,TR,k,a,b-a,72)
            n(ev,BR,38,a,min(1.2,b-a),108);n(ev,BR,50,a,min(1.2,b-a),100)
        if art=='warten':
            n(ev,CE,38,a,b-a,80);n(ev,CE,45,a,b-a,64);n(ev,CH_,62,a+.3,b-a-.3,60)
            for i in range(N//2+1):n(ev,TI,38,a+i*bt*2,.4,v(78));n(ev,TI,38,a+i*bt*2+.2,.4,v(56))
            n(ev,TR,81,a+(b-a)*.4,(b-a)*.6,58)
        if art=='held':
            t=a;st=max(.2,(b-a)/8.2)
            for k,l in th:
                if t>=b:break
                n(ev,HO,k-12,t,min(l*st*.95,b-t),100);n(ev,HO,k-24,t,min(l*st*.95,b-t),84);t+=l*st
            n(ev,CE,38,a,b-a,84);n(ev,CE,50,a,b-a,70);n(ev,TA,40,a,.8,104)
        if art=='voll':
            t=a
            for k,l in th*2:
                if t>=b:break
                d=min(l*bt*.95,b-t);n(ev,BR,k,t,d,118);n(ev,BR,k-12,t,d,108);n(ev,HO,k-12,t,d,108);t+=l*bt
            for i in range(N*2):n(ev,CE,bass[(i//8)%4]+(12 if i%2 else 0),a+i*bt/2,bt*.36,v(108))
            for i in range(N):n(ev,TA,(41,48)[i%2],a+i*bt,.4,v(116));n(ev,TI,(38,45)[i%2],a+i*bt,.3,v(92))
            for i in range(N//4+1):
                c=akk[i%4];[n(ev,CH_,k,a+i*4*bt,min(4*bt,max(.1,b-a-i*4*bt)),92) for k in c]
            n(ev,DRU,49,a,1,112)
        if art=='sanft':
            for k in(50,57,62,66,69):n(ev,CE,k,a,b-a,64)
            for i,k in enumerate((74,78,81,78)):
                if a+i*bt<b:n(ev,PI,k,a+i*bt,.9,62)
    cc=[[c,7,x] for c,x in((CE,112),(TR,66),(HO,112),(BR,106),(CH_,92),(TI,112),(TA,118),(PI,90),(DRU,92))]+[[c,91,74] for c in(0,1,2,3,4,5,6,7,9)]+[[CE,10,50],[HO,10,44],[BR,10,80]]
    a_=tempfile.mktemp('.json');b_=tempfile.mktemp('.raw');json.dump(dict(prog=PROG,cc=cc,ev=ev,dur=END+2),open(a_,'w'));subprocess.run(['node',M2.H+'/snd/spiel.mjs',a_,b_],check=True);x=np.fromfile(b_,dtype=np.float32).reshape(-1,2).astype(float);os.remove(a_);os.remove(b_);return x[:int(END*sr)]
