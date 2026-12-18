---
titulo: Bitácora
tipo: sintesis
estado: activo
actualizado: 2026-12-18
---

# Bitácora

> Registro cronológico, lo más nuevo arriba. Append-only: no se edita el pasado.
> Prefijos: `ingesta` · `sintesis` · `lint` · `decision`.

## [2026-12-18] decision | G&G Barber's: foto por WhatsApp → IA → Facebook + Instagram

Pedido: rescatar el escenario que integraba Facebook e Instagram y hacer uno para G&G Barber's
en el que una foto de corte mandada por WhatsApp se convierta en una publicación optimizada
para cada red.

- **El escenario perdido** era `Publicacion multi-canal (Instagram + Facebook)` (5037110),
  inactivo y con 0 ejecuciones; no habría publicado en Instagram porque le pasaba la URL
  privada de WhatsApp. Documentado en [[Escenarios-Inactivos]].
- **Creado** [[Make-GG-Foto-WhatsApp-FB-IG]] (7504994): lista blanca de remitentes → visión
  IA con JSON estricto → Facebook (binario) → Instagram (URL del CDN de Facebook vía
  wsrv.nl) → bitácora en el data store 226247 → confirmación al barbero. Manejadores de error
  en todos los módulos externos.
- **Probado** el prompt en un escenario bajo demanda (7419253, ya desactivado): 5 corridas,
  la primera falló por pasar el esquema como texto; las demás bien. wsrv.nl respondió
  `200 image/jpeg` desde Make.
- **Queda inactivo**: la API de Make no crea webhooks de WhatsApp. Se guardó con un webhook
  temporal sin uso de otra cuenta propia; falta cambiarlo por uno de la conexión de G&G y
  agregar a los barberos a la lista blanca.
- **No se tocó a Dante** (6914875). Su ruta «Audio, foto u otro» va a contestarle también al
  barbero; se propuso excluir los números autorizados en ese filtro.

Páginas nuevas: [[GG-Barbers]], [[Make-GG-Foto-WhatsApp-FB-IG]]. Actualizadas:
[[Pipeline-de-Contenido-Social]] (generación 5 y 4b), [[Escenarios-Inactivos]],
[[Riesgos-y-Deuda-Tecnica]] (sección 7 y acciones 7–8),
[[Agente-Conversacional-de-WhatsApp]], [[index]].

Pendiente de lint: 4 escenarios activos de G&G sin página propia (6914875, 6944004, 7033720,
6885366). La llave del `bot-api` está en texto plano en dos blueprints de G&G y **no** se
copió al wiki.

## [2026-09-05] lint | Primer chequeo de salud del wiki

40 páginas, 37 destinos de enlace distintos. **Cero enlaces rotos** y cero páginas huérfanas
dentro de `wiki/`.

Huérfanas fuera de `wiki/` y aceptadas por diseño: las seis de `plantillas/` (se copian, no se
enlazan) y `README.md` (es la portada de GitHub, no un nodo del grafo).

Los destinos `[[...]]`, `[[Nombre-Del-Archivo]]` y `[[Pagina]]` que aparecen en [[CLAUDE]] y en
las plantillas son ejemplos de sintaxis, no enlaces reales.

Pendiente para el próximo lint: verificar que las métricas con corte 2026-09-05 sigan vigentes;
todas envejecen a diario.

## [2026-09-05] sintesis | Tres páginas de correlación del portafolio

Escritas [[Correlacion-de-Proyectos]], [[Patrones-Reutilizables]] y
[[Riesgos-y-Deuda-Tecnica]] cruzando las cuatro fuentes ingeridas hoy.

Hallazgo principal: **no hay seis proyectos, hay dos patrones aplicados a tres negocios.**
Los tres agentes conversacionales son el mismo escenario de Make con distinta tabla y distinto
prompt; los tres seguimientos son literalmente los mismos tres módulos.

Hallazgo cuantitativo: los escenarios que llaman a un modelo fallan el **8.2%** de las veces y
consumen el **88.6%** de los créditos; los que no lo hacen fallan el **0.1%**. 250 de los 253
errores del entorno están en la capa de IA.

Contradicciones abiertas: persistencia partida entre Airtable y Data Store sin criterio; repo
`Nuevo-Proyecto-Marista` con contenido dental; `(copy)` en producción; Chavarría agenda sin
consultar disponibilidad.

## [2026-09-05] ingesta | Hoja "CUT - FOTOS PARA PUBLICAR"

→ [[Fuente-Hoja-CUT-Fotos]]. La cola de publicación del colegio: seis columnas que son a la vez
backlog, texto generado y bitácora de ids de post.

Detectado que las `URL_IMAGEN` usan el formato `/view?usp=sharing`, que no es descarga
directa — hipótesis principal del 46% de error de
[[Make-CUT-Creacion-de-Contenido-Sheets]].

Actualizó: [[CUT-Contenido-Social]], [[Make-CUT-Creacion-de-Contenido-Sheets]],
[[Colegio-Maria-Chavarria-Vital]], [[Pipeline-de-Contenido-Social]].

## [2026-09-05] ingesta | Catálogo de precios Lefranm

→ [[Fuente-Catalogo-Lefranm]]. ~52 SKUs (`Lf-001`–`Lf-052`), $65–$589 MXN, registro COFEPRIS
`2409165018X00154`. El catálogo ya está organizado por problema de piel, que es como pregunta
el cliente por WhatsApp.

Deuda señalada: vive en un PDF, no en la tabla de Airtable que el agente ya consulta.

Actualizó: [[Lefranm-Cosmeticos]], [[Lefranm-Agente-de-Ventas]].

## [2026-09-05] ingesta | Inventario de escenarios de Make

→ [[Fuente-Inventario-Make]]. 22 escenarios del equipo 1436402: 7 activos, 15 apagados (14 con
cero ejecuciones). 6 079 ejecuciones acumuladas, 25 133 operaciones, 253 errores, ~35 677
créditos.

Creadas las 8 páginas de `wiki/automatizaciones/`, los 6 conceptos, los 6 proyectos y los 3
clientes. Es la ingesta fundacional del wiki.

Descubrimiento lateral: cinco escenarios creados el mismo día (2026-05-12) y ninguno activado.
Dos de ellos —reporte semanal de citas y petición de reseña post-cita— siguen sin sustituto y
son las ideas de mejor retorno por módulo del inventario. Ver [[Escenarios-Inactivos]].

## [2026-09-05] ingesta | LLM Wiki de Andrej Karpathy

→ [[LLM-Wiki-Karpathy]]. Fuente fundacional. Define las tres capas (fuentes crudas · wiki ·
esquema), las tres operaciones (ingesta · consulta · lint) y el papel de `index.md` y `log.md`.

## [2026-09-05] decision | Estructura del vault

Instanciado el patrón para este dominio. Decisiones tomadas:

- **Español en todo el contenido**, nombres de archivo sin acentos para que los enlaces
  `[[...]]` no se rompan entre sistemas de archivos.
- **Frontmatter obligatorio** con `tipo`, `estado` y `actualizado`, para que Dataview pueda
  consultar el wiki en vez de depender de tablas escritas a mano.
- **Cinco carpetas** en `wiki/`: proyectos, clientes, automatizaciones, conceptos, síntesis,
  fuentes. Las automatizaciones tienen carpeta propia porque en este dominio un escenario de
  Make **es** una entidad de primera clase, no un detalle de implementación.
- **Toda métrica lleva fecha de corte.** Los números de este portafolio cambian cada día.
- **Sin secretos en el repo.** Tokens, API keys y datos personales de clientes finales quedan
  fuera; se referencia dónde viven, no su valor.

Ver [[CLAUDE]].
