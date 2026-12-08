#!/bin/bash
# Render PIG WAR (k6) a potem NAPOLEON RABBITS (k7) w osobnym kontenerze. Uruchom z katalogu repo: bash render_pack/run_kr67.sh
# Wymaga paczek: eiffel_pack (baza m3d/kr/common/fonty), mh_targets_pack, kr67_pack.
set -e
S=/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad
R=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p $S/rb /root/.fonts
[ -d $S/m3d/mpfb_src ] || tar -xJf $R/render_pack/eiffel_pack.tar.xz -P
tar -xJf $R/render_pack/mh_targets_pack.tar.xz -P
tar -xJf $R/render_pack/kr67_pack.tar.xz -P
cd $S/rb
if [ ! -x blender-4.2.23-linux-x64/blender ]; then
  curl -fsSL -o b.tar.xz https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz
  tar -xJf b.tar.xz && rm b.tar.xz
fi
python3 -c "import numpy, PIL" 2>/dev/null || pip install -q numpy pillow
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
grep -q "PIGWAR FINISH DONE" $S/kr/k6/work/q.out 2>/dev/null || (cd $S/kr/k6 && RESX=480 SAMPLES=4 NW=1 bash ../common/qk.sh $S/kr/k6 PIGWAR pig_war.mp4)
grep -q "NAPOLEON FINISH DONE" $S/kr/k7/work/q.out 2>/dev/null || (cd $S/kr/k7 && RESX=480 SAMPLES=4 NW=1 bash ../common/qk.sh $S/kr/k7 NAPOLEON napoleon_rabbits.mp4)
ls -la $S/kr/k6/pig_war.mp4 $S/kr/k7/napoleon_rabbits.mp4
