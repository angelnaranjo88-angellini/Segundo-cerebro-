import cv2,numpy as np
BG=11.
def ss(n,a,b):
    t=np.clip((np.arange(n)/n-a)/(b-a),0,1); return t*t*(3-2*t)
def fade(o,a,l,t,r,b):
    # cada lado: (donde sigue negro, donde ya es foto) como fraccion
    h,w=a.shape[:2]
    m=(ss(w,*l)*ss(w,*r)[::-1])[None,:]*(ss(h,*t)*ss(h,*b)[::-1])[:,None]
    cv2.imwrite(o,np.clip(a*m[...,None]+BG*(1-m[...,None]),0,255).astype(np.uint8),[1,95])
def mute(a,mask,k):
    m=cv2.GaussianBlur(cv2.dilate(mask.astype(np.float32),np.ones((5,5))),(0,0),2)[...,None]
    return a*(1-m)+a.mean(2,keepdims=True)*k*m
rd=lambda f:cv2.imread(f).astype(np.float32)
fade('nA.jpg',rd('hero.jpg'),(0,.13),(0,.2),(.01,.2),(.13,.42))
a=rd('src/2.webp')[20:1500]; a=cv2.copyMakeBorder(a,0,0,120,120,cv2.BORDER_REPLICATE)
b=cv2.GaussianBlur(a,(0,0),45); w=a.shape[1]; k=np.clip((np.minimum(np.arange(w),w-1-np.arange(w))-112)/22,0,1)[None,:,None]; a=a*k+b*(1-k)
fade('nB.jpg',a,(.0,.13),(.09,.235),(.0,.13),(.045,.16))
s=rd('src/7.webp')
a=s[450:1210,0:690]; r=(a[...,2]-a[...,0])>40; r[:,354:]=False; r[300:]=False; a=mute(a,r,.35)
fade('nC.jpg',a,(0,.3),(0,.2),(0,.2),(.2,.45))
fade('nA7.jpg',a[60:640],(.27,.5),(0,.22),(.08,.26),(.06,.42))
fade('nD.jpg',rd('fachada.jpg'),(0,.1),(0,.16),(0,.075),(.0,.2))
