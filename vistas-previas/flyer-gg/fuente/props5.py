src=open('props4.py').read().split("for k,v in P.items()")[0]; exec(src)
sv=[('Corte de cabello',350),('Tinte de cabello',300),('Barba express',150),('Barba tradicional',350),('Barba premium',500),('Tinte de barba',250),('Arreglo de ceja',100),('Depilación nariz y oídos',150),('Solo nariz o solo oídos',100)]
r9=''.join(f'<li><span>{a}</span><i></i><b>${b}</b></li>' for a,b in sv)
v=P['E'][1]; o=at(10,24.5,94,0,f'<ul class="big" style="--r:5.7mm">{rows}</ul>'); assert o in v
v=v.replace(o,at(10,23.3,94,0,f'<ul class="big nueve">{r9}</ul>'))
# mapa sin tapas negras: las calles se desvanecen con mascara para dejar ver el marmol
v,c=re.subn(r'<rect [^>]*fill="url\(#e[lrtb]\)"/>','',v); assert c==4,c
def gr(i,ax): return f'<linearGradient id="{i}" x1="0" y1="0" {ax}><stop offset="0" stop-color="#000"/><stop offset=".2" stop-color="#fff"/><stop offset=".8" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="m{i}" maskUnits="userSpaceOnUse" x="300" y="130" width="830" height="664"><rect x="300" y="130" width="830" height="664" fill="url(#{i})"/></mask>'
a='<g clip-path="url(#ec)">'; assert a in v
v=v.replace(a,'<defs>'+gr('mx','x2="1" y2="0"')+gr('my','x2="0" y2="1"')+'</defs><g mask="url(#mmx)"><g mask="url(#mmy)">',1)
i=v.index('mmy'); j=v.index('</g></g>',i)+8; v=v[:j]+'</g>'+v[j:]
v='<div class="a" style="left:0;top:0;width:114mm;height:146mm"><img src="marmol.jpg"></div>'+v
css+='.nueve li{height:4.85mm;font-size:9.6pt}.nueve li b{font-size:11.5pt}'
open('vE2.html','w').write(f'<!doctype html><html lang="es"><meta charset="utf8"><title>Vuelta E</title><style>{css}</style><body><section class="p">{v}</section></body></html>')
