import json,subprocess,glob
PL=json.load(open('plan.json'));TX=json.load(open('tx.json'));O=['S1','S2','S3'];at={};t=0
for n in O: at[n]=t;t+=PL['dur'][n]
F='../lum/video/saison2/fonts'; ts=lambda t:f"0:{int(t//60):02d}:{t%60:05.2f}"
st=lambda n,f,sz,c,it,mv:f"Style: {n},{f},{sz},{c},{c},&H00100804,&H90000000,1,{it},0,0,100,100,0,0,1,5,3,2,90,90,{mv},1"
H=["[Script Info]","PlayResX: 1080","PlayResY: 1920","WrapStyle: 0","[V4+ Styles]","Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",st('C','Nunito',68,'&H00FFFFFF',0,400),st('N','Nunito',66,'&H00D2EEFF',-1,400),"[Events]","Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"]
L=[(i,at[k[:2]]+s) for k,v in PL['lev'].items() for i,s in v]+[(i,at[k]+s) for k,i,s in PL['nar']]
for i,s in L:
    d=len(json.load(open(f'vx/{i}.json'))['env'])/48; X=TX[i]
    for j,(x,o) in enumerate(X): H.append(f"Dialogue: 0,{ts(s+o)},{ts(s+(X[j+1][1] if j+1<len(X) else d+.2))},{'N' if i[0]=='N' else 'C'},,0,0,0,,{x}")
open('s.ass','w').write('\n'.join(H)); P=[]
for n in O: P.append(subprocess.Popen(f"ffmpeg -y -v error -framerate 12 -i fr/{n}_%04d.jpg -vf \"minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop_duration=1,scale=1080:1920:flags=lanczos,unsharp=5:5:.4\" -frames:v {round(PL['dur'][n]*24)} -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p seg_{n}.mp4",shell=True))
[p.wait() for p in P]; open('l.txt','w').write(''.join(f"file 'seg_{n}.mp4'\n" for n in O))
subprocess.run(f"ffmpeg -y -v error -i son.wav -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 son_n.wav && ffmpeg -y -v error -f concat -safe 0 -i l.txt -i son_n.wav -vf \"ass=s.ass:fontsdir={F},fade=in:0:14\" -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart scene-pardon.mp4",shell=True,check=True)
