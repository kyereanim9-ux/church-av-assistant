cd /tmp/claude-0/s/818852894577/scratchpad/toon; rm -f l2.txt
for s in P1 P2 P3 P4 P5; do for f in hs_$s/${s}_*.png; do echo "file '$PWD/$f'"; echo "duration 0.0416667"; done; done > l2.txt
ffmpeg -y -v error -f concat -safe 0 -i l2.txt -i son2.wav -vf "fps=24,eq=brightness=0.015:saturation=1.04,vignette=PI/7,fade=t=in:d=0.3,fade=t=out:st=14.1:d=0.55,format=yuv420p" -af "volume=7dB,alimiter=limit=0.9" -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart essai-doudou.mp4
