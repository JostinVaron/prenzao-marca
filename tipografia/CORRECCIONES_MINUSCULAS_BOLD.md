# Correcciones a las minúsculas Bold · para la IA que dibuja Regular y Sans (17-dic-2026)

Este documento es para la IA que dibujó las minúsculas de Prenzao Bold (kit `minusculas_bold_v2.200`).
Claude las revisó y las pulió. Abajo está **qué falló, cuánto y la regla que sale de cada falla**.
Aplica esas reglas desde el principio en las minúsculas de **Regular** y **Sans**.

El pulido fue aprobado por Jostin el 17-dic-2026: la referencia oficial ya es `tipografia/fuentes/Prenzao-Bold.otf` **v2.201**. Toma las medidas de ahí, no del kit v2.200.

Estado: el pulido es una propuesta que Jostin todavía no ha aprobado. Él decide todo.
Antes de entregar, lee también `NORMAS_Prenzao_Bold_v0.13.md`, `REGLAS_CONSTRUCCION_MAYUSCULAS.md` y `BRIEF_TIPOGRAFIA.md`.

Referencias:
- Detalle letra por letra: `auditoria/propuestas/pulido_bold.md`
- Antes y después: `especimenes/auditoria/pulido_bold_antes_despues.png`
- Código que mide todo lo de abajo: `herramienta/pulido_bold/`

---

## 1. Lo que estaba bien (mantenlo)
- Las 27 letras tenían continuidad G2 en todas las uniones.
- La contraforma **gota minúscula 116 × 164** estaba bien puesta en a, b, d, g, o, p, q. No se tocó.
- Las sobreimpresiones estaban bien: o, c, e, s en 473.33 / −12. b, d, p, q terminan en −4 y a, g en 465.33 porque el extremo cae sobre el asta, igual que el pie de la n.
- d, p y q ya eran copias de b, y u de n (solo les faltaba exactitud, ver punto 3).

## 2. Peso visual desigual (la falla más grande)
Medido con el grosor del esqueleto del trazo (mediana), comparado con n y o (≈ 160–200 u en Bold):

| Letra | Kit | Pulida | Qué se hizo |
|---|---|---|---|
| v | brazos 149 | ~195 | Muesca más angosta. La punta interna pasó a la guía **230.67** (49 % de profundidad, igual que la V mayúscula). Nodos internos sobre **348**. |
| x | brazos 139 | 162 | Muescas más cerradas: arriba 326, abajo 135.33, laterales en x 140 / 436. Proporción X/H de la mayúscula = **0.72**. |
| z | diagonal 148 | 166 | Esquinas internas 22 u hacia afuera. |
| e | trazo de arriba 107, barra 93 | 121 y 99 | Ojo más bajo y menos alto (72 → 52). Sigue abierto a 24 px. |

**Regla:** las diagonales (v, w, x, y, z) se ven más claras que las astas rectas con el mismo número, así que necesitan más grosor que una curva.
- Compara cada letra con la **mayúscula equivalente** (V, X, Z), con la misma proporción.
- Antes de entregar, mide el grosor de cada letra. Ninguna puede quedar más de 10 % por debajo de n/o.
- Muesca de v, w e y: la punta va en una guía (230.67), no donde caiga.

## 3. Simetrías y copias no exactas
| Letra | Error del kit | Regla incumplida |
|---|---|---|
| z | giro de 180° desviado **1.06 u** | copia exacta ≤ 0.01 u |
| n, u | mitades desiguales 0.135 u | ídem |
| x | 0.038 u | ídem |
| c | 0.026 u | ídem |
| v | 0.024 u | ídem |
| s | 0.018 u | ídem |
| w | 0.015 u | ídem |

**Regla (Apple):** una letra simétrica se construye dibujando **una mitad** y reflejándola o girándola por código. No se dibuja dos veces a mano.
- Los nodos que caen sobre el eje van **exactamente en el eje**, con manijas espejo.
- La c tenía nodos en 230.67 con el eje real en 230.665. Esa diferencia de 0.005 basta para romper la simetría. Usa el mismo número en todo.
- Tolerancia: **≤ 0.01 u** en nodos y manijas.

## 4. Nodos fuera de regla
Regla: nodos **solo en extremos horizontales/verticales o sobre guías**.
Guías: 700, 529.33, 473.33, 465.33, 348, 230.67, 166.67, 0, −4, −12, −238.67.

Se movieron a su guía (ninguno más de 1.5 u):
- b y h: (308, 468) → 465.33
- e: (506, 196) → 230.67 y (308, 351.5) → 348
- f: (296, 214) → 230.67
- j: (100, −20) → −12
- k: (318, 326) y (572, 382) → 348
- r: (268, 224) → 230.67

Tangente casi horizontal o vertical (a menos de 6°) que se dejó exacta: f (298, 512) y (86, 256); g (332, −6); c (562, 354) y (562, 107.3); s (329, 297.3) y (235, 164).

**Regla:**
- Si una tangente está a menos de 6° de la horizontal o la vertical, déjala en 0° o 90° exactos.
- Si un nodo está a menos de 2 u de una guía, ponlo sobre la guía.
- Sin nodos de más: un nodo que no esté en un extremo ni en una guía tiene que justificarse.
- Quedaron sueltos solo en inflexiones donde no había guía cerca: c, s, w, y, t, l, k, g, a, z.

## 5. Espaciado (márgenes)
El kit traía márgenes sin un criterio común. Se fijaron con la **ley que ya siguen las mayúsculas aprobadas**:
- Blanco visible de un lado ÷ blanco de la H = **0.900 + 0.00675 × hondura** (R² 0.78 sobre las 26 mayúsculas).
- La hondura mide cuánto se mete el blanco más allá del punto más cercano, con un límite de 70 u (15 % de la x).
- Se escala para que la **n** no cambie.

Lo que más se movió (izq / der, en u): j −51 / 0 · z −18 / −18 · f −6 / −16 · w +15 / +15 · y +15 / +5 · l 0 / −14 · k 0 / −12. Las panzas de b, d, p, q y la entrada de a y g, −11 a −12.

**Reglas:**
1. Letras simétricas = mismo margen a los dos lados.
2. Piezas compartidas = mismo margen (la panza de b = d = p = q).
3. La j se espacia por su asta, como la i. El gancho cuelga a la izquierda.
4. w e y estaban apretadas. Las diagonales piden **más** margen, no menos.

## 6. Kerning (lo hace Claude, no lo dibujes)
Método IBO, índice de blanco óptico (`herramienta/pulido_bold/kerning.py`):
- Se mide el blanco entre cada par fila por fila en la banda de la x.
- El blanco debajo de un techo (barra de T, gancho de f) cuenta la mitad.
- La meta de cada par sale de nn / no / oo y de la ley del punto 5.
- Kerning redondeado a 5. Se descartan los menores de 10. Nunca menos de 30 u de tinta a tinta.
- Bold: 803 pares. En palabras del menú, el desvío medio bajó de 7.4 % a 2.4 %.

Pide solo que las formas faciliten esto:
- Brazos y ganchos que sobresalen poco (f, r, t, j).
- Diagonales que no choquen punta con punta (v, x, z).

## 7. Lista de control antes de entregar Regular o Sans
Entrega cada estilo en el mismo formato del kit: JSON con coordenadas flotantes y OTF.

- [ ] G2 en todas las uniones (error de curvatura < 1e-6).
- [ ] Copias y simetrías exactas ≤ 0.01 u, hechas por código.
- [ ] Nodos solo en extremos H/V o en guías. Lista de los que no, con el motivo.
- [ ] Gota minúscula intacta: escalada solo si NORMAS lo dice para ese estilo. Si dudas, pregunta a Jostin.
- [ ] Grosor de cada letra a ±10 % de n/o en ese estilo. Diagonales comparadas con su mayúscula.
- [ ] Muescas y uniones internas en guías (348, 230.67).
- [ ] Sobreimpresiones: curvas en 473.33 / −12; los terminales de asta, igual que la n.
- [ ] Márgenes: simétricas iguales, piezas compartidas iguales, j por su asta.
- [ ] Sin tocar mayúsculas, cifras ni signos.
- [ ] Tabla de medidas por letra (avance, márgenes, grosor), sin "a ojo".

Para el carácter de cada estilo (Regular con asta de 150, Sans monolínea de 84 con x 500) manda `BRIEF_TIPOGRAFIA.md`. Este documento solo dice cómo no repetir las fallas del Bold.
