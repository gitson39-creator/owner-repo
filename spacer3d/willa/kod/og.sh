#!/bin/bash
# rownolegle: kazdy argument = lista panoram dla jednego procesu
W=/tmp/claude-0/s/020109963714/scratchpad/willa; cd $W
for g in "$@"; do (OMP_NUM_THREADS=2 timeout 115 venv/bin/python -W ignore kod/r_ogrod.py $g 2>&1 | grep -v WARN | tail -5) & done; wait
