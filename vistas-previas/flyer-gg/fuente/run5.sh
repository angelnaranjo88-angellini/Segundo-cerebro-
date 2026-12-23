set -e
python3 props5.py
node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.cwd()+'/vE2.html');await p.evaluate(()=>document.fonts.ready);await p.pdf({path:'rawE2.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})()"
mkdir -p elegida
python3 - <<'P'
from pypdf import PdfWriter
from pypdf.generic import RectangleObject as R
import cv2,subprocess
m=72/25.4;s=300/25.4;w=PdfWriter(clone_from='rawE2.pdf');assert len(w.pages)==1
p=w.pages[0];H=float(p.mediabox.height);p.trimbox=R([3*m,H-143*m,111*m,H-3*m]);p.bleedbox=R([0,H-146*m,114*m,H]);p.artbox=p.trimbox
w.write('elegida/Flyer-GG-Vuelta-E-Imprenta.pdf')
subprocess.run('pdftoppm -r 300 -png -singlefile elegida/Flyer-GG-Vuelta-E-Imprenta.pdf pgE2',shell=True,check=True)
t=cv2.imread('pgE2.png')[round(3*s):round(143*s),round(3*s):round(111*s)];cv2.imwrite('elegida/Flyer-GG-Vuelta-E.png',t);print(cv2.QRCodeDetector().detectAndDecodeMulti(t)[1])
P
