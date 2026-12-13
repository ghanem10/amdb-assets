#!/bin/bash
cd /home/claude/amdb/reel5; X=sfxdir/edit/sfx; D=38.4
ffmpeg -v error -y -i vo_raw.wav -af "atempo=1.08,adelay=300:all=1,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -ac 2 vo.wav
ffmpeg -v error -y -i music.wav -af "loudnorm=I=-30:TP=-6" -ar 48000 mus.wav
CUES="pop 0.25 pop 5.21 tick 6.69 whoosh 8.45 typing 11.69 typing 14.19 typing 19.56 ping 22.89 whoosh 24.45 whoosh 28.45 pop 34.37"
IN="-i vo.wav -i mus.wav"; F=""; n=2; L="[0][1]"
set -- $CUES
while [ $# -gt 0 ]; do IN="$IN -i $X/$1.wav"; ms=$(python3 -c "print(int($2*1000))"); F="$F[$n]volume=0.5,adelay=$ms:all=1[s$n];"; L="$L[s$n]"; n=$((n+1)); shift 2; done
ffmpeg -v error -y $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0:duration=first,apad=whole_dur=$D,atrim=0:$D,alimiter=limit=0.89[a]" -map "[a]" -ar 48000 -ac 2 mix.wav
ffmpeg -v error -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak"
