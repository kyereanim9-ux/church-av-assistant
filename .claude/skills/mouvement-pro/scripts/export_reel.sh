#!/bin/bash
# Prépare une vidéo verticale pour Instagram / YouTube : couleurs bt709 étiquetées, H.264, son présent.
# Usage : export_reel.sh entree.mp4 sortie.mp4
set -eu
IN="$1"; OUT="$2"
[ "$IN" != "$OUT" ] || { echo "Entrée et sortie identiques : refusé"; exit 1; }
# étiquette de départ : la matrice lue dans le fichier, sinon bt601 (ce que ffmpeg fait depuis des PNG)
M=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_space -of csv=p=0 "$IN")
case "$M" in bt709) SRC=bt709;; *) SRC=bt601;; esac
VF="scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos:in_color_matrix=$SRC:out_color_matrix=bt709:out_range=tv,pad=1080:1920:-1:-1:0x0B0B0F,setsar=1,format=yuv420p"
TAG="-color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ENC="-c:v libx264 -profile:v high -crf 17 -preset medium $TAG -c:a aac -b:a 192k -ar 48000 -movflags +faststart"
if ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$IN" | grep -q .; then
  ffmpeg -y -v error -i "$IN" -vf "$VF" $ENC "$OUT"
else
  ffmpeg -y -v error -i "$IN" -f lavfi -i anullsrc=r=48000:cl=stereo -vf "$VF" -map 0:v -map 1:a -shortest $ENC "$OUT"
fi
ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,color_range,color_space -of compact "$OUT"
