---
titulo: Pipeline de contenido social
tipo: concepto
estado: activo
tags: [patron, contenido, vision, facebook, instagram]
actualizado: 2026-12-18
---

# Pipeline de contenido social

> Seis escenarios en diez meses persiguiendo la misma idea: que una imagen se convierta sola
> en una publicación. Cinco murieron; el sexto corre todos los días. En diciembre de 2026 el
> patrón se repitió para [[GG-Barbers]] y volvió el disparador por WhatsApp (generación 5).

## El patrón

```
[origen de la imagen]
   → analyzeImages (visión IA: describe y redacta el copy)
   → BasicRouter
   → CreatePostWithPhotos (Facebook)  +  CreatePostPhoto (Instagram)
   → registrar el id del post
```

## Genealogía

| Gen. | Escenario | Fecha | Origen de la imagen | Destino | Vivió |
|---|---|---|---|---|---|
| 1 | Automatización de redes sociales (instagram) | 2026-01 | Generada por IA (`GenerateImage`) | Instagram | No |
| 2 | Creacion de contenido automatica | 2026-02 | Foto por WhatsApp | Facebook | No |
| 2b | Creacion de contenido automatica Calpitas | 2026-05 | Foto por WhatsApp | Facebook | No, inválido |
| 3 | Publicacion multi-canal / Reutilizacion | 2026-05 | Foto por WhatsApp | FB + IG | No |
| 3b | CREACION DE CONTENIDO POR FOTO / POR MENSAJE | 2026-05→08 | WhatsApp + `editImage` | Facebook | 2 ejecuciones |
| **4** | **[[Make-CUT-Creacion-de-Contenido-Sheets]]** | **2026-08** | **Hoja de Google, programado** | **FB + IG** | **Sí** |
| 4b | G&G Barbers · Publicación automática FB + IG (6885366) | 2026-11 | Hoja de Google con URLs `lh3`, cada 15 min | FB + IG | Sí: 2 699 ejec., 1 error (corte 2026-12-12) |
| 5 | [[Make-GG-Foto-WhatsApp-FB-IG]] (7504994) | 2026-12 | Foto por WhatsApp de un barbero autorizado | FB + IG | Recién creado, inactivo |

## El salto que lo hizo funcionar

Las generaciones 1 a 3 se disparaban **por mensaje de WhatsApp**: dependían de que un humano
mandara la foto en el momento oportuno. Ninguna acumuló ejecuciones.

La generación 4 invierte el control: **el contenido se planea antes en una hoja y el escenario
lo publica solo a las 06:00**. El humano dejó de ser el disparador y pasó a ser el editor de
la cola. Eso es lo que la mantuvo viva.

Es el mismo principio que hace que [[Seguimiento-por-Sondeo]] sea el patrón más confiable del
portafolio: **quitar al humano del camino crítico y poner una cola en su lugar.**

## Generación 5: WhatsApp otra vez, con lo aprendido

La generación 3 (5037110, *Publicacion multi-canal*) ya integraba Facebook e Instagram en un
solo escenario, pero nunca corrió y **no habría publicado en Instagram**: le pasaba a
`CreatePostPhoto` la URL de la foto de WhatsApp, que exige token y que Instagram no puede
descargar. [[Make-GG-Foto-WhatsApp-FB-IG]] retoma esa idea y cambia cinco cosas:

1. **Lista blanca de remitentes.** En un número compartido con clientes y con un agente, sin
   filtro se publicaría la foto que un cliente manda como referencia.
2. **La IA devuelve JSON con esquema estricto** y un campo `apta_para_publicar`: puede
   negarse a publicar y explicar por qué.
3. **El cierre del ciclo con el humano**: el barbero recibe por WhatsApp la liga del post y
   la descripción técnica que entendió la IA. Es lo que faltaba en las generaciones 2–3.
4. **Instagram usa la URL pública que genera Facebook**, normalizada con wsrv.nl a JPEG de
   1080 px y proporción válida.
5. **Pie de foto determinístico** (dirección, horario, liga de citas, hashtags fijos) escrito
   por Make, no por la IA.

> [!warning] Inferencia sin verificar
> La tesis de este wiki es que las generaciones 1–3 murieron por depender de que un humano
> mandara la foto. La generación 5 vuelve a depender de eso. La apuesta es que en una
> barbería la foto del corte terminado es un gesto natural del barbero, no una tarea extra.
> Se sabrá con las ejecuciones de enero de 2027; si no llegan fotos, la vía que se sostiene es
> la hoja (4b).

## Fallos típicos

La generación 4 falla el 46% de las veces. Ver [[Make-CUT-Creacion-de-Contenido-Sheets]] para
las hipótesis. El patrón funciona; la implementación aún no está estable.

La 4b de G&G usa el mismo patrón con URLs `lh3.googleusercontent.com/d/<ID>` en la hoja y
falla 1 vez en 2 699 ejecuciones (corte 2026-12-12). Es la mejor evidencia hasta ahora de que
el problema del colegio está en el formato de URL de Drive, no en el patrón.

## Correlaciones

[[CUT-Contenido-Social]], [[Escenarios-Inactivos]], [[Patrones-Reutilizables]],
[[GG-Barbers]], [[Make-GG-Foto-WhatsApp-FB-IG]].
