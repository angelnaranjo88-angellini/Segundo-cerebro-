---
titulo: G&G Barber’s — flyer publicitario
tipo: proyecto
estado: activo
clientes: [GG-Barbers]
tags: [marca, flyer, impresos, qr, whatsapp, instagram]
inicio: 2026-12-22
actualizado: 2026-12-22
---

# G&G Barber’s — flyer publicitario

> Flyer de dos caras para repartir en mano y a quien pasa frente a la barbería.

## Qué resuelve

Convierte a la gente de la zona en citas por WhatsApp. La cita es la acción principal;
Instagram y el mapa la apoyan.

## Estado actual

Versión 1 lista para revisión del cliente (2026-12-22). **No imprimir** hasta cerrar los pendientes.

## Piezas

- Archivos en `vistas-previas/flyer-gg/`: PDF para imprenta y PNG de frente y vuelta.
- Fuente editable en `vistas-previas/flyer-gg/fuente/`. Desde esa carpeta:
  `python3 build.py && node pdf.js && python3 fin.py` (Playwright, pypdf, OpenCV y pdftoppm).
- Medida final 10.8 × 14 cm (un cuarto de carta), con 3 mm de rebase por lado. El PDF está en RGB.
- QR de citas: `wa.me/525547862032` con el mensaje "Hola, vi su flyer y quiero agendar", para
  distinguir los chats que trajo el flyer. QR de Instagram: `@ggbarbers.mx`.

## Decisiones tomadas

- Titular "No es una barbería más": 87 de las 114 conversaciones de noviembre, a $20.41 cada una
  (corte 2026-12-09, página de campañas de G&G en su rama).
- Una sola foto grande al frente; dos cortes chicos en la vuelta.
- Sin fecha ni "gran apertura", para que no caduque. Rojos navideños del fondo apagados.
- Logo vectorial (transparente) recuperado del artifact "Kit de marca G&G Barbers".
- Croquis propio trazado sobre la captura de Google Maps, no la captura.
- Precios confirmados como vigentes por Luis Angel (2026-12-22).

## Pendientes y riesgos

- Permiso de los dos clientes cuyo rostro aparece.
- Probar los dos QR con un celular sobre una prueba impresa (por software sí se leen).
- Revisar los nombres "Eje 5 Eugenia" y "Av. Cuauhtémoc" del croquis: la captura no los muestra.
- Preguntar a la imprenta si necesita CMYK.
- Decidir si habrá beneficio para quien presente el flyer; esta versión no promete nada.

> [!warning] Páginas en otras ramas
> La ficha del cliente G&G y sus campañas viven en ramas sin unir (`claude/funny-wright-mn29sj`,
> `claude/facebook-campaigns-trilingue-1pbnnn`). Al unirlas, enlazar esta página con ellas.

## Correlaciones

- Mismo destino que un anuncio a WhatsApp: el chat lo atiende un
  [[Agente-Conversacional-de-WhatsApp]], como en [[CUT-Captacion-de-Prospectos]].
