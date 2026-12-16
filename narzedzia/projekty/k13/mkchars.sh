#!/bin/bash
# face atlases (KING faces.py, round-2 style: FS 1.45, LWK 1.9, nose L) + painted clothing -> faces/
cd "$(dirname "$0")"; K=../../king; O=faces; mkdir -p $O
f() { ATLAS=1 python3 $K/faces.py $O $1 "$2" > /dev/null & }
f vin     '{"nose":"L","mustache":true,"mustache_col":[34,22,16,255]}'
f guard   '{"nose":"big","mustache":true,"mustache_col":[96,62,40,255]}'
f cop     '{"nose":"L","stubble":true}'
f plumber '{"nose":"button","mustache":true,"mustache_col":[150,64,30,255],"freckles":true}'
f poet    '{"nose":"button","blush":true}'
f picasso '{"nose":"L","brow_w":0.06}'
wait
f dealer  '{"nose":"big","wrinkles":true,"mustache":true}'
f kid     '{"nose":"button","freckles":true,"blush":true}'
f bro     '{"nose":"button"}'
f crowd   '{"nose":"button"}'
wait
c() { python3 $K/cloth.py $O/$1.png "$2"; }
c vin_smock   '{"base":"#F4F4EE","trim":"#DCDCD2","trim2":"#B8B8B0","hem":0.06,"neck":0.07,"pattern":"dots","folds":20}'
c vin_suit    '{"base":"#6A4A2E","trim":"#F4EFE2","trim2":"#4A3220","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#3A2414"}'
c guard_c     '{"base":"#24305A","trim":"#1A2244","trim2":"#E8B030","hem":0.08,"neck":0.08,"belt":0.42,"belt_col":"#1A1A22","emblem":true}'
c cop_c       '{"base":"#1E2A5A","trim":"#C8202A","trim2":"#F0B429","hem":0.08,"neck":0.08,"belt":0.42,"belt_col":"#2A1A12","sash":true,"sash_col":"#F4EFE2"}'
c plumber_c   '{"base":"#2F6FC0","trim":"#1E4A8A","trim2":"#F0B429","hem":0.06,"neck":0.0,"belt":0.45,"belt_col":"#7A4A2A"}'
c poet_c      '{"base":"#3A3A44","trim":"#8A1E2A","trim2":"#E8B030","hem":0.0,"neck":0.09,"pattern":"dots"}'
c picasso_c   '{"base":"#FFFFFF","stripes":12,"stripe_col":"#1E2A5A","hem":0.0,"neck":0.0,"folds":6}'
c dealer_c    '{"base":"#7A6A5A","trim":"#4A3A2A","trim2":"#E8B030","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#3A2A1A"}'
c kid_c       '{"base":"#E8343A","trim":"#FFC93A","trim2":"#FFFFFF","hem":0.1,"neck":0.08,"pattern":"zigzag","dots":"#FFC93A"}'
c bro_c       '{"base":"#3E9A4A","stripes":8,"stripe_col":"#FFC93A","hem":0.08,"neck":0.06,"trim":"#2A6A32","trim2":"#FFFFFF","pattern":"zigzag"}'
for col in C8343A 2F6FC0 7A3FA0 3E9A4A E0B030 E86A2A 1E8A8A; do
  c crowd_$col "{\"base\":\"#$col\",\"trim\":\"#F4EFE2\",\"trim2\":\"#2A1A14\",\"hem\":0.1,\"neck\":0.07,\"pattern\":\"dots\"}"
done
echo chars ok $(ls $O | wc -l)
