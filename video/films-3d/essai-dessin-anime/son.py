import wave,numpy as np
SR=48000; D=14.63; N=int(SR*D); out=np.zeros((N,2)); rg=np.random.default_rng(3); TP=11.63
def load(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768; a=a.reshape(-1,w.getnchannels())[:,0]; return np.interp(np.arange(int(len(a)*SR/w.getframerate()))*w.getframerate()/SR,np.arange(len(a)),a)
def filt(x,lo,hi): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); F*=1/(1+(f/hi)**4)*(f/lo)**2/(1+(f/lo)**2); return np.fft.irfft(F,len(x))
def rev(x,d=.9,w=.12): 
    n=int(SR*d); ir=rg.standard_normal(n)*np.exp(-np.arange(n)/SR*6/d); ir=filt(ir,200,5000); ir/=np.sqrt((ir**2).sum()); L=len(x)+n; y=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L); y[:len(x)]+=x/w; return y*w
def put(x,t,g=1,pan=0):
    i=int(t*SR); x=x[:max(0,N-i)]; out[i:i+len(x),0]+=x*g*(1-max(0,pan)); out[i:i+len(x),1]+=x*g*(1+min(0,pan))
duck=np.ones(N)
for f,t in(('f_E1',.9),('f_E2',6.0)):
    v=load(f'../v2/vx/{f}.wav'); v=filt(v,90,11000); v*=.13/np.sqrt((v[np.abs(v)>.02]**2).mean()); put(rev(v),t,1); duck[int((t-.2)*SR):int((t*SR)+len(v))]=.55
k=np.hanning(int(.4*SR)); k/=k.sum(); duck=np.fft.irfft(np.fft.rfft(duck,2*N)*np.fft.rfft(k,2*N),2*N)[len(k)//2:len(k)//2+N]; duck[-SR//2:]=1
mus=np.zeros(N)
def note(m,t,v,d=3.5):
    q=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12); x=sum(a*np.sin(2*np.pi*f*h*(1+.0003*h*h)*q)*np.exp(-q*(1.1+.75*h)) for h,a in((1,1),(2,.42),(3,.20),(4,.09))); x*=np.minimum(1,q/.008)*np.minimum(1,(d-q)/.3); i=int(t*SR); x=x[:max(0,N-i)]; mus[i:i+len(x)]+=x*v
sq=[57,64,72,76,53,60,69,72,48,64,67,76,55,62,71,74]; t=.15; i=0
while t<TP-.9: note(sq[i%16],t,.055 if i%4 else .075); t+=.70; i+=1
for j,(m,dt) in enumerate(((48,0),(55,.0),(64,.12),(67,.3),(72,.48),(76,.72),(79,1.05),(84,1.5))): note(m,TP+.35+dt,.085,4)
y=rev(mus,1.8,.22)[:N]*.95*duck; out[:,0]+=y; out[:,1]+=y
r=filt(rg.standard_normal(N),500,6500); r=r/np.std(r)*.0055*np.interp(np.arange(N)/SR,[0,.4,TP,TP+.7,D],[0,1,1,.55,.45]); out+=r[:,None]
q=np.arange(int(.9*SR))/SR; put(filt((np.sin(2*np.pi*(310+90*q+14*np.sin(2*np.pi*23*q))*q)*.4+rg.standard_normal(len(q))*.25)*np.sin(np.pi*q/.9)**2,200,2600),TP-.25,.035,.6); q=np.arange(int(.2*SR))/SR; put(filt(np.sin(2*np.pi*170*q)*np.exp(-q*40)+rg.standard_normal(len(q))*np.exp(-q*90)*.5,80,4000),TP-.32,.16,.6)
out*=np.minimum(1,np.minimum(np.arange(N)/SR/.15,(D-np.arange(N)/SR)/.5))[:,None]; out=np.tanh(out*1.6)/1.6
w=wave.open('son.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
