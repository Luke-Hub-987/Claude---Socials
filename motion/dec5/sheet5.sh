#!/bin/bash
# ./sheet5.sh <video> <out.jpg> t1 t2 ...: a row of frames at phone size
v=$1; o=$2; shift 2; i=0; args=(); f=""
for t in "$@"; do args+=(-ss $t -i $v); f="$f[$i:v]scale=270:480,drawtext=text='$t':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black[f$i];"; i=$((i+1)); done
st=""; for ((k=0;k<i;k++)); do st="$st[f$k]"; done
ffmpeg -loglevel error -y "${args[@]}" -filter_complex "${f}${st}hstack=$i" -frames:v 1 $o
