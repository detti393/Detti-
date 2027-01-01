"""Stimmen v2: viele Aufnahmen, natürlichste Betonung wählen, Figur über Größe (Resampling) statt Vocoder trennen."""
import sys;sys.path.insert(0,'.')
from cand import *
from fractions import Fraction
from scipy.signal import resample_poly,butter,sosfilt,sosfiltfilt
FIG=dict(l=(1,1.05),j=(5,.95),g=(9,.93),p=(6,1.0),f=(2,1.03),o=(9,.96),b=(8,1.0),t=(8,.97),x=(7,1.2))
def trim(x):
    i=np.where(abs(x)>.012*abs(x).max())[0];x=x[max(0,i[0]-600):i[-1]+4200].copy();x[:240]*=np.linspace(0,1,240);x[-2800:]*=np.linspace(1,0,2800)**.8;return x
def klang(x):
    sr=48000;b=lambda a,c:sosfilt(butter(2,[a,c],'band',fs=sr,output='sos'),x)
    x=sosfilt(butter(2,75,'high',fs=sr,output='sos'),x);y=x+.18*b(120,260)-.12*b(350,600)+.28*b(2500,5200)+.15*b(6500,11000)
    e=np.sqrt(np.maximum(1e-9,sosfiltfilt(butter(1,18,'low',fs=sr,output='sos'),y**2)));r=np.sqrt((y[abs(y)>.02]**2).mean());y=y*np.minimum(1.6,(r/np.maximum(e,r*.12))**.38);return y/abs(y).max()*.85
def nimm(k,texte,speed,n=14,ziel=14,gr=None):
    sid,g=FIG[k[0]];g=gr or g;R=[]
    for i in range(n):
        t=texte[i%len(texte)];x,sr=say(t,sid,speed*(1+(i%3-1)*.05)/g,(16,24,32)[i%3]);x=np.array(x,dtype=float)
        if len(x)<sr*.2 or abs(x).max()<.02:continue
        fr=Fraction(48000/sr/g).limit_denominator(400);x=trim(resample_poly(x,fr.numerator,fr.denominator))
        try:m,e=f0(x,48000)
        except Exception:m,e=0,0
        if not np.isfinite(e):m,e=0,0
        R.append((abs(e-ziel),e,m,t,x))
    R.sort(key=lambda a:a[0]);best=None
    for d,e,m,t,x in R[:max(6,n//2)]:
        z=klang(x);h=asr(resample_poly(z,1,3).astype(np.float32),16000);q=difflib.SequenceMatcher(None,N(h),N(t)).ratio();s=q*4-d*.09
        if best is None or s>best[0]:best=(s,q,e,m,t,h,z)
    return best
