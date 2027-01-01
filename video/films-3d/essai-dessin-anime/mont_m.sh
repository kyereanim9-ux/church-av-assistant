cd /tmp/claude-0/s/818852894577/scratchpad/toon
ffmpeg -y -v error -framerate 24 -i fm/joie_%04d.jpg -framerate 24 -i fm/triste_%04d.jpg -filter_complex "[0]fade=t=in:d=0.25[a];[1]fade=t=in:d=0.3[b];[a][b]concat=n=2:v=1,unsharp=3:3:0.3,format=yuv420p" -c:v libx264 -crf 17 -movflags +faststart essai-vrais-mouvements.mp4
