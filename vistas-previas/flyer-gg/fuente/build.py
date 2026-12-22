import re
q=lambda f:re.sub(r'<svg ','<svg preserveAspectRatio="xMidYMid meet" ',re.sub(r'width="(\d+)" height="(\d+)"',r'viewBox="0 0 \1 \2"',open(f).read()))
logo=open('kit/37.svg').read()
logo=re.sub(r'viewBox="[^"]*" width="600" height="600"','viewBox="96 155 408 285" class="logo"',logo,count=1)
sv=[('Corte de cabello',350),('Barba express',150),('Barba tradicional',350),('Barba premium',500),('Arreglo de ceja',100),('Depilación nariz y oídos',150),('Solo nariz o solo oídos',100)]
rows=''.join(f'<li><span>{a}</span><i></i><b>${b}</b></li>' for a,b in sv)
mapa='''<svg class="map" viewBox="330 130 800 640">
<g fill="none" stroke="#D3CDC5" stroke-width="22"><path d="M420 0L360 330L235 850"/><path d="M590 60L400 900"/><path d="M1150 30L1045 480L920 1040"/></g>
<path d="M770 0L690 395L560 945" fill="none" stroke="#B9B1A8" stroke-width="42"/>
<g fill="none" stroke="#B9B1A8" stroke-width="42"><path d="M0 250L370 330L700 400L870 460L1240 545"/><path d="M960 0L870 455L740 1000"/></g>
<path d="M906 262L870 452L700 400L667 474" fill="none" stroke="#0B0B0B" stroke-width="8" stroke-dasharray="3 17" stroke-linecap="round"/>
<g font-family="LF" font-weight="600" font-size="37" fill="#0B0B0B">
<text transform="translate(338 340) rotate(12)">Eje 5 Eugenia</text>
<text transform="translate(622 756) rotate(-76.5)">Anaxágoras</text>
<text transform="translate(809 764) rotate(-76.5)">Av. Cuauhtémoc</text>
<text transform="translate(446 744) rotate(-77)" font-weight="500" font-size="33" fill="#5C554F">Pitágoras</text></g>
<g transform="translate(918 222)"><rect x="-34" y="-34" width="68" height="68" rx="12" fill="#0B0B0B"/><text y="17" text-anchor="middle" font-family="LF" font-weight="700" font-size="48" fill="#F5F3EF">M</text><text x="48" y="-3" font-family="LF" font-weight="700" font-size="38">Metro</text><text x="48" y="36" font-family="LF" font-weight="700" font-size="38">Eugenia</text></g>
<g transform="translate(655 482)"><path d="M0 0C-14 -30 -46 -48 -46 -84A46 46 0 0 1 46 -84C46 -48 14 -30 0 0Z" fill="#0B0B0B" stroke="#F5F3EF" stroke-width="5"/><circle cy="-84" r="16" fill="#F5F3EF"/></g>
<g transform="translate(470 520)"><rect x="-128" y="-38" width="290" height="74" fill="#0B0B0B"/><text x="17" y="12" text-anchor="middle" font-family="CZ" font-weight="700" font-size="37" fill="#F5F3EF">G&amp;G Barber’s</text></g>
</svg>'''
css='''@font-face{font-family:CZ;src:url(fonts/1.woff2);font-weight:400 900}@font-face{font-family:LF;src:url(fonts/2.woff2);font-weight:400 700}
@page{size:114mm 146mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}html{-webkit-print-color-adjust:exact}body{width:114mm;font-family:LF;color:#0B0B0B}
.p{width:114mm;height:146mm;position:relative;overflow:hidden;break-after:page}.p:last-child{break-after:auto}.p>*{position:absolute}
.f{background:#0B0B0B;color:#F5F3EF}.f .hero{left:0;top:0;width:114mm;height:146mm;object-fit:cover;object-position:50% 40%}
.f .sh{inset:0;background:linear-gradient(180deg,rgba(11,11,11,0) 52%,rgba(11,11,11,.86) 70%,#0B0B0B 80%)}
.f .sh2{inset:0;background:linear-gradient(90deg,rgba(11,11,11,0) 84%,rgba(11,11,11,.9) 100%)}.f .logo{left:80.5mm;top:120mm;width:23.5mm;height:16.4mm}
.f h1{left:10mm;top:101.5mm;width:94mm;font:700 26.5pt/1.04 CZ;letter-spacing:.01em}
.f p{left:10mm;top:124.5mm;width:94mm;font-size:10pt;line-height:1.4;font-weight:500}.f p b{display:block;font-weight:400;color:#D5CFC8}
.b{background:#F5F3EF}
.b h2{left:10mm;top:10.5mm;font:700 17pt/1 CZ}
.b ul{left:10mm;top:20.5mm;width:55mm;list-style:none}.b li{display:flex;align-items:baseline;height:5.45mm;font-size:8.6pt;font-weight:500}.b li i{flex:1;border-bottom:.2mm dotted #8F877E;margin:0 1.2mm}.b li b{font:700 10.5pt CZ}
.b .c1,.b .c2{left:70.5mm;width:43.5mm;height:30mm;object-fit:cover}.b .c1{top:0}.b .c2{top:30.8mm;height:29.7mm}
.band{left:0;top:60.5mm;width:114mm;height:39mm;background:#0B0B0B;color:#F5F3EF}
.qr{background:#fff}.qr svg{display:block;width:100%;height:100%}
.q1{left:10mm;top:64mm;width:32mm;height:32mm}
.cta{left:47mm;top:65mm;width:58mm;color:#F5F3EF}.cta h2{position:static;font:700 18pt/1.08 CZ}.cta p{font-size:8.8pt;line-height:1.38;margin-top:1.8mm;color:#E6E2DE}.cta b{display:block;font:700 14pt/1 CZ;margin-top:2.6mm;color:#F5F3EF}
.map{left:10mm;top:103.5mm;width:47.5mm;height:32.5mm;background:#EAE6E0}
.ad{left:61.5mm;top:103.3mm;width:43mm;font-size:8.2pt;line-height:1.36}.ad b{display:block;font:700 10.5pt/1.2 CZ}
.q2{left:61.5mm;top:117.6mm;width:18.8mm;height:18.8mm}
.ig{left:82.3mm;top:120mm;width:23mm;font-size:8pt;line-height:1.35}.ig b{display:block;font-weight:700;font-size:7.8pt}'''
html=f'''<!doctype html><html lang="es"><meta charset="utf8"><title>Flyer G&G Barber's</title><style>{css}</style><body>
<section class="p f"><img class="hero" src="hero.jpg"><div class="sh"></div><div class="sh2"></div>{logo}<h1>No es una barbería más</h1><p>Corte, barba y ceja en Narvarte Poniente<b>A una cuadra del metro Eugenia</b></p></section>
<section class="p b"><h2>Servicios</h2><ul>{rows}</ul><img class="c1" src="c7.jpg"><img class="c2" src="c8.jpg">
<div class="band"></div><div class="qr q1">{q('qr_wa.svg')}</div><div class="cta"><h2>Agenda tu cita</h2><p>Escanea y aparta tu lugar por WhatsApp, o escríbenos al</p><b>55 4786 2032</b></div>
{mapa}<div class="ad"><b>Anaxágoras 905</b>Lunes a viernes, 9:00 a 19:00<br>Sábado, 9:00 a 17:00</div>
<div class="qr q2">{q('qr_ig.svg')}</div><div class="ig">Mira nuestros cortes en Instagram<b>@ggbarbers.mx</b></div></section></body></html>'''
open('flyer.html','w').write(html)
