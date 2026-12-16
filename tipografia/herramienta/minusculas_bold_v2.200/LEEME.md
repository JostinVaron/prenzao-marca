# Minúsculas de Prenzao Bold v2.200 (16-dic-2026)

Las 27 minúsculas (a–z y ñ) que Jostin aprobó en las rondas 1 a 6 del Sistema C, trabajadas con otra IA, entraron a `tipografia/fuentes/Prenzao-Bold.otf` y `.ttf` como versión 2.200.

## Qué hay aquí
- `fuente_flotante_kit.json`: los contornos con coordenadas decimales tal como los entregó la otra IA (sin la fuente embebida). Es la fuente exacta: el OTF redondea a enteros.
- `integrar.py`: cómo se hizo la v2.200 a partir del OTF del kit y del TTF v2.100.
- `acentos.py`: rehace á é í ó ú ü y ı como copia exacta de la base aprobada más una marca (`kit` o `mayus`), centrada sobre la tinta de la base y con el pie en y 536.
- `hoja_acentos.py`: la hoja de comparación de acentos.

## Comprobado por código el 16-dic-2026
- Mismos 136 glifos, mismo orden y mismo cmap que la v2.100.
- Todo glifo fuera de a–z, ñ y los 6 acentuados es idéntico en contorno y avance a la v2.100, en OTF y TTF.
- La tabla de auditoría del kit coincide con el OTF en todas las letras: contornos, nodos, 0 rectas, avance, márgenes y alturas.
- d = espejo horizontal de b; u = n girada 180°; ñ = n más la virgulilla de la Ñ.
- p y q: el contorno exterior es el espejo de b (diferencia máxima 1 u por redondeo); la contraforma en gota no se voltea, conserva la punta hacia arriba.
- La conversión a TTF (cu2qu, error 1 u) reproduce exactamente los glifos que ya estaban en el TTF v2.100.

- Los acentuados del kit **no** estaban armados sobre las bases aprobadas: su a, e, o, u e ı eran otras (avance y contraforma distintos; contraforma 128 × 181 en vez de 116 × 164). Se rehicieron con `acentos.py` como copia exacta de la base aprobada más la marca del kit. La ı sin punto pasó de la v2.100 al asta de la i aprobada.

## Pendiente y para auditar
- Tilde y diéresis de minúscula: Jostin eligió la opción B el 16-dic (copias de Á y Ü). Ver `tipografia/auditoria/propuestas/acentos_bold.md`.
- Kerning con minúsculas: se quitó (3407 pares, incluida la ı). Hay que proponer uno nuevo.
- j tiene margen izquierdo −28: puede chocar con la letra anterior.
- Los contornos enteros del OTF dejan saltos de curvatura (G2) de hasta 5,1 × 10⁻³ en la e, por encima de la norma de 0,001 × 10⁻³; los decimales del JSON cumplen. La bajada de las descendentes queda en −239 en vez de −238,67.
- Rebase óptico: c e o s llevan −8 abajo y +8 arriba; b d p q no lo llevan en la panza (b toca −4, p y q tocan 465).
- Kerning de minúsculas: propuesta en `tipografia/auditoria/propuestas/kerning_bold.md`, pendiente de Jostin.
