cd /tmp/claude-0/s/818852894577/scratchpad/toon; rm -f l3.txt
for f in n3h/P?_*.png; do echo "file '$PWD/$f'"; echo "duration 0.0416667"; done > l3.txt
ffmpeg -y -v error -f concat -safe 0 -i l3.txt -i son2.wav -vf "fps=24,eq=gamma=1.15:contrast=1.03:saturation=1.05,scale=1080:1920:flags=lanczos,vignette=PI/8,fade=t=in:d=0.3,fade=t=out:st=14.05:d=0.5,format=yuv420p" -af "volume=9dB,alimiter=limit=0.9" -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart le-doudou-essai-3.mp4
