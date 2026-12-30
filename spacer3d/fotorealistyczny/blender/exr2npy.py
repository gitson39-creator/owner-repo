import bpy,glob,sys,numpy as np
for f in sorted(glob.glob(sys.argv[-1])):
  im=bpy.data.images.load(f);im.alpha_mode='CHANNEL_PACKED';w,h=im.size;x=np.empty(w*h*4,np.float32);im.pixels.foreach_get(x);np.save(f[:-3]+'npy',x.reshape(h,w,4)[::-1].astype(np.float16));bpy.data.images.remove(im)
