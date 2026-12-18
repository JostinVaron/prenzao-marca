# Paquete de imprenta Prenzao · 2026-12-11

Estado: **listo, sin certificar**. Colores actualizados el 2026-12-18 con la paleta calibrada (ver `color/Estudio_color_2026-12-18.md`): los PDF de `imprenta/pdf/` ya usan los Pantone y recetas nuevos. La copia de `~/Prenzao_Bold_Kit/entrega_final/03_Imprenta/` en el PC de Jostin quedó con los colores viejos: usar la de este repositorio. Cifras CONFIRMADAS por código el 2026-12-18.

## Qué archivo mandar
| Trabajo | Archivo |
|---|---|
| Logo en una tinta naranja | `PDF_1_tinta/Prenzao_Logo_1tinta_PANTONE_166C_naranja.pdf` |
| Logo en una tinta espresso | `PDF_1_tinta/Prenzao_Logo_1tinta_PANTONE_Black4C_espresso.pdf` |
| Logo negro | `PDF_1_tinta/Prenzao_Logo_1tinta_NEGRO_K100.pdf` |
| Lámina a color con tintas planas Pantone (color exacto de marca) | `PDF_PANTONE_tintas_planas/` (4 combinaciones) |
| Lámina a color en CMYK de proceso | `PDF_CMYK_proceso/` (4 combinaciones) |
| No sé qué receta me conviene | `Color/Prenzao_Carta_de_verificacion_de_color_A4.pdf`, impresa en el papel real |

Combinaciones: 1 crema sobre naranja, 2 crema sobre espresso, 3 espresso sobre dorado, 4 naranja sobre crema. Lámina de corte de 240×220 mm con sangrado de 3 mm y marcas de corte. Hoja de una tinta: logo de 200 mm de ancho más 10 mm de margen por lado.

## Qué se verificó (por código)
Preflight 12/12 OK: PDF 1.6; TrimBox y BleedBox coherentes; OutputIntent FOGRA39 con perfil incrustado; Info y XMP PDF/X-4; sin RGB ni gris de dispositivo; sin imágenes ni transparencias; fuentes incrustadas (la carta) o sin texto (logos); TAC máximo de 260 % (espresso en CMYK); los PDF se regeneraron el 2026-12-18 cambiando solo colores y metadatos, sin repetir el preflight completo; qpdf sin errores; poppler lo reconoce como PDF/X-4; Ghostscript separa las placas esperadas (en los PDF de una tinta Pantone, solo esa placa lleva tinta).

## Color: receta CMYK frente al Pantone (ΔE2000 simulada con FOGRA39) · 2026-12-18
| Color | Pantone C / U | HEX (pantalla) | Receta CMYK | ΔE receta vs Pantone C | ΔE Pantone U vs C |
|---|---|---|---|---|---|
| Naranja Brasa | 166 C / 166 U | #E65404 | C0 M75 Y100 K5 | 2.3 (el 166 C queda fuera de FOGRA39; lo mejor posible es 2.2) | 6.9 |
| Dorado Plancha | 2007 C / 2007 U | #E1A526 | C5 M35 Y95 K10 | 0.6 | 5.6 |
| Espresso Tostado | Black 4 C / Black 4 U | #30261D | C30 M60 Y75 K95 (TAC 260 %); texto pequeño en K100 (ΔE 7.5) | 1.1 | 19.3 (en papel sin estucar sale bastante más claro; ningún U se acerca) |
| Crema Ajo | 7506 C / 7506 U | #EFDBB4 (fondo en pantalla #F7F0E2) | C5 M13 Y35 K0 | 1.4 | 2.4 |
| Verde Cilantro (acento) | 349 C / 349 U | #006939 | C90 M10 Y95 K45 | 0.8 | 9.5 |

Las recetas se calcularon desde el Lab del Pantone C (biblioteca Pantone+ Solid Coated V3), no desde el HEX. Son para papel estucado (FOGRA39); en papel sin estucar la referencia es el Pantone U.

Lectura: ΔE ≤ 2 casi no se distingue; de 2 a 5 se nota al comparar lado a lado; sobre 5 se nota a simple vista. Para el color exacto de marca se usa la tinta plana Pantone. Tamaño mínimo del logo y zona de respeto: ver `Logo_Prenzao_v3_2026-12-11.md`.

## Límites
- **No están certificados PDF/X-4**: sin Acrobat Preflight ni PitStop.
- El perfil FOGRA39L incrustado viene del paquete `colorprofiles` de CTAN; **no es el archivo oficial del ECI** (se reemplaza sin tocar el diseño).
- Sin prueba en prensa: el color solo lo certifica una prueba de contrato (proof).
- Los HEX «CP» (vista previa del CMYK) del documento Handoff difieren de esta simulación en ΔE 3.2 a 4.3; no se sabe cómo se calcularon. Manda la prueba impresa.

## Qué decirle a la imprenta
> Archivos en PDF/X-4 (vectoriales, sin texto ni imágenes), perfil de salida FOGRA39 incrustado, sangrado 3 mm donde corresponde. Imprimir al 100 %, sin escalar. Por favor: (1) confirmen con qué perfil trabajan (FOGRA39, FOGRA51 o GRACoL); (2) impriman la carta de verificación de color en el papel real; (3) envíen prueba de contrato (proof) antes del tiraje.

## Pendiente de Jostin
Llevar la carta de verificación a la imprenta y pedir prueba de contrato antes del primer tiraje.
