#!/bin/bash
# face atlases (KING faces.py) + painted clothing -> faces/
cd "$(dirname "$0")"; K=../../king; O=faces; mkdir -p $O
f() { ATLAS=1 python3 $K/faces.py $O $1 "$2" > /dev/null & }
f ein     '{"nose":"big","mustache":true,"mustache_col":[244,242,236,255],"wrinkles":true,"brow_w":0.07,"brow_col":[236,234,228,255]}'
f har     '{"nose":"L","brow_w":0.05}'
f haro    '{"nose":"L","wrinkles":true,"brow_col":[200,200,200,255]}'
f son     '{"nose":"big","mustache":true,"mustache_col":[52,34,22,255]}'
f boss    '{"nose":"big","mustache":true,"mustache_col":[150,150,150,255],"wrinkles":true}'
f rep     '{"nose":"button","stubble":true}'
wait
f kid     '{"nose":"button","freckles":true,"blush":true}'
f friend  '{"nose":"button","blush":true}'
f friendo '{"nose":"button","wrinkles":true}'
f grand   '{"nose":"button","lashes":true,"blush":true}'
f sci     '{"nose":"button","lashes":true}'
f sci2    '{"nose":"L","mustache":true}'
f crowd   '{"nose":"button"}'
wait
c() { python3 $K/cloth.py $O/$1.png "$2"; }
c ein_c    '{"base":"#8A7A6A","trim":"#6A5A4A","trim2":"#F4EFE2","hem":0.06,"neck":0.08,"pattern":"dots","folds":18}'
c ein_gown '{"base":"#A8D0E8","trim":"#7AB0D0","trim2":"#FFFFFF","hem":0.0,"neck":0.06,"dots":"#FFFFFF"}'
c har_c    '{"base":"#F4F6F8","trim":"#D8DEE4","trim2":"#2F6FC0","hem":0.0,"neck":0.08,"folds":16}'
c haro_c   '{"base":"#8A5A3A","trim":"#6A4228","trim2":"#E8D8B0","hem":0.06,"neck":0.08,"pattern":"zigzag"}'
c son_c    '{"base":"#6A4A2E","trim":"#F4EFE2","trim2":"#4A3220","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#3A2414"}'
c boss_c   '{"base":"#24305A","trim":"#F4EFE2","trim2":"#C8202A","hem":0.0,"neck":0.08,"belt":0.42,"belt_col":"#1A1A22"}'
c rep_c    '{"base":"#C8A870","trim":"#8A6A3A","trim2":"#4A3220","hem":0.0,"neck":0.09,"belt":0.45,"belt_col":"#6A4A2A"}'
c kid_c    '{"base":"#E8343A","trim":"#FFC93A","trim2":"#FFFFFF","hem":0.1,"neck":0.08,"pattern":"zigzag","dots":"#FFC93A"}'
c friend_c '{"base":"#3E9A4A","stripes":8,"stripe_col":"#FFC93A","hem":0.08,"neck":0.06,"trim":"#2A6A32","trim2":"#FFFFFF","pattern":"zigzag"}'
c grand_c  '{"base":"#7A3FA0","trim":"#F4EFE2","trim2":"#E0B030","hem":0.1,"neck":0.08,"pattern":"dots","dots":"#F4EFE2"}'
c sci_c    '{"base":"#F4F6F8","trim":"#D8DEE4","trim2":"#1E8A8A","hem":0.0,"neck":0.08,"folds":16}'
for col in C8343A 2F6FC0 7A3FA0 3E9A4A E0B030 E86A2A 1E8A8A; do
  c crowd_$col "{\"base\":\"#$col\",\"trim\":\"#F4EFE2\",\"trim2\":\"#2A1A14\",\"hem\":0.1,\"neck\":0.07,\"pattern\":\"dots\"}"
done
echo chars ok $(ls $O | wc -l)
