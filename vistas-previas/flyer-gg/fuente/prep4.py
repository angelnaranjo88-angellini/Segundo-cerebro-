import sys; src=open('prep3.py').read().split("fade('nA.jpg'")[0]; exec(src)
a=rd('src/8.webp')[540:1080]; fade('nE.jpg',a,(0,.24),(.03,.34),(0,.14),(.12,.36))
a=rd('src/5.webp')[470:1010,150:900]; r=(a[...,2]-a[...,1])>30; r[:,300:640]=False
a=mute(a,r,.3)
gx=np.ones(a.shape[:2],np.float32); gx[0:330,0:235]=.12; gx[:,655:]=.1; a=a*cv2.GaussianBlur(gx,(0,0),28)[...,None]
fade('nF.jpg',a,(0,.22),(0,.2),(0,.24),(.02,.3))
a=rd('src/7.webp')[610:1110,0:690]; r=(a[...,2]-a[...,0])>40; r[:,345:]=False; r[135:]=False
fade('nG.jpg',mute(a,r,.35),(0,.3),(0,.1),(0,.2),(.1,.38))
a=rd('hero.jpg')[540:1350,380:1080]; h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w]; k=np.clip((xx/w-.12-(yy/h-.5)*1.0)/.28,0,1); k=np.where(yy/h>.4,k,1); k=cv2.GaussianBlur(k.astype(np.float32),(0,0),22)[...,None]; a=a*(.12+.88*k)
fade('nH.jpg',a,(.02,.17),(.0,.13),(.06,.24),(.1,.5))
