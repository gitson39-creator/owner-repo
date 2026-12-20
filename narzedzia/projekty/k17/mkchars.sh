#!/bin/bash
# face atlases (KING faces.py) + painted clothing -> faces/
cd "$(dirname "$0")"; K=../../king; O=faces; mkdir -p $O
f() { ATLAS=1 python3 $K/faces.py $O $1 "$2" > /dev/null & }
f jul     '{"nose":"button","lashes":true,"blush":true,"freckles":true,"brow_col":[150,100,50,255]}'
f kid     '{"nose":"button","lashes":true,"blush":true,"freckles":true,"brow_col":[170,120,60,255]}'
f mom     '{"nose":"button","lashes":true,"blush":true,"brow_col":[60,36,20,255]}'
f dad     '{"nose":"L","mustache":true,"mustache_col":[120,80,40,255],"brow_col":[110,74,40,255]}'
f wc1     '{"nose":"big","mustache":true,"mustache_col":[30,22,16,255]}'
f wc2     '{"nose":"L","stubble":true}'
f wc3     '{"nose":"button","brow_col":[30,20,14,255]}'
f crowd   '{"nose":"button"}'
wait
c() { python3 $K/cloth.py $O/$1.png "$2"; }
c jul_c    '{"base":"#F2C94A","trim":"#E07A2A","trim2":"#FFFFFF","hem":0.1,"neck":0.08,"pattern":"zigzag","dots":"#FFFFFF","folds":12}'
c jul2_c   '{"base":"#B8A070","trim":"#8A7448","trim2":"#3E8A3A","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#5A3A1E","folds":10}'
c kid_c    '{"base":"#8AC8F0","trim":"#2F6FC0","trim2":"#FFFFFF","hem":0.1,"neck":0.08,"pattern":"dots","dots":"#FFFFFF"}'
c mom_c    '{"base":"#2F6FC0","trim":"#1E4A8A","trim2":"#F4E8C8","hem":0.08,"neck":0.08,"pattern":"dots","dots":"#F4E8C8"}'
c dad_c    '{"base":"#C8B488","trim":"#8A7448","trim2":"#3E8A3A","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#3A2410","folds":10}'
c wc1_c    '{"base":"#C8343A","trim":"#8A2028","trim2":"#F4E8C8","hem":0.0,"neck":0.08,"folds":12}'
c wc2_c    '{"base":"#3E7AB0","trim":"#2A5A8A","trim2":"#F4E8C8","hem":0.0,"neck":0.08,"stripes":1,"stripe_col":"#5A9AD0"}'
c wc3_c    '{"base":"#E8E0C8","trim":"#8A7448","trim2":"#C8343A","hem":0.0,"neck":0.08,"folds":12}'
c hosp_c   '{"base":"#DDEEF8","trim":"#9AC0D8","trim2":"#FFFFFF","hem":0.0,"neck":0.08,"pattern":"dots","dots":"#9AC0D8"}'
for col in C8343A 2F6FC0 3E9A4A E0B030 8A5AA8 F4E8C8; do
  c crowd_$col "{\"base\":\"#$col\",\"trim\":\"#2A1A14\",\"trim2\":\"#F4EFE2\",\"hem\":0.1,\"neck\":0.07,\"pattern\":\"dots\"}"
done
echo chars ok $(ls $O | wc -l)
