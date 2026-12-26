# arkusze: bash shots.sh <katalog> <czasy,>  (3x3, kadry 853px)
O=/tmp/claude-0/s/020109963714/scratchpad/en1/$1; rm -rf $O; node render.js $O $2 4; cd $O; ffmpeg -v error -y -pattern_type glob -i 'f*.jpg' -vf "scale=800:-1,tile=3x4" sh%d.jpg; ls sh*
