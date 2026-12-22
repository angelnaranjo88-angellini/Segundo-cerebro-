from pypdf import PdfReader,PdfWriter
from pypdf.generic import RectangleObject as R
import cv2,subprocess
w=PdfWriter(clone_from='raw.pdf'); m=72/25.4; print(len(w.pages))
for p in w.pages:
    H=float(p.mediabox.height);W=float(p.mediabox.width);print(W/m,H/m)
    p.trimbox=R([3*m,H-143*m,111*m,H-3*m]);p.bleedbox=R([0,H-146*m,114*m,H]);p.artbox=p.trimbox
w.add_metadata({'/Title':"Flyer G&G Barber's"}); w.write('out/Flyer-GG-Imprenta.pdf')
subprocess.run('pdftoppm -r 300 -png out/Flyer-GG-Imprenta.pdf pg',shell=True,check=True)
s=300/25.4
for i,n in((1,'Frente'),(2,'Vuelta')):
    a=cv2.imread(f'pg-{i}.png'); t=a[round(3*s):round(143*s),round(3*s):round(111*s)]; cv2.imwrite(f'out/Flyer-GG-{n}.png',t)
b=cv2.imread('out/Flyer-GG-Vuelta.png'); d=cv2.QRCodeDetector()
for nm,(x,y,z) in {'wa':(7,61,32),'ig':(58.5,114.6,18.8)}.items():
    c=b[round(y*s):round((y+z)*s),round(x*s):round((x+z)*s)]
    print(nm,d.detectAndDecode(c)[0], '| 100dpi borroso:',d.detectAndDecode(cv2.GaussianBlur(cv2.resize(c,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA),(0,0),.8))[0])
print('vuelta completa',d.detectAndDecodeMulti(b)[1])
f=cv2.imread('out/Flyer-GG-Frente.png'); cv2.imwrite('both.png',cv2.hconcat([f,b]))
