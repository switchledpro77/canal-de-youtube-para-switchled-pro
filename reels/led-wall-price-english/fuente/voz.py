import json,wave,numpy as np
from piper import PiperVoice,SynthesisConfig
d='../../.herramientas/modelo/vits-piper-en_US-ljspeech-high/en_US-ljspeech-high.onnx'
v=PiperVoice.load(d,config_path=d+'.json')
# (hablado, subtítulos por frase)
S=[
("How much does an L E D wall cost? Maybe less than you think.",["How much does an LED wall cost?","Maybe less than you think."]),
("A small wall, about ten by six feet, starts at around six thousand, nine hundred ninety nine dollars. That's for the screen only.",["A small wall,","about 10 × 6 feet,","starts at around $6,999.","That's for the screen only."]),
("But the final price depends on three things. One: size. The bigger the wall, the bigger the investment.",["But the final price","depends on three things.","One: size.","The bigger the wall,","the bigger the investment."]),
("Two: installation. It's quoted separately, with electrical work, base and support. It can hang from above, sit on the floor, or stand on a base.",["Two: installation.","It's quoted separately, with","electrical work, base and support.","It can hang from above,","sit on the floor,","or stand on a base."]),
("Three: distance. If your audience sits close, you need more resolution.",["Three: distance.","If your audience sits close,","you need more resolution."]),
("That's why every wall is quoted for your space.",["That's why every wall","is quoted for your space."]),
("Send us your measurements, and we'll prepare your quote. Message Switch, L E D Pro.",["Send us your measurements","and we'll prepare your quote.","Message Switch LEDPro."]),
]
sr=v.config.sample_rate; out=[np.zeros(int(.15*sr))]; t=.15; T=[]
for i,(s,c) in enumerate(S):
    a=np.concatenate([x.audio_float_array for x in v.synthesize(s,SynthesisConfig(length_scale=.97))])
    nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-400):nz[-1]+1500]; a=a/np.abs(a).max()*.85
    dur=len(a)/sr; n=[len(x)+3 for x in c]; k=0; caps=[]
    for x,m in zip(c,n): caps.append([t+dur*k/sum(n),t+dur*(k+m)/sum(n),x]); k+=m
    gap=2.2 if i==len(S)-1 else .4
    T.append(dict(s=t,e=t+dur+gap,v=t+dur,caps=caps)); out+=[a,np.zeros(int(gap*sr))]; t+=len(a)/sr+int(gap*sr)/sr
T[0]['s']=0
a=np.concatenate(out).astype(np.float32); np.save('voz.npy',a)
import soundfile as sf; sf.write('voz.wav',a,sr)
json.dump(dict(total=t,scenes=T),open('tl.json','w'),ensure_ascii=False); print(round(t,1),[round(x['s'],1) for x in T])
