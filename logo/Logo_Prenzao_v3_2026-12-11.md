# Logo Prenzao v3 · 2026-12-11

Estado: **FINAL (opción B), decidido por Jostin el 2026-12-11.** La opción A queda archivada. Esta versión reemplaza a la v2. Todas las cifras están CONFIRMADAS por código el 2026-12-11. Las unidades son las de la fuente Prenzao (1000 u por em); con el logo B a 1 m de ancho, 1 u = 0.396 mm. La N del logo es también la N oficial de la fuente v1.300 (diferencia de 0.0000 u).

## Qué cambió frente a la v2
| Tema | v2 | v3 |
|---|---|---|
| Z | Diagonal mediana 228 con hombro de unos 300 arriba; se veía gorda arriba y flaca al final | Sale de la Z de la fuente (esquinas, ondas y muescas exactas). La diagonal es G2 y tiene grosor uniforme: 205–225, mediana 217.6 |
| Pan de abajo | Domo de 352, espejo del pan de arriba | Es el brazo inferior de la Z, de 234.67 (el mismo grosor del brazo de la fuente), plano, sin ondas |
| N | Se leía H («PREHZAO») | Huecos en cuña inclinada 55°, pegados a cada asta. Respeta la regla banda E: los huecos no entran entre 277.33 y 426.67 |
| Espaciado | Óptico, distinto por fila (PREN 110–125 frente a ZAO' 167) | B: todas las parejas a 90.89 exactos |

## Opciones
| | B (recomendada) | A (boceto de Jostin) |
|---|---|---|
| Fin del brazo de arriba de la Z | Borde del hueco de la R (x 955.62) | Fin de la pata izquierda de la R (x 813.62) |
| Proporción de la Z frente a la de la fuente | La misma (1.48× de ancho, 1.47× de alto) | 14 % más angosta |
| Aire entre letras | 90.89 en las 6 parejas | 77 en PREN y 124 en ZAO' |
| Bloque | 2523.69 × 2291.09 | 2482.36 × 2291.09 |

## Reglas de construcción (B)
- Aire vertical: 98.81 (alto de la esquina LAT) entre el pan de arriba y PREN, entre las dos filas, entre ZAO' y el pan de abajo, y de las letras a los panes.
- Aire horizontal: 90.89 de separación mínima en P-R, R-E, E-N, Z-A, A-O y O-gota. Sale de alinear la Z con el hueco de la R; las dos filas quedan justificadas al mismo ancho.
- Alturas: pan de arriba 352 (media mayúscula), filas de 704, pan de abajo 234.67 (HB, 2/3 del de arriba).
- Zona de respeto: 234.67 alrededor del bloque.

## Auditoría (B)
- Cruces: 0. Saltos de curvatura de 0.0985×10⁻³ como máximo y de ángulo de 0.093° como máximo; los dos vienen de la R y la P de la fuente.
- 160 nodos, 112 de ellos en extremos horizontales o verticales.
- Radio cóncavo mínimo: 29.4 u, en la N (11.6 mm a 1 m). Separación mínima: 90.89 u (36 mm a 1 m).
- 9 piezas sin solapes; la tinta ocupa el 63.7 % del bloque.
- STL de prueba de 1000×40 mm: las 9 piezas son estancas.
- El SVG reabierto se desvía de las formas 0.0004 u como máximo.

## Archivos (PC: `~/Prenzao_Bold_Kit/entrega_final/`)
- `02_Logo/`: SVG maestros en naranja y espresso, 4 combinaciones de color en SVG y PNG, lámina con las 4 versiones y lámina de construcción.
- `03_Imprenta/`: 11 PDF de logo listos para imprenta (3 de una tinta, 4 en CMYK de proceso y 4 con tintas planas Pantone) y la carta de verificación de color A4: 12 PDF en total, todos con preflight por código OK. Ver `Imprenta_Prenzao_2026-12-11.md`. Reemplazan a los 3 PDF anteriores.
- `02_Logo/Fabricacion/`: DXF de 1000 mm (polilíneas y splines exactas), STL de 1000×40 mm e informe del STL.
- Las láminas de comparación v2/A/B y N antes/ahora ya no hacen falta y se archivaron.
- `02_Logo/_archivo_alternativa_A/`: la opción A, archivada. Scripts en `~/Prenzao_Bold_Kit/herramienta/logo_v3/`; exportaciones viejas en `_obsoleto/logo_v3_exportes/`.
- En VectorCraft: mesa 35 (B) y mesa 36 (A).

## Tamaño mínimo (separación mínima medida 90.88 u = 3.6 % del ancho)
| Ancho del logo | Separación más fina | Uso |
|---|---|---|
| 8.3 mm | 0.30 mm | mínimo absoluto en offset fino (no recomendado) |
| 13.9 mm | 0.50 mm | mínimo recomendado en offset y digital |
| 22.2 mm | 0.80 mm | mínimo recomendado en serigrafía, vinilo y bordado |
| 27.8 mm | 1.00 mm | cómodo en cualquier proceso |

La separación de 90.88 u es CONFIRMADA (medida por código en el paquete de imprenta; el diseño fija las parejas en 90.89 u, diferencia de 0.01 u); los umbrales de 0.30 a 1.00 mm son reglas prácticas de la industria (ESTIMADA): confirmar con la imprenta. Zona de respeto: 9.3 % del ancho del logo.

## Decisiones y pendientes
1. HECHO (2026-12-11): Jostin eligió B.
2. HECHO (2026-12-11): la N nueva pasó a la fuente v1.300; la N del logo y la de la fuente son idénticas.
3. PENDIENTE: certificar PDF/X-4 con Acrobat Preflight o PitStop y pedir prueba de contrato (proof) a la imprenta. Hoy hay preflight por código 12/12 OK, sin certificar.
