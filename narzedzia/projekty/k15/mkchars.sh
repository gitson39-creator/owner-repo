#!/bin/bash
# face atlases (KING faces.py) + painted clothing -> faces/
cd "$(dirname "$0")"; K=../../king; O=faces; mkdir -p $O
f() { ATLAS=1 python3 $K/faces.py $O $1 "$2" > /dev/null & }
f mic     '{"nose":"big","mustache":true,"mustache_col":[52,34,22,255],"brow_w":0.06}'
f mick    '{"nose":"button","freckles":true,"blush":true}'
f mom     '{"nose":"button","lashes":true,"blush":true}'
f doc     '{"nose":"L","mustache":true,"mustache_col":[200,200,200,255],"wrinkles":true,"brow_col":[200,200,200,255]}'
f off     '{"nose":"big","stubble":true}'
f kid2    '{"nose":"button","blush":true,"freckles":true}'
f crowd   '{"nose":"button"}'
wait
c() { python3 $K/cloth.py $O/$1.png "$2"; }
c mic_c    '{"base":"#F4F2EA","stripes":9,"stripe_col":"#1E3A7A","hem":0.06,"neck":0.08,"trim":"#1E3A7A","trim2":"#C8202A"}'
c mic_st   '{"base":"#C8202A","trim":"#FFE27A","trim2":"#1A1A22","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#1A1A22","pattern":"dots","dots":"#FFE27A"}'
c mick_c   '{"base":"#E8343A","stripes":7,"stripe_col":"#FFFFFF","hem":0.08,"neck":0.06,"trim":"#A8202A","trim2":"#FFFFFF"}'
c mom_c    '{"base":"#3E9A4A","trim":"#F4EFE2","trim2":"#E0B030","hem":0.1,"neck":0.08,"pattern":"dots","dots":"#F4EFE2"}'
c doc_c    '{"base":"#F4F6F8","trim":"#D8DEE4","trim2":"#2F6FC0","hem":0.0,"neck":0.08,"folds":16}'
c off_c    '{"base":"#24305A","trim":"#F4EFE2","trim2":"#E0B030","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#1A1A22"}'
c kid2_c   '{"base":"#2F6FC0","trim":"#FFC93A","trim2":"#FFFFFF","hem":0.1,"neck":0.08,"pattern":"zigzag","dots":"#FFC93A"}'
for col in C8343A 2F6FC0 7A3FA0 3E9A4A E0B030 E86A2A 1E8A8A; do
  c crowd_$col "{\"base\":\"#$col\",\"trim\":\"#F4EFE2\",\"trim2\":\"#2A1A14\",\"hem\":0.1,\"neck\":0.07,\"pattern\":\"dots\"}"
done
echo chars ok $(ls $O | wc -l)
