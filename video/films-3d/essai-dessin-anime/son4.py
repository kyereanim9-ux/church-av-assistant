# ambiance de la scène du doudou : piano doux, pas feutrés, tissu, vent dehors
src=open('son.py').read().split("duck=np.ones(N)")[0].replace("D=14.63","D=14.7"); exec(src)
mus=np.zeros(N)
def note(m,t,v,d=3.8):
    q=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12); x=sum(a*np.sin(2*np.pi*f*h*(1+.0003*h*h)*q)*np.exp(-q*(1.0+.75*h)) for h,a in((1,1),(2,.40),(3,.18),(4,.07))); x*=np.minimum(1,q/.010)*np.minimum(1,(d-q)/.3); i=int(t*SR); x=x[:max(0,N-i)]; mus[i:i+len(x)]+=x*v
C1,C2,C3,C4=2.3,4.2,7.3,11.5
for m,t,v in((57,.3,.07),(64,.9,.05),(69,1.5,.055),(72,2.1,.05), (53,2.5,.07),(60,3.0,.05),(69,3.5,.06),(76,4.0,.05), (48,4.5,.07),(55,5.0,.05),(64,5.5,.055),(67,6.0,.05),(72,6.5,.06), (53,7.3,.085),(60,7.3,.05),(69,7.7,.06),(72,8.1,.06),(77,8.6,.07),(76,9.2,.07),(72,9.8,.06),(55,10.1,.07),(67,10.5,.055),(74,10.9,.06),(48,11.5,.09),(60,11.5,.05),(64,11.8,.055),(67,12.1,.06),(72,12.5,.07),(76,13.0,.065),(84,13.6,.045)): note(m,t,v)
y=rev(mus,2.0,.24)[:N]; out[:,0]+=y; out[:,1]+=y
v_=filt(rg.standard_normal(N),150,900); v_/=np.std(v_); T=np.arange(N)/SR; g=np.interp(T,[0,C4-.05,C4+.1,D],[.0035,.0035,.016,.018])*(1+.5*np.sin(T*.9)); out+=(v_*g)[:,None]
import json
for t in json.load(open('pas4.json')):
    q=np.arange(int(.16*SR))/SR; put(filt(np.sin(2*np.pi*(95-120*q)*q)*np.exp(-q*38)*.9+rg.standard_normal(len(q))*np.exp(-q*60)*.35,50,1600),t,.085,float(rg.uniform(-.2,.2)))
for t,d,a in((C2+.35,.35,.03),(C2+1.15,.55,.04),(C3+.1,.5,.025)):
    q=np.arange(int(d*SR))/SR; put(filt(rg.standard_normal(len(q)),900,6000)*np.sin(np.pi*q/d)**2*(1+.5*np.sin(q*70)),t,a)
out*=np.minimum(1,np.minimum(T/.15,(D-T)/.9))[:,None]; out=np.tanh(out*1.6)/1.6
w=wave.open('son4.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
