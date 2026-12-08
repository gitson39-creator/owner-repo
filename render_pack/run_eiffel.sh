#!/bin/bash
# Render EIFFEL SALE w osobnym kontenerze. Uruchom: bash render_pack/run_eiffel.sh  (z katalogu repo)
set -e
S=/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad
R=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p $S/rb /root/.fonts
tar -xJf $R/render_pack/eiffel_pack.tar.xz -P
cd $S/rb
if [ ! -x blender-4.2.23-linux-x64/blender ]; then
  curl -fsSL -o b.tar.xz https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz
  tar -xJf b.tar.xz && rm b.tar.xz
fi
python3 -c "import numpy, PIL" 2>/dev/null || pip install -q numpy pillow
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
cd $S/kr/k5 && RESX=480 SAMPLES=4 NW=1 bash ../common/qk.sh $S/kr/k5 EIFFEL eiffel_sale.mp4
ls -la $S/kr/k5/eiffel_sale.mp4
