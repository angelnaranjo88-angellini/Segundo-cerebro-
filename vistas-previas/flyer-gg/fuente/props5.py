src=open('props4.py').read().split("for k,v in P.items()")[0]; exec(src)
sv=[('Corte de cabello',350),('Tinte de cabello',300),('Barba express',150),('Barba tradicional',350),('Barba premium',500),('Tinte de barba',250),('Arreglo de ceja',100),('Depilación nariz y oídos',150),('Solo nariz o solo oídos',100)]
r9=''.join(f'<li><span>{a}</span><i></i><b>${b}</b></li>' for a,b in sv)
v=P['E'][1]; o=at(10,24.5,94,0,f'<ul class="big" style="--r:5.7mm">{rows}</ul>'); assert o in v
v=v.replace(o,at(10,23.3,94,0,f'<ul class="big nueve">{r9}</ul>'))
css+='.nueve li{height:4.85mm;font-size:9.6pt}.nueve li b{font-size:11.5pt}'
open('vE2.html','w').write(f'<!doctype html><html lang="es"><meta charset="utf8"><title>Vuelta E</title><style>{css}</style><body><section class="p">{v}</section></body></html>')
