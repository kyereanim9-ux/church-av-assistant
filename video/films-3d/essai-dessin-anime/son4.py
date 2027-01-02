# ambiance de la scène du doudou : piano doux, pas feutrés, tissu, vent dehors
src=open('son.py').read().split("duck=np.ones(N)")[0].replace("D=14.63","D=14.7"); exec(src)
mus=np.zeros(N)
def note(m,t,v,d=3.8):
    q=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12); x=sum(a*np.sin(2*np.pi*f*h*(1+.0003*h*h)*q)*np.exp(-q*(1.0+.75*h)) for h,a in((1,1),(2,.40),(3,.18),(4,.07))); x*=np.minimum(1,q/.010)*np.minimum(1,(d-q)/.3); i=int(t*SR); x=x[:max(0,N-i)]; mus[i:i+len(x)]+=x*v
C1,C2,C3,C4=2.3,4.2,7.3,11.5
for m,t,v in((57,.3,.07),(64,.9,.05),(69,1.5,.055),(72,2.1,.05), (53,2.5,.07),(60,3.0,.05),(69,3.5,.06),(76,4.0,.05), (48,4.5,.07),(55,5.0,.05),(64,5.5,.055),(67,6.0,.05),(72,6.5,.06), (53,7.3,.085),(60,7.3,.05),(69,7.7,.06),(72,8.1,.06),(77,8.6,.07),(76,9.2,.07),(72,9.8,.06),(55,10.1,.07),(67,10.5,.055),(74,10.9,.06),(48,11.5,.09),(60,11.5,.05),(64,11.8,.055),(67,12.1,.06),(72,12.5,.07),(76,13.0,.065),(84,13.6,.045)): note(m,t,v)
y=rev(mus,2.0,.24)[:N]; out[:,0]+=y; out[:,1]+=y

import glob
def es(p,lo=40,hi=12000,cible=None):
    w=wave.open(p); b=w.getsampwidth(); n=w.getnframes(); r=w.readframes(n); a=np.frombuffer(r,'<i2').astype(float)/32768 if b==2 else (np.frombuffer(r,np.uint8).reshape(-1,3).astype(np.int32)@np.array([1,256,65536])+2**23)%2**24/2**23-1 if b==3 else np.frombuffer(r,'<i4').astype(float)/2**31
    a=a.reshape(-1,w.getnchannels()).mean(1); s=w.getframerate(); a=np.interp(np.arange(int(len(a)*SR/s))*s/SR,np.arange(len(a)),a); a=filt(a,lo,hi); return a/np.abs(a).max()
def fond(p,lo,hi): a=es(p,lo,hi); a/=np.std(a); return np.tile(a,1+N//len(a))[:N]
v_=fond('es/vent.wav',90,2500); T=np.arange(N)/SR; g=np.interp(T,[0,C4-.05,C4+.1,D],[.0045,.0045,.020,.022]); out+=(v_*g)[:,None]
import json
B=sorted(glob.glob('es/bois_*.wav'))
for i,t in enumerate(json.load(open('pas4.json'))): x=es(B[i%len(B)],70,1100); put(x,t-.01,.085*(.85+.3*rg.random())*(.8 if i%2 else 1),float(rg.uniform(-.2,.2)))
X=[es(f'es/tissu_{k}.wav',250,6000) for k in(1,2)]
for i,(t,v) in enumerate(((C2+.30,.045),(C2+1.05,.05),(C2+1.55,.04),(C3+.1,.03))): put(X[i%2],t,v)
out*=np.minimum(1,np.minimum(T/.15,(D-T)/.9))[:,None]; out=np.tanh(out*1.6)/1.6
w=wave.open('son4.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
