---
titulo: G&G Barber's
tipo: cliente
estado: activo
tags: [barberia, narvarte, benito-juarez, cdmx, whatsapp, contenido]
actualizado: 2026-12-18
---

# G&G Barber's

> Barbería VIP en Narvarte Poniente, CDMX. Abrió el sábado 12 de diciembre de 2026. Es el
> cliente con el stack más completo del portafolio: agente de citas, recordatorios y dos
> vías de publicación en redes.

## Contexto del negocio

- **Posicionamiento**: barbería VIP, de oficio; experiencia para el caballero que cuida su
  imagen. En redes se presenta como «la barbería VIP de Narvarte».
- **Apertura**: sábado **2026-12-12** (se movió desde el 28 de noviembre).
- **Servicios oficiales**: Corte de cabello · Arreglo express de barba · Arreglo de barba
  tradicional · Arreglo de barba premium · Arreglo de ceja · Depilación de nariz y oídos.
- **Voz**: elegante, sobria, frases cortas. Ejemplos reales: «Degradado limpio, líneas
  precisas y un acabado que habla por sí solo», «Las canas también se llevan con estilo».
- Hashtags de marca: `#GyGBarbers #BarberíaVIP #Narvarte #BarberíaCDMX #BenitoJuárez
  #CortesDeHombre`.

## Canales

| Canal | Dato |
|---|---|
| Domicilio | Anaxágoras 905, Narvarte Poniente, Benito Juárez, CDMX (a una cuadra del metro Eugenia) |
| Horario | Lunes a viernes 9:00–19:00 · Sábado 9:00–17:00 |
| WhatsApp público (citas y Dante) | +52 1 55 4786 2032 · `wa.me/525547862032` |
| Instagram | @ggbarbers.mx (cuenta de negocio `17841473644530734`) |
| Facebook | Página `1451464018039847` |

Datos tomados de los escenarios de Make y de la hoja de publicaciones, corte 2026-12-12.

## Automatizaciones activas

| Escenario | ID | Qué hace | Página |
|---|---|---|---|
| Asistente G&G Barbers («Dante») | 6914875 | Agente IA de WhatsApp con 6 herramientas contra un `bot-api` (Supabase): servicios, disponibilidad, agendar, buscar, cancelar, reprogramar | pendiente |
| G&G herramienta citas (bot-api) | 6944004 | Herramienta de citas contra el `bot-api`; por el nombre y por los `CallSubscenario` de Dante, probablemente uno de sus subescenarios (sin verificar) | pendiente |
| G&G Recordatorio de citas (día anterior) | 7033720 | Recordatorio un día antes | pendiente |
| G&G Barbers · Publicación automática FB + IG | 6885366 | Publica desde una hoja de Google cada 15 min; 2 699 ejecuciones, 1 error (corte 2026-12-12) | pendiente |
| G&G Barbers · Foto por WhatsApp → FB + IG (IA) | 7504994 | Foto del barbero → visión IA → FB + IG | [[Make-GG-Foto-WhatsApp-FB-IG]] |

Los cuatro primeros no tienen página propia: es la deuda de lint más grande de este cliente.

## Notas operativas

- **Un solo número de WhatsApp para todo.** Clientes, Dante y ahora los barberos que mandan
  fotos usan el mismo número. Cada escenario filtra lo suyo; ver
  [[Make-GG-Foto-WhatsApp-FB-IG#Problemas conocidos]].
- **Dos vías de contenido que se complementan**: la hoja (planeado, programado, patrón
  generación 4) y la foto por WhatsApp (trabajo del día, patrón generación 5). Ver
  [[Pipeline-de-Contenido-Social]]. Vigilar que juntas no saturen el feed.
- **La hoja de publicaciones** («G&G Barbers», Google Sheets) tenía 37 posts publicados del
  2026-11-03 al 2026-11-20 y sirve imágenes con URLs `lh3.googleusercontent.com/d/<ID>`, que
  sí son de descarga directa (corte 2026-12-12).
- **Secretos expuestos en Make**: la llave del `bot-api` está en texto plano dentro del
  blueprint de Dante (un módulo de variable) y del 6944004. Debería vivir en una conexión o
  llave de Make. El valor **no** se copia aquí.
- **Conexión de Facebook «G&G BArbers» (12108462)** vence el **2027-01-02** según Make
  (corte 2026-12-12). La usan 6885366 y 7504994: si caduca, se detienen las dos vías de
  publicación.

> [!warning] Inferencia sin verificar
> El precio del corte ($350 MXN) aparece en los posts de la hoja, pero no se confirmó contra
> una lista de precios oficial. Por eso el prompt de la IA tiene prohibido mencionar precios.

## Correlaciones

- Mismo patrón de agente que [[Lefranm-Cosmeticos]] y [[Colegio-Maria-Chavarria-Vital]]
  ([[Agente-Conversacional-de-WhatsApp]]), pero con backend propio (Supabase) en vez de
  Calendar o Airtable: es la tercera respuesta a [[Persistencia-Airtable-vs-Data-Store]].
- Mismo pipeline que [[CUT-Contenido-Social]], pero con URLs `lh3` en la hoja y 1 error en
  2 699 ejecuciones (corte 2026-12-12). Refuerza la hipótesis de que el 46% de error del
  colegio viene de sus URLs `/view?usp=sharing`; no lo prueba.
- Riesgos: [[Riesgos-y-Deuda-Tecnica]].
