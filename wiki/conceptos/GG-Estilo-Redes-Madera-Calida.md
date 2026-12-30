---
titulo: Estilo de redes G&G Barber’s · Madera cálida
tipo: concepto
estado: activo
clientes: [GG-Barbers]
tags: [redes, diseño, instagram, facebook, estilo]
actualizado: 2026-12-30
---

# Estilo de redes G&G Barber’s · Madera cálida

**Estilo oficial** para todo lo que se publique en Facebook e Instagram de G&G Barber’s, desde el
30 de diciembre de 2026 (decisión de Angel y del dueño). Sustituye al estilo plata/gris de la
inauguración, que se sentía "gris y sin vida". Proyecto: [[GG-Barbers-Lanzamiento-Redes]].
Publicación: [[Make-GG-Publicacion-Automatica]].

## Foto

- Formato 1080 × 1350 (4:5). Recorte que deja la cabeza o el sujeto en el tercio superior, porque el
  texto vive abajo.
- **Corrección de color** (versión 2, con la calidez bajada a petición de Angel):
  - levantar sombras (`×1.08 + 0.02`) y curva S suave;
  - rojo `×1.03`, verde `×1.02`, azul `×0.96`;
  - saturación `×1.35`, contraste `×1.08`, nitidez `×1.3`.
- Fotos con piel en primer plano y luz cálida (p. ej. vapor) van más suaves: saturación `×1.12`,
  rojo `×0.99`, azul `×0.99`, para que la piel no se vea naranja.
- Nada de velo oscuro sobre toda la foto: solo un degradado café oscuro arriba (60 % → 0 en el
  26 %) y abajo (desde el 55 % hasta 96 %).

## Elementos gráficos

| Elemento | Posición | Especificación |
|---|---|---|
| Etiqueta | arriba izquierda | Libre Franklin 700, 24 px, tracking .25em, fondo madera `#D9A05B`, letra `#1A1208` |
| Logo marca de agua | arriba derecha | "G&G" Cinzel 700 60 px + "BARBER’S" 16 px + tijeras, blanco al 82 %, **sin fondo** |
| Título | abajo izquierda | Cinzel 700, 92 px, blanco, 2 líneas máximo |
| Línea de caramelo | bajo el título | 150 × 8 px, rayas diagonales rojo `#C8202F` / blanco / azul `#14305A` |
| Subtítulo | bajo la línea | Libre Franklin 500, 30 px, crema `#FFF7EC` |
| Pie | abajo | tijeras + "Anaxágoras 905 · Narvarte" Cinzel en madera; WhatsApp en etiqueta crema |

## Texto de la publicación

Párrafo corto en segunda persona, WhatsApp, dirección con 📍 y los hashtags fijos
`#GyGBarbers #BarberíaVIP #Narvarte #BarberíaCDMX #BenitoJuárez` (+1 o 2 temáticos). Sin
promociones ni descuentos. No dar horarios especiales que no estén confirmados.

## Flujo

1. Angel manda las fotos por el chat.
2. Recorte + corrección de color + composición HTML renderizada con Playwright a JPG.
3. Subida a una subcarpeta de la carpeta pública de imágenes en Drive (hereda "cualquiera con el
   enlace").
4. Filas nuevas en la hoja, **una por día a las 10:00**, con un escenario temporal `makeAPICall` que
   se borra al terminar.

> [!warning] Contradicción con el kit
> El kit de marca original no lleva color (negro, grafito, plata, hueso). Este estilo añade madera,
> rojo y azul marino **solo para redes**. Pendiente decidir si el kit se actualiza.

## Correlaciones

- [[Pipeline-de-Contenido-Social]]: mismo patrón de hoja → Make → Meta.
