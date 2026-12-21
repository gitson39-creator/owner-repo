#!/bin/bash
# face atlases (KING faces.py) + painted clothing -> faces/
cd "$(dirname "$0")"; K=../../king; O=faces; mkdir -p $O
f() { ATLAS=1 python3 $K/faces.py $O $1 "$2" > /dev/null & }
f wit     '{"nose":"L","brow_col":[60,40,24,255],"brow_w":0.055}'
f jan     '{"nose":"big","stubble":true,"brow_col":[40,28,18,255]}'
f edek    '{"nose":"button","freckles":true,"brow_col":[150,100,50,255]}'
f g1      '{"nose":"hook","brow_col":[40,30,20,255],"brow_w":0.06}'
f g2      '{"nose":"big","mustache":true,"mustache_col":[60,40,24,255]}'
f wife    '{"nose":"button","lashes":true,"blush":true,"brow_col":[90,60,36,255]}'
f comm    '{"nose":"hook","stubble":true,"brow_col":[30,20,14,255],"brow_w":0.065}'
f lon     '{"nose":"L","mustache":true,"mustache_col":[190,150,90,255],"brow_col":[160,120,70,255]}'
f kid     '{"nose":"button","lashes":true,"blush":true,"freckles":true,"brow_col":[150,100,50,255]}'
f crowd   '{"nose":"button"}'
wait
c() { python3 $K/cloth.py $O/$1.png "$2"; }
c wit_c    '{"base":"#7A6A58","trim":"#4A3E30","trim2":"#2A2420","hem":0.0,"neck":0.08,"folds":14,"belt":0.42,"belt_col":"#3A2E24"}'
c witu_c   '{"base":"#6E7442","trim":"#4A5030","trim2":"#E8B030","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#5A3A1E","folds":10}'
c pris_c   '{"base":"#5A6A8A","trim":"#3E4A66","trim2":"#D8D8D0","hem":0.0,"neck":0.06,"stripes":16,"stripe_col":"#D8D8D0","folds":8}'
c guard_c  '{"base":"#6A7066","trim":"#4A4E48","trim2":"#2A2A2A","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#2A2420","folds":10}'
c wife_c   '{"base":"#7A3A4A","trim":"#5A2434","trim2":"#F4E8C8","hem":0.08,"neck":0.08,"pattern":"dots","dots":"#E8C8B0"}'
c comm_c   '{"base":"#3A4234","trim":"#2A3024","trim2":"#C8202A","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#1A1A14","folds":10}'
c lon_c    '{"base":"#8A7A4A","trim":"#6A5A34","trim2":"#E8B030","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#4A3420","folds":10}'
c kid_c    '{"base":"#E8E8E8","trim":"#D8202A","trim2":"#FFFFFF","hem":0.1,"neck":0.08,"pattern":"dots"}'
c jail_c   '{"base":"#5A5A58","trim":"#3A3A38","trim2":"#8A8A88","hem":0.0,"neck":0.08,"folds":14}'
for col in 7A6A58 4A5A6A 8A4A3A 6A6A4A 3A3A44 9A8A6A; do
  c crowd_$col "{\"base\":\"#$col\",\"trim\":\"#2A1A14\",\"trim2\":\"#F4EFE2\",\"hem\":0.0,\"neck\":0.07,\"folds\":12}"
done
c crowd_pris '{"base":"#5A6A8A","trim":"#3E4A66","trim2":"#D8D8D0","hem":0.0,"neck":0.06,"stripes":16,"stripe_col":"#D8D8D0","folds":6}'
c crowd_guard '{"base":"#6A7066","trim":"#4A4E48","trim2":"#2A2A2A","hem":0.0,"neck":0.08,"folds":8}'
for col in D8202A FFFFFF 3A5A8A E8B030; do
  c crowd_m$col "{\"base\":\"#$col\",\"trim\":\"#2A1A14\",\"trim2\":\"#F4EFE2\",\"hem\":0.08,\"neck\":0.07,\"pattern\":\"dots\"}"
done
echo chars ok $(ls $O | wc -l)
