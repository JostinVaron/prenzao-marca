# Prenzao Bold · Reglas de construcción de las mayúsculas

Resumen para que otra IA (o una persona) construya o revise mayúsculas de Prenzao Bold con el mismo método. **No agrega reglas nuevas:** cada dato lleva su archivo y línea de origen. Si dos fuentes chocan, se dice.

**Fuentes** (todas en el Ubuntu de Termux, `~/Prenzao_Bold_Kit/`):
- `NORMAS` = `NORMAS_Prenzao_Bold.md` v0.13. Es idéntico byte a byte a `tipografia/NORMAS_Prenzao_Bold_v0.13.md` de este repo, así que las líneas valen en los dos. Es la fuente de verdad (NORMAS:3: «si algo de v0.11 choca con esta versión, gana esta»).
- `MOLDES` = `herramienta/sistemaC/sistemaC_moldes.json` (coordenadas exactas).
- `LIB` = `herramienta/sistemaC/gota_lib.py`, `build_hoe2.py`, `refine.py`, `audit_hoe.py` (constructor y auditor).
- `MASTERS` = `herramienta/masters.json`: es del sistema viejo, y de él solo siguen valiendo las guías (NORMAS:21).
- VectorCraft: `Prenzao_Bold_Kit_grilla.vectorcraft`. Mesa `00_MOLDES`, capas «02 Guías» y «03 Moldes», objetos «Gota v4 (molde oficial)», «Gota grande v4 (molde oficial)», «I, guia», «LATERAL». La mesa de trabajo es la 29, «EXPERIMENTOS Y BOCETOS», capa 06 Trabajo (NORMAS:11).

Convención: en la fuente, y crece hacia arriba. En el arte de VectorCraft, y crece hacia abajo (`Y_fuente = 1169.333 − Y_svg`, NORMAS:46).

---

## 1. Métrica y grilla
| Dato | Valor | Origen |
|---|---|---|
| UPM | 1000 (1 pt = 1 u) | NORMAS:30 |
| Caja de mayúscula | 704 u = 3 tercios | NORMAS:30 |
| Tercio **G** | 234.6667 | NORMAS:30 |
| Celda **C** | 704/66 = 10.6667 (22 celdas por tercio) | NORMAS:30 |
| Altura de mayúscula en la fuente final | 700; ascendente 960, descendente −240, espacio 210 | NORMAS:246 |

Guías (NORMAS:32-41; las mismas en MASTERS `guias`):

| Guía | Y fuente | Celdas desde PISO |
|---|---|---|
| TECHO | 700 | 66 |
| AZUL SUP | 529.33 (= TERCIO 2 + 64) | 50 |
| TERCIO 2 | 465.33 | 44 |
| CENTRO | 348 | 33 |
| TERCIO 1 | 230.67 | 22 |
| AZUL INF | 166.67 | 16 |
| LÍNEA BASE | 0 | — |
| PISO | −4 | 0 |

- Techo exacto 700, piso exacto −4 (NORMAS:53).
- Medias alturas de tercio, válidas como nodos de transición: 113.33, 348 (= CENTRO) y 582.67 (NORMAS:52).
- **Banda E** (solo N, Ñ, M y W): guías extra en TECHO+277.33 y TECHO+426.67, una banda de 149.33 de alto (NORMAS:198-199).

## 2. Normas que no se rompen (NORMAS §3, líneas 49-56)
1. **Regla Apple:** una pieza repetida es copia exacta del molde (≤ 0.01 u). Solo se traslada, se refleja o se gira 90°/180°. **Nada se escala** (NORMAS:50). Ver las excepciones en §7.
2. **G2 en todas las uniones:** el salto de curvatura no pasa de 0.001 ×10⁻³ (1/u) y la tangente es continua. Sin esquinas, sin puntas filosas, sin ángulos de 90° (NORMAS:51).
3. **Nodos** solo en extremos (tangente H/V exacta), en guías o en el nodo de transición a media altura de un tercio (NORMAS:52).
4. Techo y piso exactos (NORMAS:53).
5. **Curvatura sin altibajos** en cada tramo redondo (unimodal): nada de «pezones» ni bajones antes de una punta (NORMAS:54).
6. **Contraformas = gota en negativo**, para que la letra se vea rellena y «gordita» (NORMAS:55).
7. **Personalidad:** mantener la «ola» de la familia vieja (la E con brazos ondulados) con el rigor del sistema C. «No descartes, adapta» (NORMAS:56).
8. **La gota es GUÍA, no calcomanía:** guía la curvatura y la forma del hueco, pero no se pega literal. Que G2 pase por código no basta: hay que mirar que no se lea como esquina (NORMAS:131, por el rechazo de la Z v0.3).
9. **Mismo peso visual en todas las letras**, haciendo valer los huecos de gota (NORMAS:135). Desde el 2026-12-10 11:22 el orden es: primero el peso igual, después la gota (NORMAS:178). Referencias de grosor: mediana de la H 228 y de la O 236 (NORMAS:179); trazo mediano de la Bold v1.300, 206 u (NORMAS:242).

## 3. Piezas (moldes)
### 3.1 La I: letra base
- **Asta = 1 celda mayor = 22 subceldas = 234.67 de ancho** (NORMAS:59). La I mide 234.67 (NORMAS:60).
- Receta de la I v0.4: 4 esquinas LAT más una «campana» con cintura en CENTRO, 8 nodos. Aprobada (NORMAS:63, 87).
- La I presta piezas a otras letras: el asta y las esquinas a la H (NORMAS:88); la mitad izquierda exacta a la P (NORMAS:91); los remates a la L (NORMAS:160); el extremo de la I acostado (LAT girada) y su entalle de 19.14 al brazo de la Z v0.4 (NORMAS:132).
- ⚠️ En MASTERS la I mide 436 (`glifos.I.ancho`) y lleva una ESQUINA de 190×160: es el sistema viejo y quedó obsoleto (NORMAS:3).

### 3.2 Esquina LAT
- Es la esquina superior derecha de un asta, en coordenadas de arte: `(1184,469.333) C (1159.298,469.333) (1066.667,469.333) (1066.667,568.14)`. Mide 117.33 × 98.8, con curvatura 0 sobre el techo (NORMAS:79; MOLDES:71 `LAT_sistemaC_arte`).
- Las 4 esquinas de cada asta son esta misma pieza reflejada (NORMAS:79).

### 3.3 Gota grande (gota v4): molde oficial
| Dato | Valor | Origen |
|---|---|---|
| Caja | 128 × 234.67 (un tercio exacto) | NORMAS:67; MOLDES:4-5 |
| Radio de la base | 64 (igual a la gota redonda de la O) | NORMAS:67; MOLDES:6 |
| Radio de la punta | 32 (la mitad de la base) | NORMAS:67; MOLDES:7 |
| Nodos | 6: base, S izq./der. (±64, 64), M (±60.111, 117.333) de transición a media altura, punta | NORMAS:68 |
| Lado derecho (local, y arriba) | arco `[(0,0),(35.3472,0),(64,28.6528),(64,64)]` · s1 `(64,64)(64,75.779528)(60.817908,110.071057)(60.111146,117.33335)` · s2 `(60.111146,117.33335)(50.150025,219.688341)(17.875635,234.6667)(0,234.6667)`. El izquierdo es su reflejo en x=0 | MOLDES `gota_v4.lado_derecho` |
| Calidad | curvatura unimodal que sube hasta la punta; salto G2 de 3.6×10⁻⁷ en los 6 nodos | NORMAS:70 |

- Se usa entera (O) o solo su base más s1 (H, E): sigue siendo la misma pieza (NORMAS:71).
- Va en los huecos grandes: el hueco de la O (NORMAS:75), los canales de la E v0.7 (NORMAS:100) y el rincón de la P, como gota grande acostada (NORMAS:101).
- La recalcula `gv4b.py` (mínimos cuadrados con curvatura unimodal) y la guarda en `gota_v4b.npy`; las constantes están en `gota_lib.py` (NORMAS:272-273).

### 3.4 Gota pequeña
| Dato | Valor | Origen |
|---|---|---|
| Caja | 128 × 181.33 (17 celdas): la gota v4 con el alto escalado 17/22, de CENTRO a AZUL SUP | NORMAS:74; MOLDES:1283-1287 |
| Uso | huecos medianos de P, R y A; ranuras de la H (v0.7); cintura de la R, acostada | NORMAS:75, 101 |
| Nodos M | a 438.67 de altura, fuera de guía: excepción aceptada a la norma 3 | NORMAS:76 |

- ⚠️ Escalar 17/22 choca con «nada se escala». Jostin la definió el 2026-12-10 como molde propio, así que cuenta como una pieza nueva, no como una copia escalada (NORMAS:73-74).

### 3.5 Conector (no es una pieza: se calcula)
- Es un cúbico que une dos piezas con G2: los largos de manija se resuelven para igualar curvaturas en los dos extremos (`single()` en `build_hoe2.py`) (NORMAS:82).
- Si no sale limpio (lazo, o manija más larga que la distancia), **no se fuerza**: se cambia el punto de unión o se usa un nodo de transición (NORMAS:82).

## 4. Anchos
| Letra o grupo | Ancho | Origen |
|---|---|---|
| I | 234.67 | NORMAS:60 |
| Estándar, 0.85 de la altura: H N U O A D C G K R V X Q | 597.33 | NORMAS:60 |
| Medio, ≈ 0.73: B P E F L S T Y Z J | ≈ 513 (la panza de la P mide 512) | NORMAS:60, 91 |
| Hueco de la H | 12 subceldas = 128 = ancho de la gota | NORMAS:61 |
| A v1 | 581.33 | NORMAS:151 |
| Anchos finales tras igualar pesos (v2/v2.1) | N 640 · M y W 749.33 · Z 645.33 | NORMAS:182, 187, 205 |
| Avances de la fuente v1.100 | M y W 814, N 705, Z 670, B 611, H 662, O 636 | NORMAS:192 |

⚠️ **Choque, ya resuelto por fecha:** la regla «ninguna letra más ancha que la O (597.33), M y W incluidas» (NORMAS:111, 2026-12-09) la reemplazó la regla del 2026-12-10 11:22: «se permite pasar el ancho de la O cuando haga falta (M, W, N, Z)» (NORMAS:178). Gana la más nueva.

## 5. Cómo se arma cada mayúscula aprobada
Estado: las piezas exactas aprobadas son **E, H, I, O, P, R y Z v0.4** (NORMAS:160). La N oficial es la N nueva del logo B, en la fuente desde la v1.300 (NORMAS:236-237).

- **I:** LAT ×4 más campana, 8 nodos (NORMAS:87).
- **H (v0.5, después v0.7):**
  - Astas de la I.
  - Contraformas arriba y abajo: base de la gota (arco + s1), con su base en TERCIO 2 / TERCIO 1.
  - Hombro interior corrido **D = C/2 = 5.333** hacia adentro (MOLDES:92 `D_hombro_H`) y conector LAT→M.
  - Simetría exacta, 28 nodos (NORMAS:88).
  - En la v0.7 las ranuras son la gota pequeña y el hombro D = 8 (NORMAS:101).
- **O (v0.5):**
  - Exterior de 4 nodos: cuarto cúbico con manijas de 217.92 / 253.55, G2 por simetría.
  - Hueco: gota v4 entera con la base en TERCIO 1 (NORMAS:89). Ancho 597.33, paredes de 234.67 (NORMAS:62).
- **E (v0.7, APROBADA: «ya se siente de la familia», NORMAS:106):**
  - Asta y LAT a la izquierda, con la ola de la familia vieja (NORMAS:90).
  - En la v0.7, los remates son la esquina LAT a **1.1875** (alto 234.67): una sola pared repetida 4 veces en espejo. Los canales son la gota grande (NORMAS:100).
- **P (v0.5, después v0.7):**
  - Mitad izquierda exacta de la I, más una panza de 512 de ancho hasta TERCIO 1, más la gota v4 entera con la base en CENTRO, más una cintura en y=161.67 (`build_p.py`) (NORMAS:91).
  - En la v0.7 el rincón es la gota grande acostada (NORMAS:101).
  - En la v2, la gota pequeña sube 26.67 para igualar paredes (NORMAS:189).
- **R:** es la panza de la P con los pies de la H (NORMAS:92).
  - v0.6: curvas de la panza de la P corridas 85.33; la cintura en TERCIO 1 entra 59 u; ancho 597.33; hueco de gota pequeña.
  - v0.7: cintura = gota pequeña acostada (NORMAS:101).
  - v0.8: la panza que Jostin ajustó a ojo, llevada a G2 y a techo exacto; la de la P no se tocó (NORMAS:107).
  - v2: la gota sube 26.67 (NORMAS:189).
- **Z (v0.4, OK «de momento», NORMAS:134):**
  - 18 nodos.
  - Remate libre del brazo = extremo de la I acostado (LAT girada), con el entalle de la I (19.14).
  - Fondo del hueco = cuarto de círculo r64.
  - Solo 2 nodos fuera de extremo o guía (NORMAS:132).
  - La versión con gota completa a los dos lados se leía como «2» (NORMAS:117).
  - En la v2, las mitades se separan 48, para un ancho de 645.33 (NORMAS:187).
- **N (oficial = N del logo B):**
  - Huecos en cuña inclinada 55°, pegados al asta (derecha arriba, izquierda abajo), con punta r 34.
  - La banda entre huecos es la banda E (149.33), inclinada.
  - Los huecos no entran en 277.33–426.67 (el más hondo llega a 261.6) (NORMAS:229).
  - Distancia de Hausdorff entre la N de la fuente y la del logo: 0,0000 u (NORMAS:237).
  - Regla de fondo: la N lleva diagonal, como la Z (NORMAS:140). Debe pesar igual que las demás (NORMAS:135).
- **M y W (alfabeto v2.1, falta aprobación):**
  - M: la cuna central cierra en 277.33 y el remate de las ranuras se traslada para que tope en 426.67 (NORMAS:203).
  - W = M girada 180° (NORMAS:204).
- **A, B, U, V y el resto:** son propuestas del alfabeto v1/v2 que faltan por aprobar (NORMAS:157, 161, 182-190). No son reglas.

Para una letra nueva (NORMAS:281):
1. Copia `build_hoe2.py` como plantilla.
2. Arma la letra con `place(gota, cx, base_y, rot 0/90/180)`, las piezas y `single()`.
3. Pasa `refine()` si hay tramos heredados.
4. Audita (`audit_hoe.py`).
5. Convierte con `tod.py` y dibuja.

`refine.py` lleva a H/V exacta las tangentes que estén a menos de 6° y resuelve manijas para G2 (NORMAS:277).

## 6. Auditoría y tolerancias (NORMAS §7, líneas 257-267)
- Se corre con `cd herramienta/sistemaC && ../../.venv/bin/python audit_hoe.py`.
- Revisa, por contorno:
  - huecos entre tramos;
  - salto G2 máximo: **límite 0.001 ×10⁻³**;
  - ángulo máximo: **límite 0.01°**;
  - nodos fuera de norma.
- Además verifica que las piezas compartidas sean copias exactas (≤ 0.01 u).
- Resultado del 2026-12-09: gota v4 0.0000004; O 0.0000004; H 0.0002; E 0.000000002. Todas con 0° y 0 nodos fuera de norma.
- Nunca se dice «cumple» sin haber corrido la auditoría (NORMAS:13).
- ⚠️ Hay excepciones medidas y aceptadas:
  - P (15.3) y R (11.8) ×10⁻³ en el alfabeto v1, por ajustes a mano de Jostin (NORMAS:164).
  - El SVG exportado redondea y marca 0.006 (NORMAS:155).

## 7. Excepciones aprobadas y choques con las normas
| Excepción | Choca con | Estado | Origen |
|---|---|---|---|
| E: remates = esquina LAT ×**1.1875** (alto 234.67) | Regla Apple, «nada se escala» | Va con la E v0.7, que está APROBADA. NORMAS no la anota como excepción explícita a la norma 1 | NORMAS:100, 106 |
| Gota pequeña = gota v4 escalada 17/22 en y | «Nada se escala» | Molde definido por Jostin | NORMAS:73-74 |
| Nodos M de la gota pequeña en 438.67 (no es guía) | Norma 3 | Aceptada | NORMAS:76 |
| Nodos donde se corta la gota exacta o en su M | Norma 3 | Excepción de la v0.7 | NORMAS:102 |
| Z: ranuras **inclinadas** (no son giro de 90°/180° de la gota) y nodos de transición fuera de guía | Regla Apple y norma 3 | Pendiente en la v0.2/v0.3. La v0.4 sustituye la gota inclinada por un cuarto de círculo r64 y deja solo 2 nodos fuera de guía; está OK «de momento» | NORMAS:123, 128, 132, 134 |
| N: esquinas angostas = LAT ×0.70 | Regla Apple | La v0.3 que la usaba fue RECHAZADA (NORMAS:139). La N del alfabeto v1 usa una esquina angosta nueva (G2, radio mínimo 34), porque la terminal de ~169 u no admite la LAT completa | NORMAS:136, 163 |
| N, Ñ, M, W: banda E (277.33–426.67) | (regla nueva, no choca) | Vigente | NORMAS:198 |

## 8. Lo que no se debe repetir (aprendido de los rechazos)
- La punta de la gota no se ve en la H ni en la E: un asta convexa contra una gota cóncava exige 3 inflexiones. La solución aprobada es unir en el nodo M y correr el hombro 5.333 (NORMAS:96).
- Z v0.3: picos de casi 90° y demasiados nodos (NORMAS:131).
- N v0.1 (853 de ancho), v0.3 (ranuras verticales, masas abultadas) y v0.4 («picos, rectas») (NORMAS:112, 140, 148).
- B con dos gotas verticales («huevos»), B con la gota pequeña a tamaño completo (adelgaza), N con diagonal exagerada, M/W rectas (NORMAS:191).

## 9. Pendiente (no decidir por Jostin)
- Puntas derechas de la E: ¿pasarlas a LAT? Relleno de la I a Espresso (NORMAS:312-313).
- A: ¿hueco angosto como en el boceto (96×213.33) o gota pequeña? (NORMAS:154, 314).
- Pesos medidos sin tocar: brazos de E/F (el más delgado, 112), G (112), cola de la Q (121), diagonales de Y/X/S (138–147) (NORMAS:209).
- Micro-segmentos de 0.106 u en la P y la R de la fuente (NORMAS:218).
- Aprobar Regular y Sans a ojo; minúsculas; licencia (NORMAS:255, 316; ver FALTANTES.md).
- **Riesgo:** la mesa 32 de VectorCraft conserva la N **vieja**. La fuente oficial sale de `herramienta/familia_v1300/R7.pkl`, así que no hay que regenerarla desde la mesa (NORMAS:248).
