import json,wave,numpy as np
from piper import PiperVoice,SynthesisConfig
d='modelo/vits-piper-es_MX-claude-high/es_MX-claude-high.onnx'
v=PiperVoice.load(d,config_path=d+'.json')
# (hablado, subtítulos por frase)
S=[
("¿Tu pantalla led muestra la imagen desordenada? Es el máping. Te enseño a hacerlo en Novastar.",["¿Tu pantalla LED muestra","la imagen desordenada?","Es el mapping.","Te enseño a hacerlo en NovaStar."]),
("Primero, anota tres datos: columnas, filas, y la resolución de cada panel.",["Primero, anota tres datos:","columnas, filas,","y la resolución de cada panel."]),
("Abre Nova ele ce te, y entra como usuario avanzado. La contraseña de fábrica es: admin.",["Abre NovaLCT y entra","como usuario avanzado.","La contraseña de fábrica es: admin."]),
("Ve a escrín configuréishon, y abre la pestaña escrín conékshon.",["Ve a Screen Configuration","y abre la pestaña Screen Connection."]),
("Indica una pantalla, y escribe tus columnas y tus filas.",["Indica una pantalla","y escribe tus columnas y tus filas."]),
("Elige el puerto de salida, y pon el tamaño de cada panel.",["Elige el puerto de salida","y pon el tamaño de cada panel."]),
("Ahora, lo más importante: arrastra el maus siguiendo el mismo camino que tu cable de red.",["Ahora, lo más importante:","arrastra el mouse siguiendo","el mismo camino que tu cable de red."]),
("Pulsa send tu járduer, ¡y listo! Cada panel muestra su parte. Guarda una copia del archivo.",["Pulsa Send to HW, ¡y listo!","Cada panel muestra su parte.","Guarda una copia del archivo."]),
("¿Necesitas ayuda con tu pantalla? Escríbele a Suích, Led Pro.",["¿Necesitas ayuda con tu pantalla?","Escríbele a Switch LEDPro."]),
]
sr=v.config.sample_rate; out=[np.zeros(int(.15*sr))]; t=.15; T=[]
for i,(s,c) in enumerate(S):
    a=np.concatenate([x.audio_float_array for x in v.synthesize(s,SynthesisConfig(length_scale=.95))])
    nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-400):nz[-1]+1500]; a=a/np.abs(a).max()*.85
    dur=len(a)/sr; n=[len(x)+3 for x in c]; k=0; caps=[]
    for x,m in zip(c,n): caps.append([t+dur*k/sum(n),t+dur*(k+m)/sum(n),x]); k+=m
    gap=2.2 if i==len(S)-1 else (.9 if i==7 else .4)
    T.append(dict(s=t,e=t+dur+gap,v=t+dur,caps=caps)); out+=[a,np.zeros(int(gap*sr))]; t+=len(a)/sr+int(gap*sr)/sr
T[0]['s']=0
a=np.concatenate(out).astype(np.float32); np.save('voz.npy',a)
import soundfile as sf; sf.write('voz.wav',a,sr)
json.dump(dict(total=t,scenes=T),open('tl.json','w'),ensure_ascii=False); print(round(t,1),[round(x['s'],1) for x in T])
