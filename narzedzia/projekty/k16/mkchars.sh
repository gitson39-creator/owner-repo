#!/bin/bash
# face atlases (KING faces.py) + painted clothing -> faces/
cd "$(dirname "$0")"; K=../../king; O=faces; mkdir -p $O
f() { ATLAS=1 python3 $K/faces.py $O $1 "$2" > /dev/null & }
f woj     '{"nose":"button","blush":true,"brow_col":[60,30,14,255]}'
f sol1    '{"nose":"big","mustache":true,"mustache_col":[58,36,20,255]}'
f sol2    '{"nose":"button","freckles":true,"blush":true}'
f sol3    '{"nose":"L","stubble":true}'
f boy     '{"nose":"button","blush":true,"brow_col":[30,20,14,255]}'
f spy     '{"nose":"big","mustache":true,"mustache_col":[30,22,16,255],"stubble":true}'
f off     '{"nose":"L","mustache":true,"mustache_col":[200,140,80,255]}'
f old1    '{"nose":"big","mustache":true,"mustache_col":[220,220,220,255],"wrinkles":true,"brow_col":[220,220,220,255]}'
f old2    '{"nose":"L","wrinkles":true,"brow_col":[210,210,210,255]}'
f crowd   '{"nose":"button"}'
wait
c() { python3 $K/cloth.py $O/$1.png "$2"; }
c fur      '{"base":"#9A6236","trim":"#7A4A28","trim2":"#C89A6A","hem":0.0,"neck":0.0,"folds":22}'
c khaki1   '{"base":"#8A8A52","trim":"#6E6E40","trim2":"#C8A040","hem":0.06,"neck":0.08,"belt":0.42,"belt_col":"#5A3A1E","folds":10}'
c khaki2   '{"base":"#7E8048","trim":"#62643A","trim2":"#C8A040","hem":0.06,"neck":0.08,"belt":0.42,"belt_col":"#5A3A1E","folds":10}'
c boy_c    '{"base":"#F2E6C8","trim":"#C8202A","trim2":"#2F6FC0","hem":0.1,"neck":0.08,"pattern":"zigzag","dots":"#C8202A"}'
c spy_c    '{"base":"#2A2A30","trim":"#1A1A20","trim2":"#8A8A90","hem":0.0,"neck":0.1,"belt":0.42,"belt_col":"#1A1A1A","folds":12}'
c off_c    '{"base":"#B8A070","trim":"#8A7448","trim2":"#C8202A","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#3A2410"}'
c old1_c   '{"base":"#3A4A3A","trim":"#2A362A","trim2":"#E0B030","hem":0.0,"neck":0.08,"stripes":0}'
c old2_c   '{"base":"#5A3A2A","trim":"#3A2418","trim2":"#E0B030","hem":0.0,"neck":0.08,"pattern":"dots","dots":"#8A6A4A"}'
for col in 8A8A52 7E8048 949A5A 6E7442; do
  c crowd_$col "{\"base\":\"#$col\",\"trim\":\"#5A5A34\",\"trim2\":\"#C8A040\",\"hem\":0.06,\"neck\":0.07,\"belt\":0.42,\"belt_col\":\"#5A3A1E\"}"
done
for col in C8343A 2F6FC0 3E9A4A E0B030; do
  c crowd_$col "{\"base\":\"#$col\",\"trim\":\"#F4EFE2\",\"trim2\":\"#2A1A14\",\"hem\":0.1,\"neck\":0.07,\"pattern\":\"dots\"}"
done
echo chars ok $(ls $O | wc -l)
