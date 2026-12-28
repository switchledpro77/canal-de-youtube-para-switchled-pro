import numpy as np,json,soundfile as sf
from numpy import pi,sin
v=np.load('voz.npy');vs=22050;sr=44100;v=np.interp(np.arange(len(v)*2)/2,np.arange(len(v)),v)
n=len(v);t=np.arange(n)/sr;m=np.zeros(n);rng=np.random.default_rng(1);bt=60/104
def add(at,x):
    i=int(at*sr);x=x[:max(0,n-i)];m[i:i+len(x)]+=x
ch=[[45,57,60,64],[41,53,57,60],[48,55,60,64],[43,55,59,62]];f=lambda k:440*2**((k-69)/12)
k=0
while k*bt<n/sr:
    c=ch[(k//4)%4];b=k*bt;u=np.arange(int(.28*sr))/sr
    add(b,.55*sin(2*pi*(48*u+4.5*(1-np.exp(-u*28))))*np.exp(-u*13))
    h=np.arange(int(.05*sr))/sr;add(b+bt/2,.07*np.diff(rng.standard_normal(len(h)+1))*np.exp(-h*90))
    for j in range(2):
        u=np.arange(int(bt/2*sr))/sr;add(b+j*bt/2,.2*(sin(2*pi*f(c[0]-12)*u)+.3*sin(4*pi*f(c[0]-12)*u))*np.exp(-u*5)*np.minimum(1,u*200))
        q=c[1+(k*2+j)%3]+12;u=np.arange(int(.35*sr))/sr;add(b+j*bt/2,.07*sin(2*pi*f(q)*u+1.2*sin(4*pi*f(q)*u))*np.exp(-u*9))
    if k%4==0:
        u=np.arange(int(4*bt*sr))/sr
        for q in c[1:]: add(b,.045*(sin(2*pi*f(q)*u)+sin(2*pi*f(q)*1.004*u))*np.minimum(1,u*4)*np.minimum(1,(u[-1]-u)*4))
    k+=1
env=np.convolve(np.abs(v),np.ones(8820)/8820,'same');duck=1-.6*np.clip(env/.06,0,1)
m*=duck*.32*np.minimum(1,(n/sr-t)/1.8)
S=[x['s'] for x in json.load(open('tl.json'))['scenes']];fx=np.zeros(n)
for a in [S[2]+.75,S[2]+2,S[2]+4.7,S[3]+2.2,S[5]+.75,S[7]+1.05]:
    u=np.arange(int(.04*sr))/sr;i=int(a*sr);fx[i:i+len(u)]+=.35*sin(2*pi*1900*u)*np.exp(-u*160)
u=np.arange(int(.9*sr))/sr;i=int((S[7]+2.8)*sr)
for q in (72,76,79): fx[i:i+len(u)]+=.09*sin(2*pi*f(q)*u)*np.exp(-u*4)
sf.write('mix.wav',np.tanh(v*.9+m+fx),sr)
