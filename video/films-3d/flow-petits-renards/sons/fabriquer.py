import soundfile as sf,numpy as np,glob,os
SR=48000; rg=np.random.default_rng(3); O='sons/out/'; os.makedirs(O,exist_ok=True)
def L(p):
    a,s=sf.read(p,always_2d=True); a=a.mean(1); n=int(len(a)*SR/s); return np.interp(np.arange(n)*s/SR,np.arange(len(a)),a)
def F(x,lo,hi):
    X=np.fft.rfft(x,len(x)+4800); f=np.fft.rfftfreq(len(x)+4800,1/SR); return np.fft.irfft(X/(1+(f/hi)**4)**.5/(1+(lo/np.maximum(f,1))**4)**.5,len(x)+4800)[:len(x)]
def T(x,s=.03):   # commence pile au son
    i=np.argmax(np.abs(x)>s*np.abs(x).max()); return x[max(0,i-24):]
T3=lambda x:T(x,.35)
def fit(x,d,fo=.08):
    n=int(d*SR); x=np.pad(x[:n],(0,max(0,n-len(x)))); k=int(fo*SR); x[-k:]*=np.linspace(1,0,k)**2; x[:24]*=np.linspace(0,1,24); return x
def W(n,x,pk): x=x/np.abs(x).max()*10**(pk/20); sf.write(O+n+'.wav',x,SR,subtype='PCM_24'); print(n,round(len(x)/SR,2),'s pic',pk,'rms',round(20*np.log10(np.sqrt((x**2).mean())),1),'début ms',round(np.argmax(np.abs(x)>.05*np.abs(x).max())/48,1))
def P(x,r): return np.interp(np.arange(int(len(x)/r))*r,np.arange(len(x)),x)
g=lambda k:sorted(glob.glob(f'sons/b/{k}*.wav')); un=lambda x:x/np.abs(x).max()
W('lamp_click',fit(T3(F(L(g('lampe')[0]),80,9000)),.3),-6)
b=un(fit(T3(F(L(g('livre')[1]),60,1400)),.6)); c=un(fit(T3(F(L(g('tasse')[2]),250,5200)),.6)); W('cup_on_wood',b*.8+c*.55,-6)
b=un(fit(T3(F(L(g('livre')[3]),90,2600)),.4)); t=un(fit(T3(F(L(g('livre')[0]),700,6000)),.4)); W('phone_down',b+t*.28,-6)
x=np.zeros(3*SR)
for i,(t,v,r) in enumerate(((0,.75,1),(1.05,1,1.07),(2.05,.6,.95))): y=un(T(F(L(g('couv')[i]),350,7500))); y=P(y,r); k=int(t*SR); y=y[:len(x)-k]; x[k:k+len(y)]+=y*v
W('cutlery',fit(x,3,.2),-12)
def boucle(x,d,c=.5):
    n=int(d*SR); k=int(c*SR); x=np.tile(x,1+(n+k)//len(x))[:n+k]; w=np.linspace(0,np.pi/2,k); y=x[:n].copy(); y[:k]=x[:k]*np.sin(w)+x[n:n+k]*np.cos(w); return y
q=F(L(g('calme')[0]),45,1800); q/=np.std(q); r=boucle(q,6); W('night_room',r,-26)
o=F(L(g('oiseaux')[0]),900,5200); o/=np.std(o); m=min(len(o),len(q)); x=boucle(o[:m]+.35*q[:m],5); W('morning_kitchen',x,-20)
x=np.zeros(3*SR); t=0; A=[un(T(F(L(p),300,3800))) for p in g('pomme')]; i=0
for grp in((0,.17,.33,.52),(.95,1.11,1.29),(1.75,1.90,2.07,2.25,2.42)):
    for t in grp:
        y=P(A[i%len(A)],rg.uniform(1.25,1.6))[:int(.13*SR)].copy(); y*=np.exp(-np.arange(len(y))/SR/.035); k=int(t*SR); x[k:k+len(y)]+=y*rg.uniform(.55,1); i+=1
W('fox_nibble',fit(x,3,.15),-14)
