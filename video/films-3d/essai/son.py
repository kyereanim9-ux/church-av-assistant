import os,certifi,json,subprocess,asyncio,hashlib
certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import edge_tts,numpy as np,wave
SR=44100; rng=np.random.default_rng(4); os.makedirs('tts',exist_ok=True)
VO={'N':("fr-FR-VivienneMultilingualNeural","-9%","-2Hz"),'E':("fr-FR-EloiseNeural","-13%","+0Hz"),'G':("fr-FR-DeniseNeural","-9%","-2Hz"),'M':("fr-CH-FabriceNeural","-10%","-2Hz"),'V':("fr-FR-HenriNeural","-10%","-4Hz"),'O':("fr-FR-RemyMultilingualNeural","-16%","-16Hz")}
# plan : durée mini, répliques (qui, texte, pause avant), fin
SH=[('A',[('N',"J'avais sept ans.",1.6),('N',"Et je connaissais leurs disputes par cœur.",.35)],.7),
('B',[('G',"Deux heures de retard. Tu aurais pu appeler.",.7),('M',"Pas ce soir. S'il te plaît.",.45)],.7),
('G',[('O',"Il s'en fiche de toi.",1.2)],.9),
('H',[('O',"Elle ne voit jamais rien.",.9),('M',"Je n'en peux plus.",.7)],.6),
('C',[('N',"Il a pris son manteau.",1.0)],1.1),
('D',[('E',"Seigneur…",.9),('E',"dis à papa que maman a réchauffé son assiette trois fois.",.5),('E',"Et dis à maman… que papa pleure dans la voiture, avant de rentrer.",.7)],1.1),
('E',[],4.6),
('I',[('M',"Trois fois ?",.9),('G',"Tu pleures… tout seul ?",.8),('V',"Que le soleil ne se couche pas sur votre colère, et ne donnez pas accès au diable.",2.3),('V',"Éphésiens 4, versets 26 et 27.",.35)],1.0),
('F',[('N',"On a mangé froid, à minuit moins cinq.",1.0),('N',"C'est le meilleur repas de ma vie.",.6)],1.6),
('Z',[],4.2)]
def load(p,ch=1):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).copy()
async def one(who,txt,p):
    for i in range(6):
        try:
            v,r,h=VO[who]; W=[];A=bytearray()
            async def go():
                async for c in edge_tts.Communicate(txt,v,rate=r,pitch=h,boundary="WordBoundary").stream():
                    if c['type']=='audio':A.extend(c['data'])
                    elif c['type']=='WordBoundary':W.append([c['text'],c['offset']/1e7])
            await asyncio.wait_for(go(),12); assert A; open(p,'wb').write(A); json.dump(W,open(p+'.json','w')); return
        except Exception as e: err=e; await asyncio.sleep(1)
    raise err
def key(w,t): return 'tts/'+hashlib.md5((w+str(VO[w])+t).encode()).hexdigest()[:12]+'.mp3'
async def allv():
    await asyncio.gather(*[one(w,t,key(w,t)) for _,L,_ in SH for w,t,_ in L if not os.path.exists(key(w,t)+'.json')])
asyncio.run(allv())
def fft(x,lo,hi):
    f=np.fft.rfftfreq(len(x),1/SR); X=np.fft.rfft(x); X*=1/(1+(f/max(hi,1))**6)*(1-1/(1+(f/max(lo,.01))**6)); return np.fft.irfft(X,len(x))
def rev(x,d=1.6,wet=.25,seed=1):
    n=int(d*SR); ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/SR*6/d); ir=fft(ir,200,4500); ir/=np.sqrt((ir**2).sum()); L=len(x)+n; m=1<<(L-1).bit_length()
    return np.pad(x,(0,n))+wet*np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(ir,m),m)[:L]
t=0; TL=[]; VC=[]; 
for nm,L,end in SH:
    s=t; c=0; caps=[]
    for w,tx,pa in L:
        c+=pa; x=load(key(w,tx)); a=np.abs(x)>.01; i0=max(0,np.argmax(a)-1500); i1=len(x)-np.argmax(a[::-1])+2500; x=x[i0:i1]; x/=np.sqrt((x[np.abs(x)>.02]**2).mean())/.13
        W=[[q,max(0,o-i0/SR)] for q,o in json.load(open(key(w,tx)+'.json'))]; d=len(x)/SR; VC.append((w,nm,s+c,x)); caps.append(dict(who=w,text=tx,s=round(c,3),e=round(c+d,3),w=W)); c+=d
    c+=end; du=round(c*12)/12; TL.append(dict(n=nm,s=s,d=du,caps=caps)); t=s+du
T=t; N=int(T*SR); M=np.zeros((2,N+SR*4)); at={x['n']:x for x in TL}
def put(x,ts,g=1,pan=0):
    a=int(ts*SR); 
    if a<0: x=x[-a:]; a=0
    e=min(M.shape[1],a+len(x)); x=x[:e-a]*g; M[0,a:e]+=x*(1-max(0,pan)); M[1,a:e]+=x*(1+min(0,pan))
env={}
for w,nm,ts,x in VC:
    y=x
    if w=='O': b=fft(rng.standard_normal(len(x)),900,5000); en=np.convolve(np.abs(x),np.ones(700)/700,'same'); y=rev(x*1.15+b/np.abs(b).max()*en*1.3,1.8,.28,3)
    elif w in'GMB' and nm=='B': y=rev(x,.6,.22)
    elif w=='E': y=rev(x*.95,1.2,.14)
    elif w=='V': y=rev(x,2.4,.28)
    elif w in 'GM': y=rev(x,.6,.10)
    else: y=rev(x,.5,.05)
    put(y,ts,1.0,0 if w!='O' else (.45 if nm=='G' else -.45))
    e=np.sqrt(np.convolve(x**2,np.ones(2205)/2205,'same')); d=env.setdefault(nm+w,[0]*int(at[nm]['d']*12+2))
    for k in range(len(d)):
        i=int((k/12-(ts-at[nm]['s']))*SR); 
        if 0<=i<len(e): d[k]=round(float(min(1,e[i]/.2)),3)
def tt(d): return np.arange(int(d*SR))/SR
# pluie : dehors étouffée dans le couloir, plus présente en cuisine, presque muette pendant le silence
base=fft(rng.standard_normal(N),300,7000); base/=base.std(); mu=fft(base,60,650); mu/=mu.std(); lv=np.zeros(N); lm=np.zeros(N)
for x,(a,b) in dict(A=(.004,.016),B=(.024,.012),G=(.018,.02),H=(.018,.02),C=(.006,.018),D=(.003,.012),E=(.0015,.007),I=(.012,.008),F=(.009,.007),Z=(.006,.006)).items():
    i=int(at[x]['s']*SR); j=int((at[x]['s']+at[x]['d'])*SR); lv[i:j]=a; lm[i:j]=b
kk=np.ones(9000)/9000; lv=np.convolve(lv,kk,'same'); lm=np.convolve(lm,kk,'same'); put(base*lv+mu*lm,0)
for i in range(int(T*7)):  # gouttes sur la vitre
    ts=rng.uniform(0,T-.1); q=tt(.05); g=lv[min(N-1,int(ts*SR))]; put(np.sin(2*np.pi*rng.uniform(1400,3800)*q)*np.exp(-q*140),ts,g*rng.uniform(.5,2.5),rng.uniform(-.7,.7))
# horloge
for nm in 'BGHIF':
    for k in range(int(at[nm]['d'])): 
        q=tt(.05); put((np.sin(2*np.pi*(2300 if k%2 else 1900)*q)*np.exp(-q*160)+.5*np.sin(2*np.pi*620*q)*np.exp(-q*90)),at[nm]['s']+k+.3,.035 if nm!='F' else .02,-.3)
# dispute étouffée derrière la porte (A)
for w,tx,o in(('G',"Deux heures de retard. Tu aurais pu appeler.",.2),('M',"Pas ce soir. S'il te plaît.",2.7),('M',"Je n'en peux plus.",4.4)):
    x=load(key(w,tx)); put(rev(fft(x,90,520),.8,.4)*2.0,o,.33,.2)
# ombre : souffle grave
def drone(d): q=tt(d); return (np.sin(2*np.pi*46*q)+.6*np.sin(2*np.pi*69.5*q+np.sin(q*2))+.35*np.sin(2*np.pi*49*q))*np.sin(np.pi*np.minimum(1,q/d))**.6
b0=at['B']['s']; put(drone(at['C']['s']+at['C']['d']-b0),b0,.055)
for ts,d in((b0+.6,3.2),(at['G']['s'],2.4),(at['H']['s'],2.2)):
    q=tt(d); w=fft(rng.standard_normal(len(q)),180,900); put(rev(w/w.std()*np.sin(np.pi*q/d)**2,1.5,.3),ts,.035,.3)
def heart(ts,g):
    for o,a in((0,1),(.26,.75)): q=tt(.3); put(np.sin(2*np.pi*(58-40*q)*q)*np.exp(-q*17),ts+o,g*a)
c=at['C']['s']; 
for k in range(4): heart(c+.4+k*.95,.30)
e0=at['E']['s']
for k in range(3): heart(e0+.35+k*1.15,.26-.05*k)
# manteau, poignée, main qui lâche
q=tt(.9); r=fft(rng.standard_normal(len(q)),700,4200); put(r/r.std()*np.abs(np.sin(2*np.pi*2.6*q))**1.5*np.sin(np.pi*q/.9),c+.05,.030)
def click(ts,g,f=1700): q=tt(.35); put(rev((np.sin(2*np.pi*f*q)*np.exp(-q*55)+.7*np.sin(2*np.pi*f*1.53*q)*np.exp(-q*75)+.8*np.sin(2*np.pi*190*q)*np.exp(-q*45)),.5,.2),ts,g)
click(c+1.05,.16); click(e0+2.15,.13,1500); click(e0+2.32,.07,1250)
q=tt(1.6); s=fft(rng.standard_normal(len(q)),350,2600); put(s/s.std()*np.sin(np.pi*q/1.6)**2,e0+2.7,.016)  # souffle
for ts in(at['F']['s']+.5,at['F']['s']+3.1,at['F']['s']+5.0): # couverts
    for f in(3150,4720,6900): q=tt(.5); put(np.sin(2*np.pi*f*q)*np.exp(-q*22),ts,.010,.2)
# piano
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
for ts,m in((.4,57),(1.9,64),(3.4,60),(4.9,59)): note(m,ts,.45)
d0=at['D']['s']; D=at['D']['d']; seq=[45,64,69,72,41,65,69,72,48,64,67,76,43,62,67,71]; k=0; ts=d0+.2
while ts<d0+D-1.6: note(seq[k%16],ts,.42 if k%4==0 else .30+.012*k); ts+=.92; k+=1
i0=at['I']['s']; end=T-.8; ch=[[53,60,65,69],[48,60,64,67],[55,62,67,71],[45,60,64,69]]; top=[77,76,74,72,79,76,74,76]; ts=i0+3.2; k=0
note(72,i0+.3,.35); note(69,i0+1.9,.35)
while ts<end-2.5:
    cc=ch[k%4]
    for j,m in enumerate(cc): note(m-(12 if j==0 else 0),ts+j*.42,.62 if j==0 else .42)
    note(top[k%8],ts,.55); note(top[(k+3)%8]-5,ts+1.7,.32); strings([cc[0],cc[1],cc[2],cc[3]+0],ts-.4,4.6,.020+.004*min(k,4)); ts+=3.4; k+=1
for m in(41,53,60,65,69,77): note(m,min(ts,T-3.6),.42,6)
P=rev(P[:N],2.3,.38,7); put(P,0,.11)
M=M[:,:N]; g=np.minimum(1,np.arange(N)[::-1]/(1.2*SR)); M*=g; pk=np.abs(M).max(); M=np.tanh(M*1.1)/1.1
with wave.open('son.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(M.T,-1,1)*32000).astype(np.int16).tobytes())
json.dump(dict(total=T,shots=TL,env=env),open('tl.json','w'),ensure_ascii=False,indent=0)
print('total',round(T,1),'pic',round(pk,2),[(x['n'],round(x['s'],1),round(x['d'],1)) for x in TL])
