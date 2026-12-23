---
titulo: G&G Barber’s — flyer publicitario
tipo: proyecto
estado: activo
clientes: [GG-Barbers]
tags: [marca, flyer, impresos, qr, whatsapp, instagram]
inicio: 2026-12-22
actualizado: 2026-12-23
---

# G&G Barber’s — flyer publicitario

> Flyer de dos caras para repartir en mano y a quien pasa frente a la barbería.

## Qué resuelve

Convierte a la gente de la zona en citas por WhatsApp. La cita es la acción principal;
Instagram y el mapa la apoyan.

## Estado actual

Cuatro propuestas listas para que el dueño elija (2026-12-22). **No imprimir** hasta cerrar los pendientes.

| Opción | Frente | Para qué sirve mejor |
|---|---|---|
| A. El corte | Foto del corte, "No es una barbería más" | Uso general; frase ya probada en anuncios |
| B. El letrero | Letrero iluminado, "El arte de verte bien, el lujo de sentirte único" | Imagen de marca; no depende de rostros |
| C. Precio y QR al frente | Foto del corte, "Corte $350", QR de citas en el frente | Reparto en mano, decisión rápida |
| D. La fachada | "Busca este toldo", foto de la entrada | Gente que pasa por la zona |

Segunda tanda, con logos del kit de marca como protagonistas (2026-12-23), en negro y con fotos
difuminadas; archivos en `vistas-previas/flyer-gg/logos/`:

| Opción | Logo del kit | Frente |
|---|---|---|
| E. El sello | P03 Sello de latón | Máquina en acción, "Corte y barba en la Narvarte" |
| F. El monograma | P02 Monograma doble | Barbero trabajando, "No es una barbería más" |
| G. El ticket de turno | P09 Ticket de turno | Corte terminado, "Aparta tu turno" |
| H. El poste en el & | P06 Ampersand de poste | Perfil del corte, "Tu corte, a una cuadra del metro" |

> [!warning] Logos en propuesta
> P02, P03, P06 y P09 son propuestas del kit, no el logo oficial. Si gana una, el dueño debe
> confirmar que acepta usar ese logo.

## Piezas

- Archivos en `vistas-previas/flyer-gg/`: `Propuesta-A` a `D` (JPG) y
  `Propuestas-Flyer-GG.pdf` para el dueño; `Flyer-GG-Opcion-X-Imprenta.pdf` para la imprenta.
- Fuente editable en `vistas-previas/flyer-gg/fuente/`. Desde esa carpeta:
  `python3 build.py && node pdf.js && python3 fin.py` hace la A; después
  `python3 props.py && node pdf2.js && python3 fin2.py && node sheets.js` hace B, C, D y las láminas (Playwright, pypdf, OpenCV y pdftoppm).
- Medida final 10.8 × 14 cm (un cuarto de carta), con 3 mm de rebase por lado. El PDF está en RGB.
- QR de citas: `wa.me/525547862032` con el mensaje "Hola, vi su flyer y quiero agendar", para
  distinguir los chats que trajo el flyer. QR de Instagram: `@ggbarbers.mx`.

## Decisiones tomadas

- **Vuelta elegida: la de la opción E** (2026-12-23). Al cliente le gustó solo el reverso; el frente sigue
  sin definir. Se agregaron tinte de cabello $300 y tinte de barba $250. Está en
  `vistas-previas/flyer-gg/elegida/`; se genera con `run5.sh`.
  Lleva fondo de mármol negro con vetas plateadas, como el del kit, generado a 300 ppp con `marmol.py`.
- **Versión vigente: negra** (2026-12-23), a pedido de Luis Angel: fondo negro por los dos lados y
  fotos y mapa difuminados, sin recuadros. Está en `vistas-previas/flyer-gg/negro/`; se genera con
  `props3.py`, `pdf3.js`, `fin3.py` y `sheets3.js`. Las de fondo claro quedan como referencia.
- Los QR conservan su cuadro blanco: invertidos, algunos celulares no los leen.
- Titular "No es una barbería más": 87 de las 114 conversaciones de noviembre, a $20.41 cada una
  (corte 2026-12-09, página de campañas de G&G en su rama).
- Una sola foto grande al frente; dos cortes chicos en la vuelta.
- Sin fecha ni "gran apertura", para que no caduque. Rojos navideños del fondo apagados.
- Logo vectorial (transparente) recuperado del artifact "Kit de marca G&G Barbers".
- Croquis propio trazado sobre la captura de Google Maps, no la captura.
- Permiso de las fotos: autorizado, según Luis Angel (2026-12-22).
- Precios confirmados como vigentes por Luis Angel (2026-12-22).

## Pendientes y riesgos

- Definir el frente que acompaña a la vuelta E.
- La F muestra a un barbero: confirmar que también dio permiso.
- Si gana la C: pedir la foto original; la recibida da unos 154 ppp a tamaño de impresión.
- Si gana la D: conviene repetir la foto sin adornos navideños (quedan luces y un arbolito).
- Probar los dos QR con un celular sobre una prueba impresa (por software sí se leen).
- Revisar los nombres "Eje 5 Eugenia" y "Av. Cuauhtémoc" del croquis: la captura no los muestra.
- Con tanto negro, pedir laminado mate y preguntar por el negro enriquecido, para evitar huellas y grises.
- Preguntar a la imprenta si necesita CMYK.
- Decidir si habrá beneficio para quien presente el flyer; esta versión no promete nada.

> [!warning] Páginas en otras ramas
> La ficha del cliente G&G y sus campañas viven en ramas sin unir (`claude/funny-wright-mn29sj`,
> `claude/facebook-campaigns-trilingue-1pbnnn`). Al unirlas, enlazar esta página con ellas.

## Correlaciones

- Mismo destino que un anuncio a WhatsApp: el chat lo atiende un
  [[Agente-Conversacional-de-WhatsApp]], como en [[CUT-Captacion-de-Prospectos]].
