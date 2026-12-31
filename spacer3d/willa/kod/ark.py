# arkusz: ark.py wyjscie id id id
import cv2,numpy as np,sys
W='/tmp/claude-0/s/020109963714/scratchpad/willa/'
cv2.imwrite(W+sys.argv[1]+'.png',np.vstack([cv2.resize(cv2.imread(W+f'p/{n}_2.jpg'),(1700,850),interpolation=cv2.INTER_AREA)[90:650] for n in sys.argv[2:]]))
