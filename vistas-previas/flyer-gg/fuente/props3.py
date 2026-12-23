import re
ns={}; exec(open('build.py').read().split("html=f'''")[0],ns)
q,logo,rows=ns['q'],ns['logo'],ns['rows']
WA=f"<div class='qr'>{q('qr_wa.svg')}</div>"; IG=f"<div class='qr'>{q('qr_ig.svg')}</div>"
def at(x,y,w,h,s,c='',st=''): return f'<div class="a {c}" style="left:{x}mm;top:{y}mm;width:{w}mm;'+(f'height:{h}mm;' if h else '')+f'{st}">{s}</div>'
img=lambda f:f'<img src="{f}">'
def mapa(x,y,w,h,k,fs=37):
    e=[('l',f'x1="0" x2="1"',x,y,w*.2,h),('r','x1="1" x2="0"',x+w*.8,y,w*.2,h),('t','x1="0" x2="0" y1="0" y2="1"',x,y,w,h*.2),('b','x1="0" x2="0" y1="1" y2="0"',x,y+h*.76,w,h*.24)]
    dfs=''.join(f'<linearGradient id="{k}{n}" {g}><stop offset="0" stop-color="#0B0B0B"/><stop offset=".15" stop-color="#0B0B0B"/><stop offset="1" stop-color="#0B0B0B" stop-opacity="0"/></linearGradient>' for n,g,*_ in e)
    rc=''.join(f'<rect x="{a-2}" y="{b-2}" width="{c+4}" height="{d+4}" fill="url(#{k}{n})"/>' for n,_,a,b,c,d in e)
    return f'''<svg viewBox="{x} {y} {w} {h}"><defs>{dfs}<clipPath id="{k}c"><rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-12}"/></clipPath></defs><g clip-path="url(#{k}c)">
<g fill="none" stroke="#292623" stroke-width="22"><path d="M420 0L360 330L235 850"/><path d="M590 60L400 900"/><path d="M1150 30L1045 480L920 1040"/></g>
<g fill="none" stroke="#45413C" stroke-width="44"><path d="M770 0L690 395L560 945"/><path d="M0 250L370 330L700 400L870 460L1240 545"/><path d="M960 0L870 455L740 1000"/></g></g>{rc}
<path d="M906 262L870 452L700 400L667 474" fill="none" stroke="#F5F3EF" stroke-width="9" stroke-dasharray="1 19" stroke-linecap="round"/>
<g font-family="LF" font-weight="600" font-size="{fs}" fill="#F5F3EF">
<text transform="translate(375 348) rotate(12)">Eje 5 Eugenia</text><text transform="translate(630 732) rotate(-76.5)">Anaxágoras</text>
<text transform="translate(815 738) rotate(-76.5)" font-size="{fs*.89}">Av. Cuauhtémoc</text></g>
<g transform="translate(918 222)"><rect x="-34" y="-34" width="68" height="68" rx="12" fill="#F5F3EF"/><text y="17" text-anchor="middle" font-family="LF" font-weight="700" font-size="48" fill="#0B0B0B">M</text><g font-family="LF" font-weight="700" font-size="38" fill="#F5F3EF"><text x="48" y="-3">Metro</text><text x="48" y="36">Eugenia</text></g></g>
<path transform="translate(655 482)" d="M0 0C-14 -30 -46 -48 -46 -84A46 46 0 0 1 46 -84C46 -48 14 -30 0 0ZM16 -84A16 16 0 1 0 -16 -84A16 16 0 1 0 16 -84Z" fill="#F5F3EF" fill-rule="evenodd" stroke="#0B0B0B" stroke-width="5"/>
<text x="612" y="528" text-anchor="end" font-family="CZ" font-weight="700" font-size="{fs*1.08}" fill="#F5F3EF">G&amp;G Barber’s</text></svg>'''
M=lambda k:mapa(300,130,830,664,k)
hor='Lunes a viernes, 9:00 a 19:00<br>Sábado, 9:00 a 17:00'
H=lambda s,z:f'<span class="h" style="font-size:{z}pt">{s}</span>'
P={}
P['A']=(at(0,0,114,142.5,img('nA.jpg'))+at(10,101.5,94,0,'No es una barbería más','h','font-size:26.5pt')+at(10,124.5,68,0,'Corte, barba y ceja en Narvarte Poniente<br><span class="s">A una cuadra del metro Eugenia</span>','t','font-size:9.4pt')+at(80.5,120,23.5,16.4,logo),
 at(43,0,77,64.7,img('nA7.jpg'))+at(10,10.5,60,0,'Servicios','h','font-size:17pt')+at(10,20.5,56,0,f'<ul class="mid">{rows}</ul>')
 +at(10,66,33,33,WA)+at(48,67,56,0,'Agenda tu cita','h','font-size:17pt')+at(48,76.5,54,0,f'Escanea y aparta tu lugar por WhatsApp, o escríbenos al<br>{H("55 4786 2032",14)}','t','font-size:8.8pt')
 +at(6,101.5,52,41.6,M('a'))+at(61.5,104.5,43,0,f'{H("Anaxágoras 905",10.5)}<br>{hor}','t','font-size:8.2pt')+at(61.5,118.6,18.4,18.4,IG)+at(82.3,120.5,23,0,'Mira nuestros cortes en Instagram<br><b>@ggbarbers.mx</b>','t','font-size:7.8pt'))
P['B']=(at(0,-10,114,117.2,img('nB.jpg'))+at(10,110,94,0,'El arte de verte bien,<br>el lujo de sentirte único','h','font-size:17pt')+at(10,127,94,0,'Barbería en Anaxágoras 905, Narvarte Poniente','t s','font-size:9.6pt'),
 at(10,10.5,94,0,'Servicios','h','font-size:19pt')+at(10,20.5,94,0,f'<ul class="big">{rows}</ul>')
 +at(10,70.5,42,0,'Agenda tu cita','h','font-size:13pt')+at(10,77.5,38,38,WA)+at(10,118.5,43,0,f'O escríbenos por WhatsApp<br>{H("55 4786 2032",14.5)}','t')
 +at(54,66.5,49.5,39.6,M('b'))+at(56,107,48,0,f'{H("Anaxágoras 905",10.5)}<br>{hor}','t','font-size:8pt')+at(56,120,18,18,IG)+at(76.5,124,28,0,'Mira nuestros cortes<br><b>@ggbarbers.mx</b>','t','font-size:7.8pt'))
P['C']=(at(0,-6,114,125.6,img('nC.jpg'))+at(10,93,60,0,'Corte $350','h','font-size:25pt')+at(10,104,58,0,'Barba desde $150','h','font-size:13.5pt;font-weight:600')
 +at(10,117,26,18.2,logo)+at(40,118.3,28,0,'Anaxágoras 905, a una cuadra del metro Eugenia','t s','font-size:8pt')
 +at(72,94,32,32,WA)+at(72,127.3,32,0,'<b>Agenda aquí</b><br>por WhatsApp','t','font-size:9pt;text-align:center'),
 at(0,0,114,70,mapa(230,130,1000,614,'c'))+at(10,75,60,0,'Servicios','h','font-size:16pt')+at(10,83.5,94,0,f'<ul class="two">{rows}</ul>')
 +at(10,114.5,21.5,21.5,IG)+at(34.5,115.4,24,0,'Mira nuestros cortes en Instagram<br><b>@ggbarbers.mx</b>','t','font-size:7.8pt')+at(61.5,114.5,43,0,f'{H("55 4786 2032",13.5)}<br>Citas por WhatsApp<br>{hor}','t','font-size:8pt'))
P['D']=(at(0,44,114,98,img('nD.jpg'))+at(10,11,68,0,'Busca<br>este toldo','h','font-size:28pt')+at(10,36,94,0,'Corte y barba en Anaxágoras 905,<br>a una cuadra del metro Eugenia','t s','font-size:9.6pt')+at(80,12,24,16.8,logo),
 at(10,10.5,40,0,'Agenda<br>tu cita','h','font-size:16pt')+at(10,26,36,36,WA)+at(10,64.5,40,0,f'Por WhatsApp al<br>{H("55 4786 2032",13)}','t')
 +at(10,86,42,0,'Mira nuestros<br>cortes','h','font-size:12pt')+at(10,98.5,26,26,IG)+at(10,126.5,40,0,'<b>@ggbarbers.mx</b><br>en Instagram','t')
 +at(56,10.5,48,0,'Servicios','h','font-size:16pt')+at(56,20.5,48,0,f'<ul class="nar">{rows}</ul>')+at(52,68.5,56,44.8,M('d'))
 +at(56,115,48,0,f'{H("Anaxágoras 905",12)}<br>Narvarte Poniente<br>{hor}','t','font-size:8.4pt'))
css=ns['css'].split('.f{')[0]+'''.p{background:#0B0B0B;color:#F5F3EF}.a>svg,.a>.qr,.a>img{display:block;width:100%;height:100%}.qr{background:#fff}.qr svg{display:block;width:100%;height:100%}
.h{font-family:CZ;font-weight:700;line-height:1.06}.t{font-size:8.6pt;line-height:1.4;color:#E6E2DE}.t b{font-weight:700;color:#F5F3EF}.t .h{color:#F5F3EF}.s{color:#D5CFC8}
ul{list-style:none}li{display:flex;align-items:baseline;font-weight:500}li i{flex:1;border-bottom:.2mm dotted #5C554F;margin:0 1.2mm}li b{font-family:CZ;font-weight:700}
.mid li{height:5.6mm;font-size:8.6pt}.mid li b{font-size:10.5pt}.big li{height:6.1mm;font-size:10pt}.big li b{font-size:12.5pt}.two{column-count:2;column-gap:6mm}.two li{height:6mm;font-size:7.5pt;break-inside:avoid}.two li b{font-size:9.5pt}.nar li{height:6.6mm;font-size:8pt}.nar li b{font-size:10.5pt}'''
for k,v in P.items():
    open(f'op{k}.html','w').write(f'<!doctype html><html lang="es"><meta charset="utf8"><title>Flyer {k}</title><style>{css}</style><body>'+''.join(f'<section class="p">{x}</section>' for x in v)+'</body></html>')
