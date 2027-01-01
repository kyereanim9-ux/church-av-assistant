import json,subprocess,glob
PL=json.load(open('plan.json'));TX=json.load(open('tx.json'));O=PL['ordre'];sc=lambda k:{'S3M':'S3','S3G':'S3','P1M':'P1','P1G':'P1'}.get(k,k);at={};t=0
for n in O: at[n]=t;t+=PL['dur'][n]
F='../lum/video/saison2/fonts'; ts=lambda t:f"0:{int(t//60):02d}:{t%60:05.2f}"
st=lambda n,f,sz,c,it,mv:f"Style: {n},{f},{sz},{c},{c},&H00100804,&H90000000,1,{it},0,0,100,100,0,0,1,5,3,2,90,90,{mv},1"
H=["[Script Info]","PlayResX: 1080","PlayResY: 1920","WrapStyle: 0","[V4+ Styles]","Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",st('C','Nunito',68,'&H00FFFFFF',0,400),st('N','Nunito',66,'&H00D2EEFF',-1,400),st('O','Nunito',70,'&H00FFC49A',-1,400),st('V','Lora',88,'&H00D8F2FF',-1,380).replace(',1,5,3,2,',',1,9,5,2,'),st('S','Nunito',54,'&H0060C8FF',0,420).replace(',1,5,3,2,',',1,7,4,2,'),st('Q','Nunito',82,'&H00FFFFFF',0,0).replace(',2,90,90,0,1',',5,90,90,0,1'),"[Events]","Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"]
L=[(i,at[sc(k)]+s) for k,v in PL['lev'].items() for i,s in v]+[(i,at[k]+s) for k,i,s in PL['nar']]
for i,s in L:
    if i=='f_V1':
        H.append(f"Dialogue: 0,{ts(s-.2)},{ts(s+2.45)},V,,0,0,0,,{{\\fad(350,150)}}« Que le soleil ne se couche pas sur votre colère,"); H.append(f"Dialogue: 0,{ts(s+2.45)},{ts(s+5.3)},V,,0,0,0,,{{\\fad(150,300)}}et ne donnez pas accès au diable. »"); H.append(f"Dialogue: 0,{ts(s)},{ts(s+5.3)},S,,0,0,300,,{{\\fad(350,300)}}ÉPHÉSIENS 4:26-27"); continue
    d=len(json.load(open(f'vx/{i}.json'))['env'])/48; X=TX[i]
    for j,(x,o) in enumerate(X): H.append(f"Dialogue: 0,{ts(s+o)},{ts(s+(X[j+1][1] if j+1<len(X) else d+.2))},{'N' if '_N' in i else 'O' if '_O' in i else 'C'},,0,0,0,,{x}")
Z=t
H.append(f"Dialogue: 0,{ts(Z+.3)},{ts(Z+5.4)},Q,,0,0,0,,{{\\fad(500,400)}}Ne dors pas\\Nsur ta colère."); H.append(f"Dialogue: 0,{ts(Z+1.7)},{ts(Z+5.4)},S,,0,0,620,,{{\\fad(500,400)\\fs62\\c&HFFFFFF&}}Demande à l'autre ce qu'il porte."); H.append(f"Dialogue: 0,{ts(Z+2.4)},{ts(Z+5.4)},S,,0,0,420,,{{\\fad(500,400)}}LUMIÈRE POUR TON CŒUR")
open('s.ass','w').write('\n'.join(H)); P=[]
for n in O: P.append(subprocess.Popen(f"ffmpeg -y -v error -framerate 12 -i ff/{n}_%04d.jpg -vf \"minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop_duration=1,scale=1080:1920:flags=lanczos,unsharp=5:5:.4\" -frames:v {round(PL['dur'][n]*24)} -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p seg_{n}.mp4",shell=True))
[p.wait() for p in P]; last=sorted(glob.glob('ff/F_*'))[-1]; subprocess.run(f"ffmpeg -y -v error -loop 1 -framerate 24 -i {last} -vf \"scale=1080:1920,gblur=60,eq=brightness=-0.16:saturation=0.9\" -frames:v 132 -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p seg_Z.mp4",shell=True,check=True); O=O+['Z']; open('l.txt','w').write(''.join(f"file 'seg_{n}.mp4'\n" for n in O))
subprocess.run(f"ffmpeg -y -v error -i son.wav -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 son_n.wav && ffmpeg -y -v error -f concat -safe 0 -i l.txt -i son_n.wav -vf \"ass=s.ass:fontsdir={F},fade=in:0:14\" -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart l-assiette-v2.mp4",shell=True,check=True)
