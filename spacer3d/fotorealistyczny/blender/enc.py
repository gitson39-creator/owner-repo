import numpy as np,sys;from PIL import Image
M=2.0
for st in sys.argv[1:]:
  x=np.load(f'lm_{st}.npy').astype(np.float32);n=np.random.default_rng(1).random(x.shape,np.float32)-.5
  y=np.clip(np.sqrt(np.clip(x/M,0,1))*255+n+.5,0,255).astype(np.uint8);im=Image.fromarray(y);im.save(f'site/assets/bake/lm_{st}.webp',quality=93,method=4);im.resize((2048,2048),Image.BOX).save(f'site/assets/bake/lm_{st}_2k.webp',quality=92,method=4)
