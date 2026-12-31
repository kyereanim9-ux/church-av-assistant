import json,subprocess,numpy as np,wave
SR=44100; rng=np.random.default_rng(4)
PL=json.load(open('plan.json')); O=['S1','S2','S3']; at={}; t=0
for n in O: at[n]=t; t+=PL['dur'][n]
T=t; N=int(T*SR); M=np.zeros((2,N+SR*4))
def load(p,ch=1):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).copy()
def fft(x,lo,hi):
    f=np.fft.rfftfreq(len(x),1/SR); X=np.fft.rfft(x); X*=1/(1+(f/max(hi,1))**6)*(1-1/(1+(f/max(lo,.01))**6)); return np.fft.irfft(X,len(x))
def rev(x,d=1.6,wet=.25,seed=1):
    n=int(d*SR); ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/SR*6/d); ir=fft(ir,200,4500); ir/=np.sqrt((ir**2).sum()); L=len(x)+n; m=1<<(L-1).bit_length()
    return np.pad(x,(0,n))+wet*np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(ir,m),m)[:L]
def put(x,ts,g=1,pan=0):
    a=int(ts*SR); 
    if a<0: x=x[-a:]; a=0
    e=min(M.shape[1],a+len(x)); x=x[:e-a]*g; M[0,a:e]+=x*(1-max(0,pan)); M[1,a:e]+=x*(1+min(0,pan))
def tt(d): return np.arange(int(d*SR))/SR
def voix(i,ts,room,wet,lvl=.13):
    x=load(f'vx/{i}.wav'); x=fft(x,70,14000); x/=np.sqrt((x[np.abs(x)>.02]**2).mean())/lvl; q=np.sqrt(np.convolve(x**2,np.ones(1323)/1323,'same')); x*=np.minimum(1,(.16/np.maximum(q,1e-4)))**.35; put(rev(x,room,wet),ts)
for k,v in PL['lev'].items():
    for i,s in v: voix(i,at[k[:2]]+s,.55,.09)
for sc,i,s in PL['nar']: voix(i,at[sc]+s,.35,.03,.14)
b=fft(rng.standard_normal(N),300,7000); b/=b.std(); mu=fft(b,60,650); mu/=mu.std(); put(b*.011+mu*.008,0)
for i in range(int(T*6)): q=tt(.05); put(np.sin(2*np.pi*rng.uniform(1400,3800)*q)*np.exp(-q*140),rng.uniform(0,T-.1),.011*rng.uniform(.5,2.2),rng.uniform(-.7,.7))
for k in range(int(T)-6): q=tt(.05); put(np.sin(2*np.pi*(2300 if k%2 else 1900)*q)*np.exp(-q*160)+.5*np.sin(2*np.pi*620*q)*np.exp(-q*90),k+.3,.028*max(.2,1-k/20),-.3)
for ts in(at['S3']+1.2,at['S3']+2.3): q=tt(1.1); r=fft(rng.standard_normal(len(q)),500,3200); put(r/r.std()*np.sin(np.pi*q/1.1)**2,ts,.012)
P=np.zeros(N+SR*8)
def note(m,ts,v,d=5):
    q=tt(d); fr=440*2**((m-69)/12); w=sum(np.sin(2*np.pi*fr*k*q*(1+.00018*k*k))*g*np.exp(-q*(.7+.62*k)) for k,g in((1,1),(2,.42),(3,.17),(4,.08),(5,.03))); w*=np.minimum(1,q/.010)*np.minimum(1,(d-q)/.4)*v; a=int(ts*SR); e=min(len(P),a+len(w)); 
    if a<len(P): P[a:e]+=w[:e-a]
def strings(ms,ts,d,v):
    q=tt(d); x=0
    for m in ms:
        f=440*2**((m-69)/12)
        for de in(-.18,.0,.21): x=x+sum(np.sin(2*np.pi*(f+de*f/220)*k*q+.25*np.sin(2*np.pi*5*q+k))/k**1.7 for k in range(1,7))
    put(rev(x/len(ms)*np.sin(np.pi*np.clip(q/d,0,1))**.8,2,.4),ts,v)
for ts,m in((.3,69),(1.9,72),(3.6,64),(5.4,67),(7.4,65),(9.2,72),(11.0,64)): note(m,ts,.34); note(m-24,ts+.02,.22)
ts=at['S3']+.6; k=0; ch=[[53,60,65,69],[48,60,64,67],[55,62,67,71],[45,60,64,69]]; top=[77,76,74,72]
while ts<T-3.2:
    c=ch[k%4]
    for j,m in enumerate(c): note(m-(12 if j==0 else 0),ts+j*.42,.5 if j==0 else .34)
    note(top[k%4],ts,.42); strings(c,ts-.4,4.6,.013+.004*k); ts+=3.4; k+=1
for m in(41,53,60,65,69,77): note(m,min(ts,T-3.2),.4,6)
put(rev(P[:N],2.3,.38,7),0,.095)
M=M[:,:N]*np.minimum(1,np.arange(N)[::-1]/(1.0*SR)); M=np.tanh(M*1.1)/1.1
with wave.open('son.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(M.T,-1,1)*32000).astype(np.int16).tobytes())
print('son',T)
