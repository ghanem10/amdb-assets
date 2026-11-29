#!/bin/bash
# voice: 1.08x, 0.3 s lead, -15 LUFS; music -30 LUFS; SFX ~0.5 gain
cd /home/claude/amdb/reel4; X=sfxdir/edit/sfx
ffmpeg -v error -y -i vo_raw.wav -af "atempo=1.08,adelay=300:all=1,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -ac 2 vo.wav
ffmpeg -v error -y -i music.wav -af "loudnorm=I=-30:TP=-6" -ar 48000 mus.wav
# cue list: file time(s)
CUES="whoosh 7.0 whoosh 9.5 tick 10.76 typing 12.95 whoosh 15.6 tick 16.97 typing 19.0 whoosh 21.9 tick 23.26 typing 25.6 ping 28.4 ping 29.6 whoosh 31.6 pop 36.85"
IN="-i vo.wav -i mus.wav"; F=""; n=2; L="[0][1]"
set -- $CUES
while [ $# -gt 0 ]; do IN="$IN -i $X/$1.wav"; ms=$(python3 -c "print(int($2*1000))"); F="$F[$n]volume=0.5,adelay=$ms:all=1[s$n];"; L="$L[s$n]"; n=$((n+1)); shift 2; done
ffmpeg -v error -y $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0:duration=first,apad=whole_dur=39.6,atrim=0:39.6,alimiter=limit=0.89[a]" -map "[a]" -ar 48000 -ac 2 mix.wav
ffmpeg -v error -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak"
