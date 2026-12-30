import soundfile as sf, numpy as np, json, glob
from scipy.signal import resample_poly
from piper import PiperVoice,SynthesisConfig
class V:
    def __init__(s,d,n):s.v=PiperVoice.load(f"tts/x_{d}/{d}/{n}.onnx")
    def generate(s,t,sid=0,speed=1):
        c=list(s.v.synthesize(t,SynthesisConfig(speaker_id=sid if s.v.config.num_speakers>1 else None,length_scale=1/speed)))
        class R:pass
        r=R();r.samples=np.concatenate([x.audio_float_array for x in c]);r.sample_rate=c[0].sample_rate;return r
H=V("vits-piper-de_DE-thorsten-high","de_DE-thorsten-high");E=V("vits-piper-de_DE-thorsten_emotional-medium","de_DE-thorsten_emotional-medium")
# id, spoken, speed, engine/sid
L=[("a1","Hiltino Bohrino!",.84),("a2","Bohrt am Sonntag. Um sechs Uhr morgens!",1.12),
("b1","Passatino Kombino!",.84),("b2","Vierhunderttausend Kilometer. Und immer noch TÜF!",1.15),
("c1","Tornadello Düsello!",.84),("c2","Braucht keinen Wecker. Er ist der Wecker!",1.0),
("d1","A Dreihundertachtzigo Dickerino!",.84),("d2","Zwei Stockwerke. Null Parkplätze!",1.12),
("e1","Kämpfen sie? Nein.",1.05),("e2","Sie fusionieren!",.95),
("f1","Hilti!",.8),("f2","Passat!",.8),("f3","Tornado!",.8),("f4","A Dreihundertachtzig!",.95),
("g1","Nur einer kann sie stoppen.",1.08),("g2","Herr Müller, von nebenan!",1.0),
("i1","Bis nächsten Sonntag.",1.0)]
D={}
def trim(a):
    i=np.where(abs(a)>.012)[0];return a[max(0,i[0]-200):i[-1]+900]
def out(k,a,sr):
    a=trim(np.array(a,dtype=np.float32));a=resample_poly(a,48000//50,sr//50);a=a/abs(a).max()*.9
    sf.write(f"tts/{k}.wav",a,48000);D[k]=round(len(a)/48000,3)
for k,t,s in L:
    r=H.generate(t,sid=0,speed=s);out(k,r.samples,r.sample_rate)
for sid in (1,6):
    r=E.generate("Ruhezeit!",sid=sid,speed=.8);out(f"h{sid}",r.samples,r.sample_rate)
json.dump(D,open("dur.json","w"));print(D)
