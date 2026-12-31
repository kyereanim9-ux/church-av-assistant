import json,subprocess,numpy as np,wave
SR=44100; rng=np.random.default_rng(4)
PL=json.load(open('plan.json')); O=PL['ordre']; at={}; t=0; D=PL['dur']; sc=lambda k:{'S3M':'S3','S3G':'S3','P1M':'P1','P1G':'P1'}.get(k,k)
for n in O: at[n]=t; t+=D[n]
at['Z']=t; D['Z']=5.5; T=t+5.5; N=int(T*SR); M=np.zeros((2,N+SR*4))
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
def voix(i,ts,room,wet,lvl=.13,pan=0,mur=0):
    x=load(f'vx/{i}.wav'); x=fft(x,70,14000); x/=np.sqrt((x[np.abs(x)>.02]**2).mean())/lvl; q=np.sqrt(np.convolve(x**2,np.ones(1323)/1323,'same')); x=x*np.minimum(1,(.16/np.maximum(q,1e-4)))**.35
    if mur: x=fft(x,90,520)*mur
    if i[2]=='O': b=fft(rng.standard_normal(len(x)),900,5000); en=np.convolve(np.abs(x),np.ones(700)/700,'same'); x=x+b/np.abs(b).max()*en*1.3
    put(rev(x,room,wet),ts,1,pan)
for k,v in PL['lev'].items():
    for i,s in v: voix(i,at[sc(k)]+s,*((1.2,.12) if k=='D' else (.35,.03) if k=='X' else (.55,.09)))
for n,i,s in PL['nar']: voix(i,at[n]+s,*({'O':(1.8,.28,.13,.4 if n=='P2' else -.4),'V':(2.2,.24,.14)}.get(i[2],(.35,.03,.135))))
for i,s in(('f_G0_2',.1),('f_M3_2',3.4)): voix(i,at['AA']+s,.8,.4,.13,.2,.55)
b=fft(rng.standard_normal(N),300,7000); b/=b.std(); mu=fft(b,60,650); mu/=mu.std(); lv=np.zeros(N); lm=np.zeros(N)
Q=dict(HK=(.018,.010),AA=(.004,.015),P1=(.020,.012),P2=(.016,.018),P3=(.016,.018),C=(.005,.016),D=(.003,.011),E=(.0015,.006),S1=(.010,.008),S2=(.010,.008),S3=(.010,.007),K=(.009,.007),F=(.008,.006),X=(.006,.005),Z=(.005,.005))
for n,(a,c) in Q.items(): i=int(at[n]*SR); j=int((at[n]+D[n])*SR); lv[i:j]=a; lm[i:j]=c
kk=np.ones(9000)/9000; lv=np.convolve(lv,kk,'same'); lm=np.convolve(lm,kk,'same'); put(b*lv+mu*lm,0)
for i in range(int(T*7)): ts=rng.uniform(0,T-.1); q=tt(.05); put(np.sin(2*np.pi*rng.uniform(1400,3800)*q)*np.exp(-q*140),ts,lv[min(N-1,int(ts*SR))]*rng.uniform(.5,2.2),rng.uniform(-.7,.7))
for n,g in dict(HK=.05,P1=.03,P2=.035,P3=.035,S1=.03,S2=.022,F=.014,X=.014).items():
    for k in range(int(D[n])): q=tt(.05); put(np.sin(2*np.pi*(2300 if k%2 else 1900)*q)*np.exp(-q*160)+.5*np.sin(2*np.pi*620*q)*np.exp(-q*90),at[n]+k+.3,g,-.3)
def drone(d): q=tt(d); return (np.sin(2*np.pi*46*q)+.6*np.sin(2*np.pi*69.5*q+np.sin(q*2))+.35*np.sin(2*np.pi*49*q))*np.sin(np.pi*np.minimum(1,q/d))**.6
b0=at['P1']+2; put(drone(at['C']+D['C']-b0),b0,.055)
for ts,d in((at['P1']+3.0,3.2),(at['P2'],2.4),(at['P3'],2.2)): q=tt(d); w=fft(rng.standard_normal(len(q)),180,900); put(rev(w/w.std()*np.sin(np.pi*q/d)**2,1.5,.3),ts,.035,.3)
def heart(ts,g):
    for o,a in((0,1),(.26,.75)): q=tt(.3); put(np.sin(2*np.pi*(58-40*q)*q)*np.exp(-q*17),ts+o,g*a)
c=at['C']; e0=at['E']
for k in range(4): heart(c+.3+k*.9,.28)
for k in range(3): heart(e0+.35+k*1.1,.26-.05*k)
q=tt(.9); r=fft(rng.standard_normal(len(q)),700,4200); put(r/r.std()*np.abs(np.sin(2*np.pi*2.6*q))**1.5*np.sin(np.pi*q/.9),c+.05,.030)
def click(ts,g,f=1700): q=tt(.35); put(rev((np.sin(2*np.pi*f*q)*np.exp(-q*55)+.7*np.sin(2*np.pi*f*1.53*q)*np.exp(-q*75)+.8*np.sin(2*np.pi*190*q)*np.exp(-q*45)),.5,.2),ts,g)
click(c+1.35,.16); click(e0+2.15,.13,1500); click(e0+2.32,.07,1250)
q=tt(1.6); s=fft(rng.standard_normal(len(q)),350,2600); put(s/s.std()*np.sin(np.pi*q/1.6)**2,e0+2.6,.016)
for ts in(at['S3']+1.2,at['S3']+2.3,at['K']+.5): q=tt(1.1); r=fft(rng.standard_normal(len(q)),500,3200); put(r/r.std()*np.sin(np.pi*q/1.1)**2,ts,.012)
for ts in(at['F']+.4,at['F']+3.0,at['F']+5.2):
    for f in(3150,4720,6900): q=tt(.5); put(np.sin(2*np.pi*f*q)*np.exp(-q*22),ts,.010,.2)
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
for o,L in(('HK',((.2,57),(1.7,64),(3.2,60),(4.7,59))),('AA',((.2,57),(1.7,64),(3.2,62),(4.6,60)))):
    for ts,m in L: note(m,at[o]+ts,.42)
d0=at['D']; seq=[45,64,69,72,41,65,69,72,48,64,67,76,43,62,67,71]; k=0; ts=d0+.2
while ts<d0+D['D']-1.4: note(seq[k%16],ts,.40 if k%4==0 else .28+.012*k); ts+=.92; k+=1
for ts,m in((.3,72),(1.9,69),(3.6,76),(5.6,74),(7.4,72),(9.2,69)): note(m,at['S1']+ts,.32); note(m-24,at['S1']+ts,.2)
ts=at['S3']+.3; k=0; ch=[[53,60,65,69],[48,60,64,67],[55,62,67,71],[45,60,64,69]]; top=[77,76,74,72,79,76,74,76]
while ts<T-4:
    c=ch[k%4]
    for j,m in enumerate(c): note(m-(12 if j==0 else 0),ts+j*.42,.52 if j==0 else .35)
    note(top[k%8],ts,.45); note(top[(k+3)%8]-5,ts+1.7,.26); strings(c,ts-.4,4.6,.013+.003*min(k,4)); ts+=3.4; k+=1
for m in(41,53,60,65,69,77): note(m,min(ts,T-3.6),.42,6)
put(rev(P[:N],2.3,.38,7),0,.10)
M=M[:,:N]*np.minimum(1,np.arange(N)[::-1]/(1.2*SR)); M=np.tanh(M*1.1)/1.1
with wave.open('son.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(M.T,-1,1)*32000).astype(np.int16).tobytes())
print('son',round(T,1),{k:round(v,1) for k,v in at.items()})
