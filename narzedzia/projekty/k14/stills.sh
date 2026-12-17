#!/bin/bash
# usage: stills.sh "s01,s02" [SFRAC] [outdir]   (empty list = all scenes)
cd "$(dirname "$0")"; source ../ss/env.sh; export EGL_PLATFORM=surfaceless; bash mk.sh
ONLY=$1 SFRAC=${2:-0.5} RESX=${RESX:-360} SAMPLES=${SAMPLES:-6} nice $BL -b --factory-startup --python build.py -- stills $PWD/${3:-st/v1} > ${3:-st/v1}.log 2>&1
echo STDONE >> ${3:-st/v1}.log
