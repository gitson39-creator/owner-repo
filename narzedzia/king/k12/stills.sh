#!/bin/bash
# usage: stills.sh "0,1,2" [SFRAC] [outdir]
cd "$(dirname "$0")"; export EGL_PLATFORM=surfaceless; bash mk.sh
ONLY=$1 SFRAC=${2:-0.5} RESX=${RESX:-360} SAMPLES=${SAMPLES:-6} nice /tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad/rb/blender-4.2.23-linux-x64/blender -b --factory-startup --python build.py -- stills $PWD/${3:-stills} > st.log 2>&1
echo DONE >> st.log
