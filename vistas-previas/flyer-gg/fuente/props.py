import re
src=open('build.py').read(); ns={}; exec(src.split("html=f'''")[0],ns)
q,logo,rows,mapa,sv=ns['q'],ns['logo'],ns['rows'],ns['mapa'],ns['sv']
WA=f"<div class='qr'>{q('qr_wa.svg')}</div>"; IG=f"<div class='qr'>{q('qr_ig.svg')}</div>"
def at(x,y,w,h,s,c='',st=''): return f'<div class="a {c}" style="left:{x}mm;top:{y}mm;width:{w}mm;'+(f'height:{h}mm;' if h else '')+f'{st}">{s}</div>'
base=ns['css'].split('.f{')[0]+'''.a{position:absolute}.a>svg,.a>.qr,.a>img{display:block;width:100%;height:100%;position:static}.a>img{object-fit:cover}.qr{background:#fff}.qr svg{display:block;width:100%;height:100%}
.k{background:#0B0B0B;color:#F5F3EF}.w{background:#F5F3EF;color:#0B0B0B}.h{font-family:CZ;font-weight:700;line-height:1.06}.t{font-size:8.6pt;line-height:1.4}.t b{font-weight:700}
ul{list-style:none}li{display:flex;align-items:baseline;font-weight:500}li i{flex:1;border-bottom:.2mm dotted #8F877E;margin:0 1.2mm}li b{font-family:CZ;font-weight:700}.map{background:#EAE6E0}'''
img=lambda f:f'<img src="{f}">'
hor='Lunes a viernes, 9:00 a 19:00<br>Sábado, 9:00 a 17:00'
lt=re.sub(r'<svg [^>]*>','<svg viewBox="96 155 408 285">',open('kit/14.svg').read(),count=1)
mapa=mapa.replace('<text transform="translate(809 764) rotate(-76.5)">','<text transform="translate(809 764) rotate(-76.5)" font-size="33">')
mw=mapa.replace('viewBox="330 130 800 640"','viewBox="230 130 1000 614"').replace('translate(622 756)','translate(630 732)').replace('translate(809 764)','translate(815 738)').replace('translate(446 744)','translate(449 732)')
P={}
P['B']=(at(0,-19,114,146,img('letrero.jpg'))+at(0,0,114,146,'','','background:linear-gradient(180deg,rgba(11,11,11,0) 67%,rgba(11,11,11,.95) 75%,#0B0B0B 77%)')
 +at(10,113.5,94,0,'El arte de verte bien,<br>el lujo de sentirte único','h','font-size:17pt')+at(10,129.5,94,0,'Barbería en Anaxágoras 905, Narvarte Poniente','t','font-size:9.6pt;color:#E6E2DE'),
 at(10,10.5,94,0,'Servicios','h','font-size:19pt')+at(10,20.5,94,0,f'<ul class="big">{rows}</ul>')+at(0,65,114,81,'','w')
 +at(10,70.5,40,0,'Agenda tu cita','h','font-size:13pt;color:#0B0B0B')+at(10,77.5,38,38,WA)+at(10,118,42,0,'O escríbenos por WhatsApp<br><span class="h" style="font-size:14.5pt">55 4786 2032</span>','t','color:#0B0B0B')
 +at(56,70.5,48,34,mapa)+at(56,105.8,48,0,f'<span class="h" style="font-size:10.5pt">Anaxágoras 905</span><br>{hor}','t','color:#0B0B0B;font-size:8pt'),'k','k')
# Instagram de B va junto a su texto
P['B']=(P['B'][0],P['B'][1]+at(56,121.2,18,18,IG)+at(76,124,28,0,'Mira nuestros cortes<br><b>@ggbarbers.mx</b>','t','color:#0B0B0B;font-size:7.8pt'),'k','k')
P['C']=(at(0,0,114,88,img('corte7.jpg'))+at(10,94.5,58,0,'Corte $350','h','font-size:25pt')+at(10,105.5,58,0,'Barba desde $150','h','font-size:13.5pt;font-weight:600')
 +at(10,116.5,27,18.9,lt)+at(41,118.3,28,0,'Anaxágoras 905, a una cuadra del metro Eugenia','t','font-size:8pt')
 +at(72,94,32,32,WA)+at(72,127.3,32,0,'<b>Agenda aquí</b><br>por WhatsApp','t','font-size:9pt;text-align:center'),
 at(0,0,114,70,mw)+at(10,75,60,0,'Servicios','h','font-size:16pt')+at(10,83.5,94,0,f'<ul class="two">{rows}</ul>')
 +at(0,111.5,114,34.5,'','k')+at(10,115,21.5,21.5,IG)+at(34.5,115.4,24,0,'Mira nuestros cortes en Instagram<br><b>@ggbarbers.mx</b>','t','color:#F5F3EF;font-size:7.8pt')
 +at(61.5,115,43,0,f'<span class="h" style="font-size:13.5pt">55 4786 2032</span><br>Citas por WhatsApp<br>{hor}','t','color:#F5F3EF;font-size:8pt'),'w','w')
P['D']=(at(0,49,114,97,img('fachada.jpg'))+at(10,11,68,0,'Busca<br>este toldo','h','font-size:28pt')+at(10,36,94,0,'Corte y barba en Anaxágoras 905, <br>a una cuadra del metro Eugenia','t','font-size:9.6pt;color:#E6E2DE')+at(80,12,24,16.8,logo),
 at(0,0,50,146,'','k')+at(8,10.5,40,0,'Agenda<br>tu cita','h','font-size:16pt;color:#F5F3EF')+at(8,26,36,36,WA)+at(8,64.5,40,0,'Por WhatsApp al<br><span class="h" style="font-size:13pt">55 4786 2032</span>','t','color:#F5F3EF')
 +at(8,86,40,0,'Mira nuestros<br>cortes','h','font-size:12pt;color:#F5F3EF')+at(8,98.5,26,26,IG)+at(8,126.5,40,0,'<b>@ggbarbers.mx</b><br>en Instagram','t','color:#F5F3EF')
 +at(56,10.5,48,0,'Servicios','h','font-size:16pt')+at(56,20.5,48,0,f'<ul class="nar">{rows}</ul>')+at(56,72,48,38.4,mapa)
 +at(56,114,48,0,f'<span class="h" style="font-size:12pt">Anaxágoras 905</span><br>Narvarte Poniente<br>{hor}','t','font-size:8.4pt'),'k','w')
css=base+'''.big li{height:5.95mm;font-size:10pt}.big li b{font-size:12.5pt}.two{column-count:2;column-gap:6mm}.two li{height:6mm;font-size:7.5pt;break-inside:avoid}.two li b{font-size:9.5pt}.nar li{height:6.7mm;font-size:8pt}.nar li b{font-size:10.5pt}'''
for k,(f,b,cf,cb) in P.items():
    open(f'op{k}.html','w').write(f'<!doctype html><html lang="es"><meta charset="utf8"><title>Flyer {k}</title><style>{css}</style><body><section class="p {cf}">{f}</section><section class="p {cb}">{b}</section></body></html>')
