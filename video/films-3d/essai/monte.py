import json,subprocess,os,sys
tl=json.load(open('tl.json')); SH=[s for s in tl['shots'] if s['n']!='Z']; Z=tl['shots'][-1]
F='/tmp/claude-0/s/818852894577/scratchpad/lum/video/saison2/fonts'
def ts(t): t=max(0,t); return f"{int(t//3600)}:{int(t//60)%60:02d}:{t%60:05.2f}"
st=lambda n,f,sz,col,it,mv,al=2,out=5:f"Style: {n},{f},{sz},{col},{col},&H00100804,&H90000000,1,{it},0,0,100,100,0,0,1,{out},3,{al},90,90,{mv},1"
H=["[Script Info]","PlayResX: 1080","PlayResY: 1920","WrapStyle: 0","[V4+ Styles]","Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
st('C','Nunito',68,'&H00FFFFFF',0,430),st('N','Nunito',66,'&H00D2EEFF',-1,430),st('O','Nunito',70,'&H00FFC49A',-1,430),st('V','Lora',86,'&H00D8F2FF',-1,400,2,8),st('Q','Nunito',84,'&H00FFFFFF',0,0,5),st('S','Nunito',50,'&H0060C8FF',0,420),
"[Events]","Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"]
ev=lambda a,b,s,t:H.append(f"Dialogue: 0,{ts(a)},{ts(b)},{s},,0,0,0,,{t}")
for s in tl['shots']:
    for c in s['caps']:
        a=s['s']+c['s']; b=s['s']+c['e']; who=c['who']; W=c['text'].replace(' ?','\u00a0?').split(' ')
        if who=='V':
            if 'Éphésiens' in c['text']: ev(a-.1,b+.8,'S','{\\fad(300,300)}ÉPHÉSIENS 4:26-27'); continue
            m=c['text'].index(' et ne'); wt=[w for w in c['w']]; k=next((o for q,o in wt if q.lower()=='donnez'),(b-a)*.6)-.35
            ev(a-.2,a+k,'V','{\\fad(350,150)}« Que le soleil ne se couche pas sur votre colère,'); ev(a+k,b+.3,'V','{\\fad(150,300)}et ne donnez pas accès au diable. »'); continue
        P=[];cur=[]
        for w in W:
            cur.append(w)
            if len(' '.join(cur))>=17 or w[-1] in '.,…?': P.append(cur);cur=[]
        if cur:P.append(cur)
        if len(P)>1 and len(' '.join(P[-1]))<9 and P[-2][-1][-1] not in '.,…?': x=P.pop(); P[-1]+=x
        i=0;st0=[]
        n=len(W)
        for p in P: q=min(len(c['w'])-1,round(i*len(c['w'])/n)); st0.append(a+c['w'][q][1] if i else a); i+=len(p)
        for j,p in enumerate(P): ev(st0[j]-.03,st0[j+1]-.03 if j+1<len(P) else b+.25,{'N':'N','O':'O'}.get(who,'C'),' '.join(p))
ev(Z['s']+.3,Z['s']+Z['d']-.1,'Q',"{\\fad(500,400)}Et l'autre…\\Nqu'est-ce qu'il porte,\\Nque tu ne vois pas\u00a0?"); ev(Z['s']+1.2,Z['s']+Z['d']-.1,'S','{\\fad(500,400)}LUMIÈRE POUR TON CŒUR')
open('s.ass','w').write('\n'.join(H))
P=[]
for s in (SH if 'tout' in sys.argv else []):
    f=f"seg_{s['n']}.mp4"; n=round(s['d']*24)
    P.append(subprocess.Popen(f"ffmpeg -y -v error -framerate 12 -i fr/{s['n']}_%04d.jpg -vf \"minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop_duration=1,scale=1080:1920:flags=lanczos,unsharp=5:5:.5\" -frames:v {n} -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p {f}",shell=True))
    if len(P)==4: [p.wait() for p in P]; P=[]
[p.wait() for p in P]
last=sorted(x for x in os.listdir('fr') if x.startswith('F_'))[-1]
subprocess.run(f"ffmpeg -y -v error -loop 1 -framerate 24 -i fr/{last} -vf \"scale=1080:1920,gblur=28,eq=brightness=-.22:saturation=.8\" -frames:v {round(Z['d']*24)} -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p seg_Z.mp4",shell=True,check=True)
open('l.txt','w').write(''.join(f"file 'seg_{s['n']}.mp4'\n" for s in tl['shots']))
subprocess.run(f"ffmpeg -y -v error -i son.wav -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 son_n.wav && ffmpeg -y -v error -f concat -safe 0 -i l.txt -i son_n.wav -vf \"ass=s.ass:fontsdir={F},fade=in:0:14\" -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart l-assiette-essai.mp4",shell=True,check=True)
