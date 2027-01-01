cd /tmp/claude-0/s/818852894577/scratchpad/toon; rm -f l2.txt
for s in hs_P1/P1 hs_P2/P2 hs_P3/P3 hs_P4/P4 hj_P5/P5; do for f in ${s}_*.png; do echo "file '$PWD/$f'"; echo "duration 0.0416667"; done; done > l2.txt
ffmpeg -y -v error -f concat -safe 0 -i l2.txt -i son2.wav -vf "fps=24,eq=gamma=1.22:contrast=1.03:saturation=1.05,vignette=PI/7,fade=t=in:d=0.3,fade=t=out:st=14.05:d=0.5,format=yuv420p" -af "volume=9dB,alimiter=limit=0.9" -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart essai-doudou-b.mp4
