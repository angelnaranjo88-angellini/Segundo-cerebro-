---
titulo: G&G Barbers · Publicación automática FB + IG
tipo: automatizacion
estado: activo
clientes: [GG-Barbers]
tags: [make, google-sheets, facebook, instagram]
actualizado: 2026-12-23
---

# G&G Barbers · Publicación automática FB + IG

> Escenario de Make **6885366** que publica la campaña de inauguración de [[GG-Barbers]] en
> Facebook e Instagram a partir de una hoja de Google. Creado el 2026-11-03 tomando como base
> [[Make-CUT-Creacion-de-Contenido-Sheets]], pero **sin OpenAI**: el texto viene escrito en la hoja.

## Disparador

Cada 15 minutos. Revisa la hoja "G&G Barbers" (pestaña `Hoja 1`) y toma la primera fila sin `ESTADO`.

## Flujo

1. `google-sheets · filterRows` — primera fila con `ESTADO` vacío (las filas están en orden de fecha).
2. **Filtro**: solo sigue si `FECHA_PUBLICACION` (hora de CDMX) ya pasó.
3. `facebook-pages · CreatePostWithPhotos` — página G&G Barber's (`1451464018039847`), foto por URL.
4. `google-sheets · updateRow` — `ESTADO = PUBLICADO`, `ID_FACEBOOK`, `PUBLICADO_EL`.
5. `instagram-business · CreatePostPhoto` — @ggbarbers.mx (`17841473644530734`). Si falla, se ignora
   (Facebook ya quedó publicado y la fila marcada).
6. `google-sheets · updateRow` — `ID_INSTAGRAM`.

Imagen: `https://lh3.googleusercontent.com/d/<ID_ARCHIVO>=w1080-h1350-rj` (el sufijo `-rj` pide JPEG,
que es lo único que acepta Instagram; las imágenes originales son PNG de 1080 × 1350).

## Persistencia

Hoja de Google "G&G Barbers": columnas `N, FECHA_PUBLICACION, TEMA, URL_IMAGEN, ID_ARCHIVO, TEXTO,
ESTADO, ID_FACEBOOK, ID_INSTAGRAM, PUBLICADO_EL`. 53 filas (corte 2026-11-03).

## Métricas

| Métrica | Valor | Corte |
|---|---|---|
| Ejecuciones de prueba | 1, sin publicar (nada vencido) | 2026-11-03 |
| Primera publicación real (post 1) | OK en Facebook e Instagram, 10:59 CDMX | 2026-11-03 |
| Operaciones estimadas | ~100/día de revisión + 5 por publicación | 2026-11-03 |

## Problemas conocidos

- La carpeta de Drive con `Publi1…Publi55` debe seguir compartida como "cualquiera con el enlace"
  (la compartió el humano el 2026-11-03). Si se cierra, las publicaciones fallan y Make desactiva el
  escenario tras 3 errores.
- El filtro tiene una excepción que deja pasar siempre la fila `N = 1` (se usó para la prueba). Es
  inofensiva porque esa fila ya está publicada.

El truco `=w1080-h1350-rj` para servir JPEG desde Drive quedó **verificado** con la publicación 1
(2026-11-03): Instagram la aceptó (ID 18091292756306676).

- No hay conexión de Google Drive en Make (solo Google Sheets), por eso no se descarga el archivo
  de forma autenticada.

## Correlaciones

Deriva de [[Pipeline-de-Contenido-Social]] y de [[Make-CUT-Creacion-de-Contenido-Sheets]]; quita la
capa de IA, que concentraba casi todos los errores del entorno (ver [[Riesgos-y-Deuda-Tecnica]]).

## Pausa (2026-11-25)

Escenario 6885366 **desactivado** a petición de Angel: la inauguración se movió al 12 de diciembre
y hay que corregir las publicaciones pendientes con fecha y quitar las cuentas regresivas. Se
reactiva cuando la hoja quede corregida.

## Reactivación (2026-11-26)

Hoja corregida: las filas pendientes 50–55 (cuentas regresivas y piezas con fecha del 28) se
**sobrescribieron** con las 17 publicaciones nuevas **R01–R17** (filas 49–65 de la hoja), 26 nov –
12 dic, imágenes JPG en la subcarpeta pública "G&G Barbers, nueva fecha". Escritura con un escenario
temporal `makeAPICall` (PUT a `Hoja 1!A49:J65`), borrado después. Escenario 6885366 **reactivado**.
La R01 sale el 26 nov a las 18:00.

**Ajuste (2026-11-26):** a petición de Angel, la R01 se publicó al momento (12:38, Facebook e
Instagram) y R02–R17 quedaron todas a las **10:00** (incluida "Hoy abrimos" del 12 dic).

## Lote de Navidad y fin de año (2026-12-23)

- **Revisión 11 dic:** Angel vio el perfil detenido en "Faltan 3 días". No era falla: R15 y R16
  estaban publicadas (hoja con IDs y la API de Instagram las listaba); la pestaña del navegador no
  se había recargado. R17 salió el 12 dic a las 10:04.
- **23 dic:** se agregaron las filas 66–72 (N1–N7) con un escenario temporal `makeAPICall`
  (PUT a `Hoja 1!A66:J72`), borrado después. Se ejecutó el escenario a mano y **N1 salió a las
  22:19** en Facebook e Instagram. El resto sale solo en su fecha (24, 25, 26, 28, 29 y 31 dic).
- El escenario no se tocó: sigue activo, cada 15 min (corte 2026-12-23).

