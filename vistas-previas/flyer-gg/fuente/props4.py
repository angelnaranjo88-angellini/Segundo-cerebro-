import re
src=open('props3.py').read(); g={}; exec(src.split("P={}")[0],g); css=re.search(r"css=ns\['css'\].*?'''.*?'''",src,re.S)[0]; exec(css,g)
at,img,M,H,hor,WA,IG,rows,css=(g[k] for k in ('at','img','M','H','hor','WA','IG','rows','css'))
def L(n,vb,drop=()):
    s=open(f'kit/{n}.svg').read(); s=re.sub(r'<rect width="(600|900)" height="(600|300)" fill="#0B0B0B"/>','',s)
    for d in drop: s,c=re.subn(d,'',s); assert c,d
    return re.sub(r'viewBox="[^"]*" width="\d+" height="\d+"',f'viewBox="{vb}"',s,count=1)
sello=L(24,'30 30 540 540'); mono=L(23,'100 175 400 310',[r'<circle [^>]*/>']); ticket=L(30,'64 160 472 278'); poste=L(27,'90 165 425 265'); horiz=L(13,'40 88 710 130'); base=L(37,'96 155 408 285')
agA=lambda y:(at(10,y,33,33,WA)+at(48,y+1,56,0,'Agenda tu cita','h','font-size:17pt')+at(48,y+10.5,54,0,f'Escanea y aparta tu lugar por WhatsApp, o escríbenos al<br>{H("55 4786 2032",14)}','t','font-size:8.8pt'))
pieA=lambda k:(at(6,101.5,52,41.6,M(k))+at(61.5,104.5,43,0,f'{H("Anaxágoras 905",10.5)}<br>{hor}','t','font-size:8.2pt')+at(61.5,118.6,18.4,18.4,IG)+at(82.3,120.5,23,0,'Mira nuestros cortes en Instagram<br><b>@ggbarbers.mx</b>','t','font-size:7.8pt'))
P={}
P['E']=(at(0,53,114,83.4,img('nE.jpg'))+at(28.5,8.5,57,57,sello)+at(10,115,94,0,'Corte y barba<br>en la Narvarte','h','font-size:21pt')+at(10,132,94,0,'Anaxágoras 905, a una cuadra del metro Eugenia','t s','font-size:9pt'),
 at(10,9.5,60,11,horiz)+at(10,24.5,94,0,f'<ul class="big" style="--r:5.7mm">{rows}</ul>')
 +at(10,70.5,42,0,'Agenda tu cita','h','font-size:13pt')+at(10,77.5,38,38,WA)+at(10,118.5,43,0,f'O escríbenos por WhatsApp<br>{H("55 4786 2032",14.5)}','t')
 +at(54,66.5,49.5,39.6,M('e'))+at(56,107,48,0,f'{H("Anaxágoras 905",10.5)}<br>{hor}','t','font-size:8pt')+at(56,120,18,18,IG)+at(76.5,124,28,0,'Mira nuestros cortes<br><b>@ggbarbers.mx</b>','t','font-size:7.8pt'))
P['F']=(at(0,0,114,82,img('nF.jpg'))+at(10,68,62,48,mono)+at(10,120,94,0,'No es una barbería más','h','font-size:18.5pt;white-space:nowrap')+at(10,130.5,94,0,'Anaxágoras 905, a una cuadra del metro Eugenia','t s','font-size:9pt'),
 at(10,10.5,60,0,'Servicios','h','font-size:17pt')+at(10,20.5,56,0,f'<ul class="mid">{rows}</ul>')+at(71.5,22,34,26.4,mono)+agA(66)+pieA('f'))
tk='<svg viewBox="0 0 94 54"><path d="M.3 .3H93.7V23A4 4 0 0 0 93.7 31V53.7H.3V31A4 4 0 0 0 .3 23Z" fill="none" stroke="#A9A199" stroke-width=".35"/><path d="M22 3V51" stroke="#8F877E" stroke-width=".3" stroke-dasharray="1 1"/></svg>'
P['G']=(at(0,0,114,82.6,img('nG.jpg'))+at(12,59.5,90,53,ticket,'','transform:rotate(-4deg)')+at(10,116,94,0,'Aparta tu turno','h','font-size:25pt')+at(10,128.5,94,0,'Por WhatsApp al <b>55 4786 2032</b>','t','font-size:10pt'),
 at(10,8.5,94,54,tk)+at(12.3,28,21.4,15,base,'','transform:rotate(-90deg)')+at(37,12.5,58,0,'Servicios','h','font-size:14pt')+at(37,20.5,58,0,f'<ul class="mid">{rows}</ul>')+agA(66.5)+pieA('g'))
P['H']=(at(29,49.4,89,103,img('nH.jpg'))+at(10,9.5,72,44.9,poste)+at(10,101,62,0,'Tu corte,<br>a una cuadra<br>del metro','h','font-size:20pt')+at(10,126.5,60,0,'Anaxágoras 905, Narvarte Poniente<br><span class="s">Metro Eugenia</span>','t','font-size:9.4pt'),
 at(10,9.5,36,22.4,poste)+at(10,39,42,0,'Agenda tu cita','h','font-size:13pt')+at(10,46,38,38,WA)+at(10,86.5,43,0,f'O escríbenos por WhatsApp<br>{H("55 4786 2032",14.5)}','t')
 +at(10,106,42,0,'Mira nuestros cortes','t')+at(10,111.5,20,20,IG)+at(32.5,118.5,24,0,'<b>@ggbarbers.mx</b><br>en Instagram','t','font-size:7.6pt')
 +at(56,10.5,48,0,'Servicios','h','font-size:16pt')+at(56,20.5,48,0,f'<ul class="nar">{rows}</ul>')+at(52,68.5,56,44.8,M('h'))+at(60,115,44,0,f'{H("Anaxágoras 905",12)}<br>Narvarte Poniente<br>{hor}','t','font-size:8.4pt'))
css+='.big[style] li{height:var(--r)}'
for k,v in P.items(): open(f'op{k}.html','w').write(f'<!doctype html><html lang="es"><meta charset="utf8"><title>Flyer {k}</title><style>{css}</style><body>'+''.join(f'<section class="p">{x}</section>' for x in v)+'</body></html>')
