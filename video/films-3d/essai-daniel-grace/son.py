import wave,numpy as np,json
src=open('../toon/son.py').read().split("duck=np.ones(N)")[0].replace("D=14.63","D=16.87"); exec(src)
V=json.load(open('vo.json')); duck=np.ones(N)
for f,t in V:
    v=load(f+'.wav'); v=filt(v,80,12000); v*=.125/np.sqrt((v[np.abs(v)>.02]**2).mean()); put(rev(v,.5,.05),t,1); duck[int(max(0,t-.2)*SR):int(t*SR)+len(v)]=.6
k=np.hanning(int(.4*SR)); k/=k.sum(); duck=np.convolve(duck,k,'same') if N<1e5 else np.fft.irfft(np.fft.rfft(duck,2*N)*np.fft.rfft(k,2*N),2*N)[len(k)//2:len(k)//2+N]; duck[-SR//2:]=1
mus=np.zeros(N)
def note(m,t,v,d=4.):
    q=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12); x=sum(a*np.sin(2*np.pi*f*h*(1+.0003*h*h)*q)*np.exp(-q*(1.0+.75*h)) for h,a in((1,1),(2,.40),(3,.18),(4,.07))); x*=np.minimum(1,q/.010)*np.minimum(1,(d-q)/.3); i=int(t*SR); x=x[:max(0,N-i)]; mus[i:i+len(x)]+=x*v
for m,t,v in((45,.2,.07),(60,.9,.045),(64,1.7,.05),(45,3.4,.06),(59,4.0,.045),(62,4.8,.05),(41,5.8,.07),(57,6.3,.05),(60,6.8,.055),(65,7.4,.05),(43,8.1,.075),(59,8.6,.05),(62,9.1,.055),(67,9.8,.05),(43,11.0,.07),(62,11.4,.05),(65,11.8,.05),(71,12.3,.06),(48,12.9,.095),(55,12.9,.06),(64,13.1,.06),(67,13.4,.065),(72,13.9,.07),(76,14.5,.07),(79,15.1,.05),(84,15.6,.035)): note(m,t,v)
y=rev(mus,2.0,.24)[:N]*duck; out+=y[:,None]
T=np.arange(N)/SR; r=filt(rg.standard_normal(N),500,6500); r/=np.std(r); r2=filt(rg.standard_normal(N),120,900); r2/=np.std(r2); g=np.interp(T,[0,.4,10,13,D],[0,.0075,.0065,.004,.0035]); out+=((r+.5*r2)*g)[:,None]
def tissu(t,d,a): q=np.arange(int(d*SR))/SR; put(filt(rg.standard_normal(len(q)),700,5000)*np.sin(np.pi*q/d)**2*(1+.5*np.sin(q*60)),t,a)
for t,d,a in((6.0,.7,.022),(8.4,.8,.022),(11.6,.4,.016)): tissu(t,d,a)
for t,a in((7.35,.07),(7.85,.08),(9.0,.05)): q=np.arange(int(.18*SR))/SR; put(filt(np.sin(2*np.pi*(85-110*q)*q)*np.exp(-q*36)*.9+rg.standard_normal(len(q))*np.exp(-q*60)*.25,45,1400),t,a)
out*=np.minimum(1,np.minimum(T/.15,(D-T)/.9))[:,None]; out=np.tanh(out*1.6)/1.6
w=wave.open('son.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
