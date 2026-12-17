# Propuesta para auditar · pulido de las minúsculas de Prenzao Bold (16-dic-2026)

**Aprobada por Jostin el 17-dic-2026.** Ya está en la fuente oficial: `tipografia/fuentes/Prenzao-Bold.otf` y `.ttf` v2.201 (la v2.200 quedó en `tipografia/historico/fuentes_v2.200/`). Los archivos `Prenzao-Bold_pulido_propuesta.*` de esta carpeta se dejan solo como registro.
Reemplaza la propuesta anterior de kerning (`kerning_bold.md`), que ya no vale.

- Hoja antes/después: `tipografia/especimenes/auditoria/pulido_bold_antes_despues.png`
- Hoja de kerning (3 tamaños): `tipografia/especimenes/auditoria/pulido_bold_kerning.png`
- Fuente para probar: `Prenzao-Bold_pulido_propuesta.otf` y `.ttf` (versión 2.201, marcada "propuesta, sin aprobar")
- Todos los pares: `pulido_kerning_pares.tsv` · cambios de margen: `pulido_espaciado.json`
- Código y registro: `tipografia/herramienta/pulido_bold/` (`pulir.py` → `pulir.log`, `kerning.py`, `palabras.py`)

Las mayúsculas, cifras y signos quedan idénticos (comprobado glifo por glifo en OTF y TTF) y sus 5386 pares de kerning no se tocan.

## 1. Forma: qué cambia en cada letra y por qué
Todas las letras quedan con curvatura continua (G2) en todas las uniones: error máximo 3·10⁻¹³ (la virgulilla de la ñ es la de la Ñ, sin tocar).
La contraforma gota (116×164) no se toca en ninguna letra.

| Letra | Cambio | Por qué |
|---|---|---|
| v | Muesca más angosta, con la punta en la guía 230.67 (49 % de profundidad, como la V). Brazos de 149 a ~195 u. | Pesaba menos que n y o; ahora iguala el gris y copia la proporción de la V. |
| x | Muescas más cerradas (arriba 326, abajo 135.33, lados en x 140 / 436). Brazos de 139 a 162 u. | Mismo problema de peso; queda en la proporción X/H de la mayúscula (0.72). Simetría doble exacta. |
| z | Esquinas internas 22 u hacia afuera: diagonal de 148 a 166 u. Giro de 180° exacto (antes torcida 1.06 u). | Peso y simetría. |
| e | Ojo más bajo y algo más chico: trazo de arriba 107 → 121 u, barra 93 → 99 u. Dos nodos llevados a las guías 230.67 y 348. | La e se veía más clara que o y c. A 24 px el ojo sigue abierto (ver hoja de kerning). |
| c, s, w, n | Simetría exacta (antes fallaban entre 0.015 y 0.135 u); c y s con tangente exacta en 1 nodo. | Regla Apple: las mitades deben ser copia exacta. |
| u | = n girada 180°, exacta. | Hereda la n corregida. |
| b, h | Nodo (308, 468) llevado a la x 465.33 (se mueve 1.1–1.3 u). | Nodos solo en extremos o guías. |
| d, p, q | = b en espejo / espejo vertical / giro 180°, exactos; gota propia intacta. | Heredan la b corregida. |
| f | 1 nodo a la guía 230.67 y 2 tangentes exactas H/V. | Nodos sobre guías. |
| g | 1 tangente exacta (nodo de abajo). | Ídem. |
| j | Nodo del gancho a −12 (sobreimpresión). | Ídem. |
| k | 2 nodos a la guía 348. | Ídem. |
| r | 1 nodo a la guía 230.67. | Ídem. |
| a, i, l, m, o, t, y, ñ | Sin cambio de forma. | Ya cumplían. |

Ningún ajuste fino mueve el contorno más de 1.5 u. Quedan nodos sueltos donde no hay guía cerca (inflexiones en c, s, w, y, t, l, k, g, a y la z); moverlos cambiaría la forma más de 1.5 u, así que se dejan.

Sobreimpresiones revisadas: b/d/p/q terminan en −4 y a/g en 465.33 porque el extremo cae sobre el asta, igual que los pies de la n. Correcto, sin cambio.

**Para que lo decidas tú:** la z minúscula se lee algo parecida a una "I" (la diagonal es casi vertical). No lo cambié porque es una decisión de forma.

## 2. Espaciado (márgenes)
Criterio: la misma ley que ya siguen las mayúsculas. Para cada lado se mide el blanco medio visible (S) y qué tan hondo es ese blanco.
En las 26 mayúsculas se cumple S/S_H = 0.900 + 0.00675·hondo (R² 0.78). A las minúsculas se les aplica esa ley, escalada para que la n quede igual.
Solo se movió un lado si la diferencia era de 4 u o más. Las letras simétricas reciben el mismo cambio a ambos lados, y las piezas compartidas el mismo valor (panza de b = d = p = q; entrada de a = g).

Cambios (izq, der): a −12/0 · b 0/−11 · d −11/0 · e 0/−7 · f −6/−16 · g −12/0 · h 0/−10 · **j −51/0** · k 0/−12 · l 0/−14 · o −6/−6 · p 0/−11 · q −11/0 · r 0/−6 · s −6/−6 · t −6/0 · v −4/−4 · **w +15/+15** · x −4/−4 · **y +15/+5** · z −18/−18.
La j se corre a la izquierda para que su asta quede espaciada como la i; el gancho cuelga bajo la letra anterior, como en cualquier fuente.
Tras el ajuste, todos los lados quedan a menos de 3 u de la ley.

## 3. Kerning: método de auditoría (IBO, índice de blanco óptico)
1. **Blanco de un par:** fila por fila en la banda de la x, distancia real entre las dos letras. No cuenta más de (acercamiento mínimo del par + 2 × 70 u); el blanco más hondo que eso (el de adentro de una c) el ojo no lo lee como espacio entre letras.
2. **Techo:** lo que una letra tiene por encima de la x (barra de T, brazos de V e Y, gancho de f) hace sombra. El blanco debajo cuenta la mitad.
3. **Meta del par:** el blanco de su par de referencia (nn, no, on, oo; con mayúscula Hn, Ho, On, Oo), más lo que cada lado pide según la ley del punto 2.
4. **Kerning:** lo que hay que mover para llegar a la meta, redondeado a 5. Se descartan los menores de 10 u.
5. **Topes:** −150 / +50, y nunca menos de 30 u de tinta a tinta en toda la altura, acentos incluidos (oo, el par más justo sin kerning, tiene 39 u).
6. **Rango aceptado:** blanco del par entre 92 % y 108 % de su meta.

Se revisaron 2178 pares: mayúscula o minúscula (con acentuadas y Ñ) seguida de minúscula (con acentuadas y ñ). Quedan **803 pares** con kerning, de −75 (Lv) a +80 (qj).

| Grupo | Pares | Fuera de rango antes | Fuera después | Desvío medio antes → después |
|---|---|---|---|---|
| minúscula + minúscula | 1089 | 301 | 22 | 5.9 % → 2.5 % |
| mayúscula + minúscula | 1089 | 497 | 174 | 13.2 % → 6.0 % |

**Qué quedó fuera de rango y por qué** (lista completa en el TSV, columna nota):
- **165 pares limitados por choque:** acercarlos más haría que se toquen (menos de 30 u).
  - La mayoría son mayúsculas con brazo o pie bajo, que tocan primero: F, L, P, Z (Fa, Lo, Pa, Za…).
  - También T e Y con letras altas (Th, Tl, Yb) y 22 pares con acento (Tó, Zó…).
  - Entre minúsculas: diagonales contra diagonales (vz, sv, xv…), que quedan un poco abiertas a propósito.
  - gj, jj y qj llevan +65 a +80 para que el gancho de la j no choque; casi no salen en español.
- **31 pares con corrección menor de 10 u** (Ob, Hl, Ua…): diferencias que el ojo no nota, sin kerning a propósito.

**Prueba con palabras del menú** (25 palabras, desvío medio de cada par respecto a su meta):
7.4 % → **2.4 %**. Regularidad dentro de cada palabra (CV): 8.5 % → 2.8 %.
Ejemplos: Tunal 15.8 → 2.2 %, mazorca 12.3 → 1.6 %, costilla 9.8 → 1.1 %, Prenzao 18.1 → 6.6 % (P r queda limitado por choque).

## 4. Pendiente de tu decisión
1. Aprobar o no el pulido (forma + espaciado + kerning) para pasarlo a la fuente oficial.
2. La z que se lee como "I".
3. Observación aparte: el kerning viejo de mayúsculas lo hizo el algoritmo anterior y con este método sale irregular (por ejemplo L T −85). No lo toqué; se puede revisar después con el mismo método.
