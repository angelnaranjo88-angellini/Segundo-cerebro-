---
titulo: Make · G&G Barbers · Foto por WhatsApp → FB + IG (IA)
tipo: automatizacion
estado: prototipo
plataforma: make
id_escenario: 7504994
clientes: [GG-Barbers]
tags: [contenido, whatsapp, vision, facebook, instagram, openai, data-store]
actualizado: 2026-12-18
---

# Make · G&G Barbers · Foto por WhatsApp → FB + IG (IA)

> Un barbero autorizado manda la foto de un corte al WhatsApp de G&G → la IA mira la foto,
> describe el corte y escribe un post para cada red → se publica en Facebook **y** en
> Instagram → el barbero recibe la confirmación con lo que la IA entendió.

Creado el 2026-12-18. **Inactivo** hasta que se haga el paso pendiente (ver abajo).
Es la generación 5 de [[Pipeline-de-Contenido-Social]] y el sucesor funcional del escenario
integrado que se había perdido (5037110, ver [[Escenarios-Inactivos]]).

## Pendiente para activarlo

1. **Cambiar el webhook del disparador.** La API de Make no puede crear webhooks de WhatsApp
   Business Cloud (`autoCreatable: false`), así que el escenario se guardó con un webhook
   **temporal** sin uso de otra cuenta de WhatsApp del propio Angel ("wha", 2547230). En
   Make: módulo 1 → *Create a webhook* → conexión de G&G (la del número 55 4786 2032) →
   *Save* → activar. Hay una nota roja en el lienzo con estas instrucciones.
2. **Agregar a los barberos a la lista blanca** (filtro entre los módulos 1 y 2). Hoy solo está
   el número personal del administrador. Los números del personal viven en Make, **no** en
   este repo (regla 5 de [[CLAUDE]]).
3. Primera prueba real: mandar una foto desde un número autorizado.

## Disparador

`whatsapp-business-cloud · watchEvents2` sobre el mismo número de WhatsApp que atiende
[[GG-Barbers|Dante]]. Ver la inferencia sobre webhooks compartidos en *Riesgos*.

## Flujo

1. **Filtro «Foto de personal autorizado»**: `messages[].type = image` **y** los últimos 10
   dígitos del remitente están en la lista blanca. Todo lo demás (mensajes de clientes,
   estados de entrega) se descarta aquí, antes de gastar IA.
2. `whatsapp-business-cloud · getMedia` — descarga la foto en binario.
3. `openai-gpt-3 · createModelResponse` — visión. Prompt de ~7.5 KB (ver *El prompt*);
   salida con `json_schema` estricto. El pie de foto del WhatsApp entra como
   «NOTA DEL BARBERO».
4. `json · ParseJSON` (estructura 619288) — `raw_result` llega como **texto**, no como
   objeto; sin este módulo `{{3.raw_result.facebook}}` devuelve el JSON entero.
5. `builtin · BasicRouter`
   - **Ruta A · `apta_para_publicar = true`**
     1. `facebook-pages · UploadPhoto` (v6) — sube el binario a la página con el texto de
        Facebook + pie fijo (dirección, horario, liga `wa.me`, 3 hashtags).
     2. `facebook-pages · GetPhoto` — recupera `width`, `height` e `images[1].source`
        (URL pública del CDN de Facebook).
     3. `instagram-business · CreatePostPhoto` — publica pasando la foto por **wsrv.nl** para
        dejarla en JPEG de 1080 px dentro del rango de proporción de Instagram (ver
        *Imagen para Instagram*). Ubicación: Colonia Narvarte (`140467832644202`).
     4. `datastore · AddRecord` — bitácora (`PUBLICADA` o `SOLO_FACEBOOK`).
     5. `whatsapp-business-cloud · sendMessage` — confirma al barbero: liga del post de
        Facebook, estado de Instagram y la `descripcion_tecnica` para que valide qué entendió
        la IA.
   - **Ruta B · `apta_para_publicar = false`** → bitácora `NO_APTA` → WhatsApp al barbero con
     el motivo y la instrucción de reenviar con la nota «publicar» si sí la quiere.
6. **Manejadores de error en cada módulo externo.** Un escenario con disparador instantáneo
   se desactiva al primer error no manejado, así que ninguno queda sin manejar:
   descarga / IA / JSON / Facebook → aviso por WhatsApp + *Ignore*; `GetPhoto` e Instagram →
   *Resume* (Instagram con `id = "ERROR"`, para que la confirmación diga «Facebook ✅,
   Instagram ⚠️»); bitácora y mensajes → *Resume* / *Ignore*.

## El prompt

Vive completo en el módulo 3. Estructura:

- **La marca**: nombre con apóstrofo, posicionamiento VIP, dirección, servicios oficiales,
  voz con 4 ejemplos reales tomados de los posts publicados.
- **Etapa con fecha de caducidad**: una expresión de Make evalúa la fecha y dice
  `APERTURA` hasta el 2027-01-08 y `REGULAR` después, para que el copy deje de decir
  «acabamos de abrir» solo, sin editar el prompt.
- **Paso 1** — analizar como barbero (tipo de fade, zona superior, detalles, barba); si duda,
  usar el término más general.
- **Paso 2** — ¿es publicable? `false` para memes, capturas, fotos borrosas, datos personales
  legibles. La nota «publicar» lo fuerza.
- **Paso 3** — reglas de copy: sin nombres, edades ni rasgos del cliente; sin precios ni
  promociones inventadas; sin engagement bait; **sin dirección, teléfono ni hashtags en el
  cuerpo** (los pone Make, determinísticos).
- **Optimización por red**:
  - Facebook: gancho ≤80 caracteres (lo visible antes de «Ver más»), 60–120 palabras,
    cierra con una pregunta genuina; 3 hashtags fijos.
  - Instagram: primera línea ≤125 caracteres **con el nombre del corte y «Narvarte»**
    (búsqueda por palabra clave), 40–90 palabras, llamada a guardar/compartir + agendar;
    6–9 hashtags (5 fijos + 1–4 del corte).

Salida (`json_schema` estricto): `apta_para_publicar`, `motivo_no_apta`, `tipo_contenido`,
`descripcion_tecnica`, `facebook`, `instagram`, `hashtags_facebook`, `hashtags_instagram`.

## Imagen para Instagram

Instagram exige URL pública, JPEG y proporción entre 4:5 y 1.91:1. La foto de WhatsApp no
tiene URL pública, así que se reutiliza la que genera Facebook y se pasa por
`https://wsrv.nl/?url=…&w=1080…&output=jpg`:

| Proporción de la foto (alto/ancho) | Qué hace |
|---|---|
| > 1.25 (más vertical que 4:5, p. ej. 3:4 del celular) | Lienzo 1080×1350 con bordes oscuros (`fit=contain`, `#0d0d0d`) |
| < 0.5236 (más panorámica que 1.91:1) | Lienzo 1080×566 con bordes |
| En rango | Solo redimensiona a 1080 de ancho |

Verificado el 2026-12-18 desde Make (escenario de prueba 7419253): wsrv.nl respondió
`200 image/jpeg`, 183 725 bytes, para una foto vertical.

> [!warning] Inferencia sin verificar
> Que `images[1]` de `GetPhoto` sea siempre la versión más grande, y que Instagram acepte la
> URL de wsrv.nl en producción. Se confirma con la primera foto real; si falla, el barbero
> recibe «Instagram ⚠️» y Facebook queda publicado.

## Persistencia

Data store **226247** «G&G · Bitácora publicaciones por foto» (1 MB, estructura 619278):
fecha, remitente (solo `***` + últimos 4 dígitos), estado, tipo, descripción técnica, nota
del barbero, textos, ids de post y formato de la foto. A ~2 KB por registro caben del orden
de 500 publicaciones. Ver [[Persistencia-Airtable-vs-Data-Store]].

## Métricas

| Métrica | Valor | Corte |
|---|---|---|
| Ejecuciones en producción | 0 (inactivo) | 2026-12-18 |
| Tokens por foto (pruebas) | 4 077 y 4 152 | 2026-12-18 |
| Pruebas del prompt | 2 corridas, 2 publicables, 0 errores | 2026-12-18 |

Costo esperado por foto publicada: ~10 operaciones de Make + una llamada de visión. Cada
mensaje de cliente al número de G&G también dispara este escenario y se descarta en el
filtro: **1 operación por mensaje**.

## Problemas conocidos

- **Dante contesta a las fotos del barbero.** [[GG-Barbers|Dante]] (6914875) tiene una ruta
  «Audio, foto u otro» que responde «Por ahora solo puedo leer mensajes de texto…». Cuando un
  barbero mande una foto recibirá ese mensaje además de la confirmación. Arreglo propuesto
  (no aplicado, pendiente de autorización): excluir los números autorizados en ese filtro.
- **Depende de que Facebook publique primero**: si falla Facebook no hay URL pública y
  tampoco sale en Instagram.
- **Depende de wsrv.nl**, un servicio gratuito de terceros.
- **Conexión de Facebook con caducidad**: la conexión «G&G BArbers» (12108462), que usan
  este escenario y la publicación programada 6885366, mostraba vencimiento el
  **2027-01-02** (corte 2026-12-12). Hay que reautorizarla antes.

> [!warning] Inferencia sin verificar
> Que un segundo webhook en el mismo número no le quite mensajes a Dante. La evidencia: en
> la cuenta personal de WhatsApp, cuatro webhooks de escenarios distintos tenían la misma
> cola (19 mensajes cada uno), lo que indica que Make reparte cada evento a todos. Verificar
> que Dante siga respondiendo después de activar este escenario.

## Correlaciones

- Cliente: [[GG-Barbers]].
- Genealogía y lecciones: [[Pipeline-de-Contenido-Social]] (generación 5). Retoma la idea
  de 5037110 de [[Escenarios-Inactivos]], que nunca habría publicado en Instagram porque le
  pasaba la URL privada de WhatsApp.
- Hermano de [[Make-CUT-Creacion-de-Contenido-Sheets]]: misma visión → FB + IG, pero
  disparado por persona en vez de por cola.
- Riesgo de capa IA: [[Riesgos-y-Deuda-Tecnica]], [[Agente-Conversacional-de-WhatsApp]].
