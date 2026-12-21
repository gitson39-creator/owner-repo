#!/bin/bash
# face atlases (KING faces.py) + painted clothing -> faces/
cd "$(dirname "$0")"; K=../../king; O=faces; mkdir -p $O
f() { ATLAS=1 python3 $K/faces.py $O $1 "$2" > /dev/null & }
f tsu     '{"nose":"button","brow_col":[30,22,16,255],"brow_w":0.055}'
f tsuo    '{"nose":"button","wrinkles":true,"brow_col":[200,200,200,255]}'
f boss    '{"nose":"L","mustache":true,"mustache_col":[40,30,24,255],"brow_col":[30,22,16,255],"brow_w":0.06}'
f col     '{"nose":"button","brow_col":[30,22,16,255]}'
f kid     '{"nose":"button","lashes":true,"blush":true,"brow_col":[30,22,16,255]}'
f crowd   '{"nose":"button"}'
wait
c() { python3 $K/cloth.py $O/$1.png "$2"; }
c tsu_c    '{"base":"#8A8458","trim":"#6A6440","trim2":"#E8DCB0","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#5A4A2A","folds":12}'
c tsuo_c   '{"base":"#3A3A4A","trim":"#2A2A34","trim2":"#E8E8E8","hem":0.0,"neck":0.08,"folds":12}'
c boss_c   '{"base":"#6A6A70","trim":"#4A4A50","trim2":"#F4F0E4","hem":0.0,"neck":0.08,"folds":12,"belt":0.42,"belt_col":"#2A2A2A"}'
c col_c    '{"base":"#7A7448","trim":"#5A5434","trim2":"#E8DCB0","hem":0.0,"neck":0.08,"folds":12}'
c kid_c    '{"base":"#F4F4F4","trim":"#1A2A5A","trim2":"#FFFFFF","hem":0.1,"neck":0.08,"pattern":"dots"}'
for col in 2A3A6A 8A8458 E8E0D0 6A4A3A 4A5A4A C8B898; do
  c crowd_$col "{\"base\":\"#$col\",\"trim\":\"#2A1A14\",\"trim2\":\"#F4EFE2\",\"hem\":0.0,\"neck\":0.07,\"folds\":12}"
done
echo chars ok $(ls $O | wc -l)
