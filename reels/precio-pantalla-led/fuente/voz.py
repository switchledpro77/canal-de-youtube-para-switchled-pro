import json,wave,numpy as np
from piper import PiperVoice,SynthesisConfig
d='../../.herramientas/modelo/vits-piper-es_MX-claude-high/es_MX-claude-high.onnx'
v=PiperVoice.load(d,config_path=d+'.json')
# (hablado, subtítulos por frase)
S=[
("¿Cuánto cuesta una pantalla led? Quizás menos de lo que imaginas.",["¿Cuánto cuesta una pantalla LED?","Quizás menos de lo que imaginas."]),
("Una pantalla pequeña, de unos seis por diez pies, empieza alrededor de seis mil novecientos noventa y nueve dólares. Eso es solo la pantalla.",["Una pantalla pequeña,","de unos 6 × 10 pies,","empieza alrededor de $6,999.","Eso es solo la pantalla."]),
("Pero el precio final depende de tres cosas. Uno: el tamaño. Mientras más grande la pantalla, más sube la inversión.",["Pero el precio final","depende de tres cosas.","Uno: el tamaño.","Mientras más grande la pantalla,","más sube la inversión."]),
("Dos: la instalación. Se cotiza aparte, con la parte eléctrica, la base y el soporte. Puede ser aérea, de piso, o con base.",["Dos: la instalación.","Se cotiza aparte, con la parte","eléctrica, la base y el soporte.","Puede ser aérea,","de piso,","o con base."]),
("Tres: la distancia. Si tu público está cerca, necesitas más resolución.",["Tres: la distancia.","Si tu público está cerca,","necesitas más resolución."]),
("Por eso, cada pantalla se cotiza según tu espacio.",["Por eso, cada pantalla","se cotiza según tu espacio."]),
("Mándanos las medidas, y te preparamos tu cotización. Escríbele a Suích, Led Pro.",["Mándanos las medidas","y te preparamos tu cotización.","Escríbele a Switch LEDPro."]),
]
sr=v.config.sample_rate; out=[np.zeros(int(.15*sr))]; t=.15; T=[]
for i,(s,c) in enumerate(S):
    a=np.concatenate([x.audio_float_array for x in v.synthesize(s,SynthesisConfig(length_scale=.95))])
    nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-400):nz[-1]+1500]; a=a/np.abs(a).max()*.85
    dur=len(a)/sr; n=[len(x)+3 for x in c]; k=0; caps=[]
    for x,m in zip(c,n): caps.append([t+dur*k/sum(n),t+dur*(k+m)/sum(n),x]); k+=m
    gap=2.2 if i==len(S)-1 else .4
    T.append(dict(s=t,e=t+dur+gap,v=t+dur,caps=caps)); out+=[a,np.zeros(int(gap*sr))]; t+=len(a)/sr+int(gap*sr)/sr
T[0]['s']=0
a=np.concatenate(out).astype(np.float32); np.save('voz.npy',a)
import soundfile as sf; sf.write('voz.wav',a,sr)
json.dump(dict(total=t,scenes=T),open('tl.json','w'),ensure_ascii=False); print(round(t,1),[round(x['s'],1) for x in T])
