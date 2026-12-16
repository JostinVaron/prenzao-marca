# Paquete de imprenta Prenzao · 2026-12-11

Estado: **listo, sin certificar**. Archivos en el PC de Jostin: `~/Prenzao_Bold_Kit/entrega_final/03_Imprenta/` (empezar por `LEEME_IMPRENTA.md`). Cifras CONFIRMADAS por código el 2026-12-11.

## Qué archivo mandar
| Trabajo | Archivo |
|---|---|
| Logo en una tinta naranja | `PDF_1_tinta/Prenzao_Logo_1tinta_PANTONE_166C_naranja.pdf` |
| Logo en una tinta espresso | `PDF_1_tinta/Prenzao_Logo_1tinta_PANTONE_412C_espresso.pdf` |
| Logo negro | `PDF_1_tinta/Prenzao_Logo_1tinta_NEGRO_K100.pdf` |
| Lámina a color con tintas planas Pantone (color exacto de marca) | `PDF_PANTONE_tintas_planas/` (4 combinaciones) |
| Lámina a color en CMYK de proceso | `PDF_CMYK_proceso/` (4 combinaciones) |
| No sé qué receta me conviene | `Color/Prenzao_Carta_de_verificacion_de_color_A4.pdf`, impresa en el papel real |

Combinaciones: 1 crema sobre naranja, 2 crema sobre espresso, 3 espresso sobre dorado, 4 naranja sobre crema. Lámina de corte de 240×220 mm con sangrado de 3 mm y marcas de corte. Hoja de una tinta: logo de 200 mm de ancho más 10 mm de margen por lado.

## Qué se verificó (por código)
Preflight 12/12 OK: PDF 1.6; TrimBox y BleedBox coherentes; OutputIntent FOGRA39 con perfil incrustado; Info y XMP PDF/X-4; sin RGB ni gris de dispositivo; sin imágenes ni transparencias; fuentes incrustadas (la carta) o sin texto (logos); TAC máximo de 240 % en los logos (266 % solo en la carta); qpdf sin errores; poppler lo reconoce como PDF/X-4; Ghostscript separa las placas esperadas (en los PDF de una tinta Pantone, solo esa placa lleva tinta).

## Color: receta CMYK frente al HEX (ΔE2000 simulada con FOGRA39)
| Color | Pantone | HEX | Receta CMYK | ΔE receta vs HEX | CMYK al convertir el HEX | ΔE convertido vs HEX |
|---|---|---|---|---|---|---|
| Naranja Brasa | 166 C | #E35205 | C0 M76 Y100 K0 | 2.1 | C0 M75 Y96 K6 | 1.5 |
| Dorado Plancha | 130 C | #F2A900 | C0 M32 Y100 K0 | 4.1 | C2 M36 Y95 K4 | 0.8 |
| Espresso Tostado | 412 C | #382F2D | C45 M55 Y55 K85 | 3.7 | C68 M69 Y65 K64 (TAC 266 %) | 0.2 |
| Crema Ajo | 7506 C | #EFDBB2 | C0 M7 Y26 K0 | 4.5 | C9 M14 Y35 K0 | 0.6 |
| Verde Cilantro (acento) | 348 C | #00843D | C96 M0 Y100 K12 | 5.8 | C84 M7 Y93 K24 | 0.3 |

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
