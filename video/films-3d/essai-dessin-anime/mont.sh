cd /tmp/claude-0/s/818852894577/scratchpad/toon
python3 - <<'P'
import json
t=json.load(open('../v2/tx.json')); L=[]
for n,s,e in(('f_E1',.9,5.9),('f_E2',6.0,11.2)):
    for i,(x,a) in enumerate(t[n]): L.append((x,s+a,s+(t[n][i+1][1] if i+1<len(t[n]) else e-s)))
F='../lum/video/saison2/fonts/Nunito.ttf'; o=[]
for i,(x,a,b) in enumerate(L): open(f'c{i}.txt','w').write(x); o.append(f"drawtext=fontfile={F}:textfile=c{i}.txt:fontsize=68:fontcolor=white:borderw=7:bordercolor=black@0.75:x=(w-tw)/2:y=h*0.80:alpha='min(1,(t-{a})/0.12)':enable='between(t,{a},{b-.02:.2f})'")
open('vf.txt','w').write(','.join(o)+',unsharp=3:3:.3,fade=t=in:d=.3,fade=t=out:st=14.2:d=.42,format=yuv420p')
P
ffmpeg -y -v error -framerate 24 -i fb/%04d.jpg -i son.wav -filter_script:v vf.txt -af "volume=4dB,alimiter=limit=.85" -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -shortest -movflags +faststart essai-petite-fille.mp4
