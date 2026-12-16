# Prenzao · identidad visual

Repositorio de marca de **Prenzao**: logo, tipografía, color, normas e imprenta.
Está pensado para que cualquier persona o IA pueda leerlo y diseñar piezas que se vean y se sientan Prenzao.

> **Quién decide:** Jostin diseña y aprueba cada decisión de marca. Todo lo que propongas es un borrador para que él lo audite.
> Si algo de este repo choca con lo que Jostin diga después, gana Jostin.
> Lo marcado como pendiente **no está decidido**: no lo des por hecho ni lo decidas por él.

## Qué es Prenzao (en pocas líneas)
- Sándwiches prensados, cocina de barrio con sazón casera de familia.
- Para todo el mundo. Se debe sentir **hecho en casa, no industrial**: cálido, con apetito, cercano.
- Visión de marca nacional, pero hoy es un local pequeño: las piezas deben ser fáciles y baratas de imprimir (pocas tintas, CMYK).

## Lo que la marca quiere transmitir (criterios de Jostin)
Criterios que Jostin dio para la letra y la marca:
- Rellena, redonda y suave. Divertida y a la vez formal. Única y legible.
- Contraformas en forma de **gota de salsa de ajo**.
- Cero filos, cero ángulos de 90°, todas las uniones suaves (continuidad G2, "regla Apple").
- La idea del **sándwich prensado**: la letra se construye en tercios, como pan, relleno y pan.
- Asimetrías ordenadas sí; caos no.
- Debe competir en fuerza con las grandes marcas de comida rápida sin copiar a ninguna.

## Lo que NO es Prenzao (direcciones ya rechazadas)
- Nada que "parezca hecho por IA": composiciones de plantilla, logos falsos o redibujados, mockups de moda.
- Fuentes ajenas para la marca: se rechazaron Fraunces + DM Sans (borradores v1 de carta y volante, 14-dic-2026), Titan One y la tipografía anterior "Prensada Black".
- Colores fuera de la paleta (ni rojo).
- Detalle en `referencias/DIRECCIONES_RECHAZADAS.md`.

## Estado al 16-dic-2026
| Pieza | Estado |
|---|---|
| Logo B (v3) | Elegido por Jostin el 11-dic-2026 como opción final. Ver `logo/` |
| Paleta | Oficial: 5 colores con Pantone, CMYK y HEX. Ver `color/` |
| Prenzao Bold, mayúsculas | Aprobada |
| Prenzao Bold, minúsculas | Las 27 (a–z y ñ) aprobadas por Jostin en 6 rondas y metidas en la v2.200 el 16-dic. Acentos á é í ó ú ü sobre las bases aprobadas, con tilde y diéresis **provisionales, sin aprobar** (ver `tipografia/auditoria/propuestas/acentos_bold.md`) |
| Prenzao Regular y Sans | **Sin aprobar** |
| Kerning | Bold: solo entre mayúsculas, cifras y signos; los pares con minúsculas se quitaron en la v2.200 porque eran de las formas viejas. Regular y Sans: automático, sin revisión |
| Licencia de la fuente | Pendiente |
| PDF de imprenta | Preflight por código 12/12 OK, sin certificar PDF/X-4 |

## Paleta (resumen)
| Color | HEX | Pantone | CMYK | Uso |
|---|---|---|---|---|
| Naranja Brasa | `#E35205` | 166 C | 0 76 100 0 | marca, rellenos, títulos grandes |
| Espresso Tostado | `#382F2D` | 412 C | 45 55 55 85 (texto en K100) | letras y texto |
| Crema Ajo | `#EFDBB2` (pantalla `#F7F0E2`) | 7506 C | 0 7 26 0 | fondo |
| Dorado Plancha | `#F2A900` | 130 C | 0 32 100 0 | apoyo y precios |
| Verde Cilantro | `#00843D` | 348 C | 96 0 100 12 | solo acento |

Protagonistas: Naranja y Espresso sobre fondo Crema. Dorado y Verde solo de apoyo.
Combinaciones del logo: 1 crema sobre naranja, 2 crema sobre espresso, 3 espresso sobre dorado, 4 naranja sobre crema.
Tokens listos para usar: `color/paleta.json` y `color/paleta.css`.

## Logo (resumen)
- Bloque de 2523,69 × 2291,09 u (unidades de la fuente, 1000 u por em). Dos filas, PREN y ZAO, entre un "pan" arriba y uno abajo.
- Zona de respeto: 234,67 u alrededor (9,3 % del ancho del logo).
- Tamaño mínimo recomendado: 13,9 mm de ancho en offset y digital; 22,2 mm en serigrafía, vinilo y bordado.
- No se redibuja, no se deforma, no se recolorea fuera de las combinaciones. Siempre desde los SVG de `logo/`.
- Reglas completas: `logo/Logo_Prenzao_v3_2026-12-11.md`.

## Mapa del repositorio
| Carpeta | Contenido |
|---|---|
| `logo/` | Logo B en SVG: las 4 combinaciones y la forma sola a una tinta; documento del logo v3; `maestros/` (SVG maestros naranja y espresso, PNG, láminas) y `fabricacion/` (DXF y STL) |
| `color/` | Paleta oficial en JSON y CSS |
| `tipografia/` | Familia Prenzao v2.100: `fuentes/` (Bold, Regular y Sans en OTF y TTF), `especimenes/`, normas de construcción v0.13 vigentes y `historico/` con la v0.12. Para cerrar la tipografía: `BRIEF_TIPOGRAFIA.md`, `AUDITORIA_PLANTILLA.md`, `auditoria/` (medidas y rondas) y `especimenes/auditoria/` |
| `normas/` | Guía de diseño para auditar piezas (16-dic-2026) |
| `imprenta/` | Especificaciones de imprenta; `pdf/` con los 11 PDF del logo y la carta de verificación de color A4 |
| `referencias/` | Investigación de marca con fuentes y direcciones rechazadas |
| `FALTANTES.md` | Lo que todavía no está aquí y dónde está |

## Notas sobre los documentos
- Los documentos de `normas/`, `logo/`, `tipografia/` e `imprenta/` se copiaron tal cual del proyecto de trabajo. Las rutas que mencionan (`~/Prenzao_Bold_Kit/...`) son del PC de Jostin, no de este repo.
- `tipografia/Familia_Prenzao_v1.300_2026-12-11.md` conserva su nombre original, pero su contenido es la **v2.100** vigente.
- Los SVG del logo se generaron a partir del trazado exacto de los SVG oficiales de combinación 1, 2 y 4; la combinación 3 usa el mismo trazado con los colores de la tabla de imprenta (mismo `viewBox` 2993,03 × 2760,42 y la misma ruta); solo se quitaron los metadatos. La forma sola sin fondo es ese mismo trazado, sin la zona de respeto.
- Lo poco que falta (informes de Font Bakery y código de la familia v2.1) está en `FALTANTES.md`.

## Cómo usar este repo si eres una IA
1. Lee este README, luego `normas/Guia_Diseno_Prenzao_2026-12-16.md` como lista de chequeo.
2. Usa solo la paleta de `color/` y el logo de `logo/`.
3. Para texto, usa la familia Prenzao de `tipografia/fuentes/`. Recuerda que en Bold solo las mayúsculas y las 27 minúsculas sin acento están aprobadas; nunca la reemplaces con otra fuente.
4. Marca cada cifra como medida, estimada o supuesta. No digas "cumple" sin haberlo medido.
5. Entrega borradores con lo que decidiste y por qué, para que Jostin los audite.
