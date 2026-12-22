from pypdf import PdfWriter
from pypdf.generic import RectangleObject as R
import cv2,subprocess,shutil,os
os.makedirs('op',exist_ok=True); m=72/25.4; s=300/25.4; d=cv2.QRCodeDetector()
for k in 'ABCD':
    o=f'op/Flyer-GG-Opcion-{k}-Imprenta.pdf'
    if k=='A': shutil.copy('out/Flyer-GG-Imprenta.pdf',o)
    else:
        w=PdfWriter(clone_from=f'raw{k}.pdf'); assert len(w.pages)==2
        for p in w.pages:
            H=float(p.mediabox.height); p.trimbox=R([3*m,H-143*m,111*m,H-3*m]); p.bleedbox=R([0,H-146*m,114*m,H]); p.artbox=p.trimbox
        w.add_metadata({'/Title':f"Flyer G&G Barber's, opción {k}"}); w.write(o)
    subprocess.run(['pdftoppm','-r','300','-png',o,f'pg{k}'],check=True)
    for i in (1,2):
        t=cv2.imread(f'pg{k}-{i}.png')[round(3*s):round(143*s),round(3*s):round(111*s)]; cv2.imwrite(f'cut{k}{i}.png',t)
        print(k,i,d.detectAndDecodeMulti(t)[1])
