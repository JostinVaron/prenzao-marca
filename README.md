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

## Estado al 18-dic-2026
| Pieza | Estado |
|---|---|
| Logo P1 (pan espejo) | Aprobado por Jostin el 16-dic-2026, reemplaza al v3. SVG, PNG, DXF y PDF en el repo desde el 18-dic-2026 con la paleta calibrada. Ver `logo/Logo_Prenzao_P1_2026-12-16.md` |
| Plantillas visuales | En borrador, sin aprobar. Para retomarlas: `plantillas/CONTINUAR.md` |
| Paleta | Oficial y calibrada por Jostin el 18-dic-2026: 5 colores con Pantone C y U, HEX, RGB y CMYK FOGRA39. Ver `color/` |
| Tipografía | **Completa y aprobada por Jostin (18-dic-2026):** Prenzao Bold y Regular v3.605, Prenzao Condensed Bold y Regular v3.605 y Prenzao Sans v3.603 en 4 estilos, con kerning completo y Font Bakery 0 FAIL. Ver `tipografia/fuentes/LEEME_Tipografia.md` |
| Licencia de la fuente | Pendiente |
| PDF de imprenta | Preflight por código 12/12 OK, sin certificar PDF/X-4 |

## Paleta (resumen)
| Color | HEX | Pantone | CMYK (FOGRA39) | Uso |
|---|---|---|---|---|
| Naranja Brasa | `#E65404` | 166 C / 166 U | 0 75 100 5 | marca, rellenos, títulos grandes |
| Espresso Tostado | `#30261D` | Black 4 C / Black 4 U | 30 60 75 95 (texto pequeño en K100) | letras y texto |
| Crema Ajo | `#EFDBB4` (pantalla `#F7F0E2`) | 7506 C / 7506 U | 5 13 35 0 | fondo |
| Dorado Plancha | `#E1A526` | 2007 C / 2007 U | 5 35 95 10 | apoyo y precios |
| Verde Cilantro | `#006939` | 349 C / 349 U | 90 10 95 45 | solo acento |

Protagonistas: Naranja y Espresso sobre fondo Crema. Dorado y Verde solo de apoyo.
Combinaciones del logo: 1 crema sobre naranja, 2 crema sobre espresso, 3 espresso sobre dorado, 4 naranja sobre crema.
Tokens listos para usar: `color/paleta.json` y `color/paleta.css`.

## Logo (resumen)
- Logo P1 (pan espejo). Bloque de 2523,69 × 2408,42 u (unidades de la fuente, 1000 u por em). Dos filas, PREN y ZAO, entre un "pan" arriba y uno abajo.
- Zona de respeto: 234,67 u alrededor (9,3 % del ancho del logo).
- Tamaño mínimo recomendado: 13,9 mm de ancho en offset y digital; 22,2 mm en serigrafía, vinilo y bordado.
- No se redibuja, no se deforma, no se recolorea fuera de las combinaciones. Siempre desde los SVG de `logo/`.
- Reglas completas: `logo/Logo_Prenzao_P1_2026-12-16.md` (cambios de P1) y `logo/Logo_Prenzao_v3_2026-12-11.md` (construcción).

## Mapa del repositorio
| Carpeta | Contenido |
|---|---|
| `logo/` | Logo P1 en SVG: las 4 combinaciones y la forma sola a una tinta; documentos del logo P1 y v3; `maestros/` (SVG maestros naranja y espresso, PNG, láminas) y `fabricacion/` (DXF y STL) |
| `color/` | Paleta oficial en JSON y CSS |
| `tipografia/` | Solo la familia final: `fuentes/` con las 16 fuentes (OTF y TTF), `web/` con los 8 WOFF2, `LEEME_Tipografia.md` y `Control_de_calidad/` (muestra de la familia e informes de Font Bakery). Versiones viejas, herramientas y rondas de auditoría están en el historial de git, no en las carpetas |
| `normas/` | Guía de diseño para auditar piezas (16-dic-2026) |
| `imprenta/` | Especificaciones de imprenta; `pdf/` con los 11 PDF del logo y la carta de verificación de color A4 |
| `plantillas/` | `CONTINUAR.md` para retomar las plantillas visuales y `borrador_2026-12-18/` con el borrador, scripts e imágenes |
| `referencias/` | Investigación de marca con fuentes y direcciones rechazadas |
| `FALTANTES.md` | Lo que todavía no está aquí y dónde está |

## Notas sobre los documentos
- Los documentos de `normas/`, `logo/` e `imprenta/` se copiaron tal cual del proyecto de trabajo. Las rutas que mencionan (`~/Prenzao_Bold_Kit/...`) son del PC de Jostin, no de este repo.
- Los SVG del logo usan el trazado exacto de P1 (`viewBox` 2993,03 × 2877,75 con zona de respeto). La forma sola sin fondo es ese mismo trazado, sin la zona de respeto.
- Lo que falta está en `FALTANTES.md`.

## Cómo usar este repo si eres una IA
1. Lee este README, luego `normas/Guia_Diseno_Prenzao_2026-12-16.md` como lista de chequeo.
2. Usa solo la paleta de `color/` y el logo de `logo/`.
3. Para texto, usa la familia Prenzao de `tipografia/fuentes/` (Bold, Regular, Condensed y Sans, todas aprobadas). Nunca la reemplaces con otra fuente.
4. Marca cada cifra como medida, estimada o supuesta. No digas "cumple" sin haberlo medido.
5. Entrega borradores con lo que decidiste y por qué, para que Jostin los audite.
