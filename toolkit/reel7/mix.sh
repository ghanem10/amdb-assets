#!/bin/bash
cd /home/claude/amdb/reel7; X=sfxdir/edit/sfx; D=36.8
ffmpeg -v error -y -i vo_raw.wav -af "atrim=0.25:38.4,asetpts=PTS-STARTPTS,atempo=1.08,adelay=200:all=1,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -ac 2 vo.wav
ffmpeg -v error -y -i music.wav -af "loudnorm=I=-30:TP=-6" -ar 48000 mus.wav
CUES="whoosh 4.2 tick 5.7 whoosh 9.3 pop 11.0 pop 11.55 pop 12.1 whoosh 13.75 tick 15.3 tick 15.8 whoosh 17.0 tick 18.6 tick 19.5 whoosh 20.35 tick 22.2 tick 23.1 ping 24.9 whoosh 28.25 pop 34.0"
IN="-i vo.wav -i mus.wav"; F=""; n=2; L="[0][1]"
set -- $CUES
while [ $# -gt 0 ]; do IN="$IN -i $X/$1.wav"; ms=$(python3 -c "print(int($2*1000))"); v=0.45; F="$F[$n]volume=$v,adelay=$ms:all=1[s$n];"; L="$L[s$n]"; n=$((n+1)); shift 2; done
ffmpeg -v error -y $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0:duration=longest,apad=whole_dur=$D,atrim=0:$D,volume=0.85,alimiter=limit=0.84:level=disabled[a]" -map "[a]" -ar 48000 -ac 2 mix.wav
ffmpeg -v info -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak"
