# Prenzao Regular v3.401: propuesta sobre la v3.400 aprobada

Estado: **propuesta para auditar**. La Regular oficial (`tipografia/fuentes/Prenzao-Regular.otf`, v2.100) no se tocó.
Base: la v3.400 de la otra IA (54 letras aprobadas por Jostin en 4 paquetes) y la Bold oficial v2.201.

## 1. Lo que encontró la auditoría de la v3.400

| Hallazgo | Detalle (medido por código el 17-dic-2026) |
|---|---|
| Se hizo sobre la Bold vieja | Los avances y formas salen de la Bold **v2.200**, no de la oficial v2.201. Entre las dos solo cambiaron v, x, z, e (minúsculas). Por eso v y x se veían claras. |
| Cifras, signos y tildes eran de la Bold | 0–9, puntuación, símbolos y las mayúsculas con tilde del OTF eran glifos de la Bold sin adelgazar: en texto salían negros (se ve en el pliego). |
| Espaciado provisional | Cada letra centrada en su avance (margen izquierdo = derecho, avance = Bold − 46/−44). |
| Kerning viejo | 8.793 pares heredados que no corresponden a estas formas. |
| Nombres | Decía Version 2.100 y peso 700 (Bold). |
| Nodos | Los contornos salen de un ajuste B-spline: nodos repartidos que no caen en extremos ni guías (choca con la regla de nodos). Curvatura continua (G2) sí es exacta. |
| Alturas | Algunas letras quedaban a 0.1–0.2 u de su guía (H: −3.86 a 699.86). |

## 2. Lo que hace la v3.401

1. **v, x, z** rehechas desde la Bold oficial v2.201 con el mismo método de la otra IA, ajustando cuánto se adelgaza para que su gris iguale al de la n (v 33.5/15.5, x 36/15.5, z ver punto 3).
2. **66 cifras y signos** derivados de la Bold v2.201 con el mismo adelgazamiento elíptico. El grosor de cada pieza es proporcional a su trazo en la Bold (0.178 × trazo, tope 40.5/20 como las mayúsculas). Los puntos (de ! ? . : ; etc.) usan la regla del punto de la i de la v3.400 (22/12 y achatado a 134 u de alto).
3. **Gris parejo en texto**: Z, Y, s, z se rehicieron con el adelgazamiento que pone su gris en la mediana de su caja (Z 53/26.2, Y 32.5/16, s 45.5/18.8, z 44/19.5). Medida: tinta / avance, relativa a la Bold.
4. **Tildes** (tilde B, aprobada por Jostin el 17-dic): la gota pequeña de la Regular entera, copia exacta 136 × 188 sin escalar, como en la Bold. La aguda es esa gota girada 146° (el mismo giro de la Bold); la grave es su reflejo. Diéresis: dos gotas derechas a 161 u entre centros. Mayúsculas: base de la tilde 34 u sobre el techo (734), como en la Bold. Minúsculas: base en 536.33, como en la Bold. Centradas sobre la letra. Lo más alto de la fuente queda en 922 (Ü), dentro del ascendente de 960. El kerning de los pares con tilde se rehízo: cambian 12 pares, todos se abren 5 a 10 u (Tí −50→−45, rí −10→0, íi 0→+10…); distancia mínima de tinta entre letras 40 u.
5. **Alturas exactas** en las guías (letras y cifras) y **nodos en todos los extremos** horizontales y verticales (la silueta no cambia: se parten los tramos en el punto exacto). Sin tramos menores de 3 u.
6. **Espaciado** con el ritmo de la Bold: cada blanco visible de la Bold + 21 u (21 u es lo que la H de la v3.400 ya tenía de más frente a la H Bold). Reglas de familia: b=d=p=q en la panza, mismos palos, u = n girada, W = M girada, simétricas iguales a los dos lados. Espacio: 199 u (misma proporción con la n que en la Bold).
7. **Kerning**: 1.275 pares = el kerning aprobado de la Bold + lo que cambia por el peso (método IBO medido en las dos fuentes). Mayúscula+mayúscula 420, mayúscula+minúscula 463, minúscula+minúscula 318, con punto/coma 74. Tope −150..+50, nunca menos de 30 u de tinta a tinta. Solo 3 pares tocan el tope.
8. **Nombres**: Prenzao Regular, Version 3.401 propuesta, peso 400.
9. **Panzas de B, P y R** (decisión de Jostin, 17-dic: adelgazar solo las panzas). En la v3.400 el hueco de las tres es una copia exacta de la gota pequeña (136 × 188): P y R derecha con el origen en la guía 465.33, B dos veces girada 102° y 78°. Para no romper la regla de copias, el hueco sigue siendo una sola gota para las tres, ahora `gota_panza_regular` = la gota pequeña ×1.15 (156.4 × 216.2, misma construcción de 6 nodos), con el mismo giro y la misma altura. La pared izquierda del hueco queda donde termina el asta: P 158 u y R 167 u (su propio asta debajo de la panza; antes la panza les engordaba el asta a 171 y 181) y B igual que antes (138). El contorno de afuera no cambia.
   - Gris en texto frente a la mediana: B 1.104 → 1.048, P 1.097 → 1.060, R 1.097 → 1.071 (E ya estaba en 1.041). R conserva más porque la pierna no se tocó.
   - Trazos de la panza (u): B barras 141/152/141 → 130/132/130, curva derecha 131/147 → 104/119; P barras 128/135 → 114/121, curva 121 → 112; R barras 126/139 → 112/125.
   - Con ×1.20 el gris baja más, pero la cintura de B queda en 94 u, más fina que cualquier curva de la fuente; por eso se dejó ×1.15.
   - El kerning no cambia (depende del contorno de afuera). Hoja: `panzas_BPR_antes_ahora.png`.

## 3. Control de calidad

- Esquinas (G1 > 0.5°): 0. Saltos de curvatura (G2 > 5 %): 0.
- Copias: u = n girada 0.0 %, W = M girada 0.0 %, d = b reflejada 0.0 %. p y q difieren 4.7 % de b reflejada porque su hueco es la gota derecha (regla de la v3.400, no error).
- Nodos: 5.890 en total; 1.908 en extremo o guía y 3.982 intermedios del ajuste B-spline.
- FontBakery (universal) OTF y TTF: sin fallas; 1 aviso de cantidad de contornos (diseño de gotas) y 1 de anchos de signos matemáticos.

## 3b. Corrección del 17-dic (noche): huecos rellenos

La v3.401 que subí antes tenía un error mío al compilar: en 22 glifos (O, D, Q, 0, 4, %, °, a, b, d, g, o, p, q, @ y sus tildes) el hueco giraba en el mismo sentido que el contorno de afuera. Mis pliegos no lo mostraban, pero en Android, navegadores y apps que pintan con la regla non-zero esos huecos salían negros (lo detectó el informe de la otra IA del 17-dic). Ahora el compilador orienta cada contorno según su anidamiento (exterior antihorario en OTF, horario en TTF; huecos al revés). Verificado: 0 glifos mal en OTF y TTF, y render con FreeType con los huecos abiertos. Formas, márgenes y kerning no cambian.

## 4. Decisiones que quedan para Jostin

1. ~~**B, P, R** salen ~10 % más oscuras~~ Resuelto el 17-dic: Jostin eligió adelgazar solo las panzas (punto 2.9). Jostin aprobó la gota de la panza ×1.15 el 17-dic.
2. **Nodos intermedios**: limpiarlos (dejar solo extremos y guías) cambia la silueta hasta ~1 u y rompe parte de la G2. Opciones: dejarlos, o limpiarlos.
3. ~~**Tildes**~~ Resuelto el 17-dic: **Jostin eligió B (gota entera)**; ver punto 2.4. Hoja `tildes_A_B.png`. A (actual) = gota pequeña reducida a 134 u de alto (rompe «nada se escala»), diéresis 132 u entre centros. B = gota pequeña entera, copia exacta 136 × 188 (como en la Bold, donde la tilde es la gota pequeña entera), puesta igual que en la Bold: 34 u sobre el techo en mayúscula y base en 536.33 en minúscula; diéresis 161 u entre centros (mismo hueco relativo que la Bold). Con B hay que rehacer el kerning de los pares con tilde.
   - Nota: la tilde suelta `acute` de la Bold es una forma vieja (área 44.301 contra 18.397 de la tilde de Á); falla heredada.
4. **Espaciado de minúsculas**: +21 u como las mayúsculas (propuesto) o +14 u (lo que tenía la n de la v3.400, un poco más apretado). Hoja: `espaciado_minusculas_A_B.png` (A = +21, n con 55 u por lado; B = +14, n con 48/49 u). **Jostin eligió A (+21 u) el 17-dic.**
5. Fallas heredadas de la **Bold**: el ¢ tiene restos de una unión (huecos de área cero) y se ve como mancha; el # también es mancha; el guion tiene 130 u de margen por lado. La Regular los hereda.

## 5. Cómo se reconstruye

Scripts en `tipografia/herramienta/regular_v3401/` (`todo.sh` corre todo). Rutas de trabajo en /tmp; el kit de la otra IA se leyó como datos (sus scripts no se ejecutaron: se reimplementó el método).
