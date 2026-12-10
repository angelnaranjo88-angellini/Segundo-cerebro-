---
titulo: G&G — Campañas de inauguración en Meta Ads
tipo: proyecto
estado: activo
clientes: [GG-Barbers]
tags: [meta-ads, whatsapp, inauguracion]
inicio: 2026-11-05
actualizado: 2026-11-05
---

# G&G — Campañas de inauguración en Meta Ads

> Dar a conocer la barbería y llenar la agenda del 28-nov y las semanas siguientes con
> anuncios cuyo botón abre WhatsApp directo.

## Decisiones tomadas (2026-11-05)

- **Presupuesto aprobado: $300 MXN/día** (+ IVA), recarga prepago desde la app y método de pago.
- Reparto 80/20: **Mensajes a WhatsApp $240/día** + **Alcance $60/día**.
- Radio **5 km** en ambas campañas desde Anaxágoras 905 (ampliado de 3/4 km el 2026-11-05, aún en borrador). Instagram encendido.
- 3 creativos en un solo conjunto: "No es una barbería más", "No es un corte. Es una
  experiencia.", "Tu lugar te espera".
- Mensaje pre-llenado corto (lección de [[Fuente-Reporte-Cierre-Campana-CUT]]: 83% abandona
  si es largo).
- No tocar segmentación a media campaña; el cambio post-apertura se hace con anuncios nuevos.

## Estructura en Meta Ads (publicada 2026-11-05)

Cuenta `2028240577840135`. **Publicadas el 2026-11-05**: campañas ACTIVE, anuncios en revisión de Meta;
entrega desde el **2026-11-05 16:00** (adelantado a petición del cliente; antes 2026-11-06 07:00).

> El anuncio de alcance se rechazó al primer intento por `link_title` obsoleto en el CTA
> (objetivo Reconocimiento); se rehízo el creativo inline sin ese campo y pasó.

| Campaña | ID | Objetivo | Presupuesto | Conjunto |
|---|---|---|---|---|
| G&G \| Inauguración \| Mensajes WhatsApp | `120260302413610112` | Interacción → conversaciones WhatsApp | $240/día (CBO) | `120260302418590112`: 5 km, hombres 20–50 como sugerencia, Advantage+ audiencia y ubicaciones |
| G&G \| Inauguración \| Alcance Narvarte | `120260302525840112` | Reconocimiento → alcance | $60/día (CBO) | `120260302527970112`: 5 km, 18+, máx. 2 impresiones/7 días |

Inicio: 2026-11-05 16:00 (CDMX). Sin fecha de fin.

Anuncios (todos con botón **Enviar mensaje de WhatsApp**):
- "No es una barbería más" — creativo `1585602343374761` (en ambas campañas)
- "No es un corte, es una experiencia" — creativo `2376991489762806`
- "Tu lugar te espera" — creativo `1673905231199435` (v2, sin "solo hay dos sillones"; reemplazó a `28947812128213075` el 2026-11-05)

> [!warning] Pendiente de verificar
> Los 7 objetos del borrador están VALIDATED sin errores (revisado 2026-11-05, ya con el
> WhatsApp vinculado). La validación final ocurre al publicar. El mensaje pre-llenado no se pudo configurar desde la API; se ajusta en
> Ads Manager.

## Resultados acumulados (corte 2026-12-09, campañas en pausa)

| Anuncio | Gasto | Alcance | Conversaciones | $/conv. |
|---|---|---|---|---|
| No es una barbería más | $1,775.56 | 7,874 | 87 | $20.41 |
| Tu lugar te espera | $685.50 | 2,862 | 26 | $26.37 |
| No es un corte, es una experiencia | $122.39 | 869 | 1 | $122.39 |
| Alcance · No es una barbería más | $640.74 | 85,808 | — | $7.47 / mil alcanzadas |

Ganador claro: titular grande en mayúsculas + objeto del oficio (navaja) sobre negro.
La inauguración se movió al **12 de diciembre de 2026**; los anuncios publicados dicen 28 de
noviembre, así que no deben reactivarse sin cambiar texto e imagen.

## Campaña apertura 12-dic (borrador, 2026-12-10)

| Campo | Valor |
|---|---|
| Campaña | `120260937966540112` "G&G \| Apertura 12 dic \| Mensajes WhatsApp \| 8 km" |
| Conjunto | `120260937966850112`: radio **8 km**, hombres 20–50 como sugerencia, Advantage+ |
| Presupuesto | Total **$1,725 MXN + IVA ≈ $2,000**, del 10 al 24-dic (fin 23:59) |
| Anuncios | "La espera terminó 12·12" (`2415444029209933`) y "Tu lugar ya está listo" (`1067585746351476`), a color, feed 4:5 + Stories/Reels 9:16 |

Pago con saldo prepagado (sin tarjeta). Imágenes en `vistas-previas/apertura-12-dic/`.
La foto del local la limpió el cliente con ChatGPT; el retoque manual con OpenCV no dio calidad.

## Capacidad estimada

> [!warning] Inferencia sin verificar
> 2 barberos × ~45 min por servicio ≈ 26 citas en día hábil y ≈ 21 en sábado. A $15–25 por
> conversación, $240/día darían 10–16 conversaciones diarias: la agenda se llena antes por el
> lado de los anuncios que por el de las sillas. El cuello de botella es responder y agendar.

## Pendientes

- ~~Crear cuenta de WhatsApp Business~~ — hecha, estado Conectado (2026-11-05).
- ~~Vincular WhatsApp a la página~~ — hecho 2026-11-05; el formulario de la página solo lo aceptó escrito como **1 55 4786 2032** (con el 1).
- ~~Cuenta de anuncios en MXN dentro del portafolio~~ — `2028240577840135`, con pago e Instagram (2026-11-05).
- Confirmar que el bot esté listo antes de encender, o asignar quien conteste.

## Correlaciones

[[GG-Barbers]] · [[CUT-Captacion-de-Prospectos]] · [[Agente-Conversacional-de-WhatsApp]]
