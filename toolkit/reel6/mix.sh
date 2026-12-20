#!/bin/bash
cd /home/claude/amdb/reel6; X=sfxdir/edit/sfx; D=35.2
ffmpeg -v error -y -i vo_raw.wav -filter_complex "[0]atrim=0.1:12.50,asetpts=PTS-STARTPTS,afade=t=out:st=12.36:d=0.04[a];[0]atrim=12.82:37.7,asetpts=PTS-STARTPTS,afade=t=in:d=0.03[b];[a][b]concat=n=2:v=0:a=1,atempo=1.1,adelay=120:all=1,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -ac 2 vo.wav
ffmpeg -v error -y -i music.wav -af "loudnorm=I=-30:TP=-6" -ar 48000 mus.wav
CUES="tick 0.02 tick 1.0 tick 2.0 tick 3.0 tick 4.0 tick 5.0 tick 6.0 whoosh 6.75 pop 8.0 typing 12.4 pop 14.6 ping 15.75 pop 19.19 pop 19.9 click 20.55 whoosh 20.95 pop 22.0 ping 25.4 pop 32.6"
IN="-i vo.wav -i mus.wav"; F=""; n=2; L="[0][1]"
set -- $CUES
while [ $# -gt 0 ]; do IN="$IN -i $X/$1.wav"; ms=$(python3 -c "print(int($2*1000))"); v=0.45; F="$F[$n]volume=$v,adelay=$ms:all=1[s$n];"; L="$L[s$n]"; n=$((n+1)); shift 2; done
ffmpeg -v error -y $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0:duration=longest,apad=whole_dur=$D,atrim=0:$D,volume=0.85,alimiter=limit=0.84:level=disabled[a]" -map "[a]" -ar 48000 -ac 2 mix.wav
ffmpeg -v info -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak"
