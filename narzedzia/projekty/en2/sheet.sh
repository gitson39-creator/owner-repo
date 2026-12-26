# bash sheet.sh <nazwa> <od> <do> <co ile s>  -> arkusze 4x5
O=/tmp/claude-0/s/020109963714/scratchpad/en2/$1; rm -rf $O; T=$(python3 -c "
a,b,s=map(float,('$2','$3','$4'))
while a<b: print(round(a,2),end=',');a+=s"); time node render.js $O $T 4; cd $O; ffmpeg -v error -y -pattern_type glob -i 'f*.jpg' -vf "scale=560:-1,tile=4x6" sh%d.jpg; ls sh*
