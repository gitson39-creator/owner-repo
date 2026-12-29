#!/bin/bash
# przegląd wszystkich ujęć (początek i koniec) w 4 częściach naraz: ./klatki.sh katalog
mkdir -p $1; i=0; for r in 0:175 175:350 350:530 530:708; do i=$((i+1)); python3 ujecia.py $1/w$i.jpg $r 10 2 > $1/w$i.txt 2>&1 & done; wait; grep -hE "Error|SLOWO|ERR|krótkie" $1/w*.txt | sort -u
