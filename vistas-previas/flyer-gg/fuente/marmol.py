import cv2,numpy as np
H,W=1724,1346; rng=np.random.default_rng(12)
def fbm(base,oct=6,g=.5):
    o=np.zeros((H,W),np.float32);a=1.
    for i in range(oct):
        n=base*2**i; o+=a*cv2.resize(rng.standard_normal((int(n*H/W)+3,n+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); a*=g
    return o/o.std()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def warp(f,k): return cv2.remap(f,xx+k*fbm(3,7,.55),yy+k*fbm(3,7,.55),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def vena(base,ancho,k,umbral):
    f=warp(fbm(base,2,.35),k); gx=cv2.Sobel(f,5,1,0)/8;gy=cv2.Sobel(f,5,0,1)/8
    d=np.abs(f)/np.sqrt(gx**2+gy**2+1e-6)      # distancia en pixeles a la vena
    m=np.clip((fbm(4,4)-umbral)*.8,0,1)          # la vena aparece y se pierde
    return (np.exp(-(d/ancho)**1.3)+.05*np.exp(-d/(ancho*7)))*m
v=.72*vena(2,1.7,38,-.45)+.42*vena(4,1.1,30,-.1)+.22*vena(7,.9,22,0)
k=np.ones((H,W),np.float32); s=300/25.4
for x,y,w,h,f in [(9,22,47,46,.4),(92,22,14,46,.4),(9,69,40,8,.4),(51,66,56,40,.22),(54,106,42,14,.35),(9,117,44,14,.35),(75,123,30,9,.35),(9,9,62,12,.4)]:
    a=k[round(y*s):round((y+h)*s),round(x*s):round((x+w)*s)]; a[:]=np.minimum(a,f)
v*=cv2.GaussianBlur(k,(0,0),26)
nube=np.clip(fbm(2,6,.55)*.5+.5,0,1)
im=np.full((H,W),11,np.float32)+nube*9+fbm(200,2)*1.1+v*150
im=np.stack([im*.955,im*.975,im],2)  # plata calida de la marca (BGR)
cv2.imwrite('marmol.jpg',np.clip(im,0,255).astype(np.uint8),[1,94])
