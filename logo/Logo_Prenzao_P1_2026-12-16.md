# Logo Prenzao P1 (pan espejo) · vigente desde el 16-dic-2026

Jostin aprobó P1 el 16-dic-2026 y reemplaza al logo B v3 del 11-dic. Solo cambia el pan de abajo: ahora mide 352 u de alto, igual que el pan de arriba (espejo). Letras, aire entre letras y combinaciones de color siguen igual. Las demás reglas de construcción están en `Logo_Prenzao_v3_2026-12-11.md`; donde ese documento dé medidas del bloque o del pan de abajo, valen las de aquí.

## Medidas
- Bloque: 2523,69 × 2408,42 u (antes 2291,09 u de alto).
- Con zona de respeto (234,67 u por lado): 2993,03 × 2877,75 u.
- Tamaños mínimos: sin cambio (13,9 mm de ancho en offset y digital; 22,2 mm en serigrafía, vinilo y bordado).

## Archivos (colores calibrados del 18-dic-2026, ver `color/paleta.json`)
- `Prenzao_Logo_1..4_*.svg`: las 4 combinaciones con zona de respeto.
- `Prenzao_Logo_forma_sin_fondo.svg` y `maestros/*.svg`: la forma sola.
- `maestros/*.png`: 2000 × 2000 px, logo de 1522 px de ancho centrado.
- `fabricacion/*.dxf`: corte a 1000 × 954,32 mm, 13 contornos cerrados.
- `../imprenta/pdf/`: láminas de color de 240 × 230 mm con sangrado de 3 mm y PDF de una tinta de 220 × 210,87 mm.

## Verificado por código el 18-dic-2026
- Los PDF se rehicieron sobre las plantillas calibradas: conservan las tintas del 18-dic (por ejemplo, naranja `0 .75 1 .05 k`) y cambian el trazado y la caja de corte por los de P1.
- Los DXF se desvían del SVG de P1 0,0001 mm (splines) y 0,0043 mm (polilíneas).

## Pendiente
- `maestros/Prenzao_Logo_lamina_de_construccion.png` y `fabricacion/Prenzao_Logo_aviso3D_1000x40mm.stl` siguen siendo del logo v3. Hay que rehacerlos con P1.
- La carta de verificación de color A4 no cambia, porque no lleva el logo.
