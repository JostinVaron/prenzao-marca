# Prenzao Bold · Normas de construcción y kit v0.13 (SISTEMA C + GOTA v4 · FAMILIA v1.300)
2026-12-09 (actualizado 2026-12-11: §6r y §11) · Jostin · cifras CONFIRMADAS por código en esta fecha salvo que se diga otra cosa.
Respaldo de v0.12: `respaldos/NORMAS_antes_familia_v1300_2026-12-11.md`. Respaldo de la versión anterior: `vistas/NORMAS_v0.11_respaldo.md`. **Si algo de v0.11 choca con esta versión, gana esta.** Las secciones 4 y 5 de v0.11 (átomos ESQUINA 190×160, gota 128×193, anchos 436/764/968) quedaron OBSOLETAS: eran el sistema viejo.

---
## 0. LEE ESTO PRIMERO (para cualquier modelo que siga el trabajo)
- Jostin no es técnico, habla colombiano informal, tutéalo. Nada de relleno: cifras, tablas, imagen del resultado. Él teme gastar tokens: sé eficiente.
- **Cero alucinación**: cada cifra con CONFIRMADA (medida por código hoy) / ESTIMADA / SUPUESTO + fecha. Cálculos SIEMPRE con código, nunca de memoria.
- **No decidas por él** lo que esté en "Pendientes". Propón y pregunta UNA cosa al final.
- **Paleta oficial** obligatoria en toda vista previa (nunca rojo ni colores ajenos): ver §9.
- Trabaja en vivo en su VectorCraft (MCP `vectorcraft`) en la mesa **EXPERIMENTOS Y BOCETOS** (índice 29), capa **06 Trabajo** (id 685). No borres lo suyo: oculta (`object.setProps {"ids":[...],"visible":false}`).
- Al terminar cada paso: `render_preview` (artboard 29), auditoría con código, reporte corto, recordarle **Ctrl+S**.
- Nunca digas "cumple" sin haber corrido la auditoría (§7).

## 1. Contenido del kit (`~/Prenzao_Bold_Kit/`)
| Archivo | Para qué |
|---|---|
| `Prenzao_Bold_Kit_grilla.vectorcraft` | **Archivo vivo** (el que está abierto en VectorCraft). Mesa 29 = EXPERIMENTOS |
| `Prenzao_Bold_Kit.vectorcraft` | Kit original (sistema viejo) |
| `prenzao` | `auditar`, `ajustar`, `fuente`, `especimen`, `plantilla`, `grilla` (escrito para el sistema viejo; el auditor nuevo es §7) |
| `herramienta/masters.json` | Medidas del sistema viejo (guías siguen valiendo) |
| `herramienta/sistemaC/` | **Sistema C**: scripts y moldes exactos (ver §8) |
| `.venv/bin/python` | Python del kit: fontTools, numpy, **scipy** (instalado 2026-12-09) |
| `entrega_final/` | **Entrega final 2026-12-11**: `00_LEEME.md`, `01_Tipografia/`, `02_Logo/`, `03_Imprenta/`, `04_Documentos/`, `99_Fuente_tecnica/`, `SHA256SUMS.txt` (ver §6r) |
| `fuente/` | Familia v1.300 instalada: Bold, Regular y Sans (OTF y TTF) + espécimen + ficha técnica |
| `herramienta/familia_v1300/`, `herramienta/imprenta/`, `herramienta/logo_v3/` | Scripts y datos para regenerar fuentes, PDF de imprenta y logo (ver `herramienta/LEEME_Fuente_tecnica.md`) |
| `_obsoleto/` | Lo reemplazado: fuentes v1.000–v1.200, logo v1, logo v2 y exportaciones de logo v3. Se movió, no se borró; Jostin decide cuándo eliminarlo |

## 2. Medidas y grilla (vigentes)
UPM 1000 · 1 pt = 1 u. Caja 704 u = 3 tercios de **G = 234.6667**. Celda **C = 704/66 = 10.6667** (22 celdas por tercio).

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

Grilla de VectorCraft guardada en el documento: cada 234.6667, 22 subdivisiones. Mesas de 7 tercios de alto, PISO a 5 tercios del borde superior.

**Coordenadas en la mesa EXPERIMENTOS** (arte = y hacia abajo):
- Export SVG de la mesa (viewBox de la mesa): `Y_fuente = 1169.333 − Y_svg`. Techo = 469.333, piso = 1173.333.
- Documento: `X_doc = X_svg`, `Y_doc = Y_svg + 11264`. Para `draw_path` usa coordenadas de documento.

## 3. Normas (no se rompen)
1. **Regla Apple**: pieza repetida = copia exacta del molde (≤ 0.01 u), solo traslado, reflejo o giro 90°/180°. Nada se escala.
2. **G2 en todas las uniones**: salto de curvatura ≤ 0.001 ×10⁻³ (1/u) y tangente continua. Sin esquinas, sin puntas filosas, sin ángulos de 90°.
3. **Nodos** solo en: extremos (tangente H/V exacta), guías, o **nodo de transición a media altura de un tercio** (APROBADO 2026-12-09: "dejémoslo perfecto"). Media altura de tercio en fuente: 113.33, 348 (=CENTRO), 582.67.
4. Techo exacto 700, piso exacto −4.
5. **Curvatura sin altibajos** en cada tramo redondo (unimodal): nada de "pezones" ni bajones antes de una punta.
6. **Contraformas = gota** (concepto de Jostin): los huecos se dibujan con la gota en negativo para que la letra se vea rellena y gordita.
7. Personalidad: mantener la **ola** de la familia vieja (E con brazos ondulados, imagen PRENZAO que a Jostin le gusta) con el rigor del sistema C. "No descartes, adapta".

## 4. Sistema C (proporciones)
- **Asta = 1 celda mayor**: ancho 22 subceldas = **234.67**.
- Anchos de tinta: I = 234.67 · **estándar 0.85 de la altura = 597.33** (H N U O A D C G K R V X Q) · **medio ≈ 0.73 ≈ 513** (B P E F L S T Y Z J) · M/W más anchas (por definir).
- Hueco de la H = 12 subceldas = **128 = ancho de la gota**.
- O: 597.33 de ancho, paredes de 234.67 alrededor, hueco = gota v4 en la franja amarilla (TERCIO 1 → TERCIO 2).
- Costado de asta "campana": esquina **LAT** + campana con cintura en CENTRO (ver piezas en `sistemaC_moldes.json` y en la I v0.4).

## 5. Piezas (moldes exactos en `herramienta/sistemaC/sistemaC_moldes.json`)
### 5.1 Gota v4 — MOLDE OFICIAL
- Caja **128 × 234.67** (un tercio exacto). Base radio **64** (idéntica a la gota redonda de la O). Punta redonda radio **32** (= la mitad de la base).
- 6 nodos: base, S izquierda/derecha (64, 64) [en la H cae sobre AZUL SUP], **M (±60.111, 117.333) transición a media altura** (en la O cae en CENTRO), punta.
- Lado derecho (local, y arriba): arco `[(0,0),(35.347,0),(64,28.653),(64,64)]` (manija 0.5523·r) · s1 `S→M` · s2 `M→punta`, valores exactos en el JSON. El izquierdo es su reflejo.
- Curvatura unimodal, sube hasta la punta; G2 exacto en los 6 nodos (salto 3.6×10⁻⁷).
- Se usa entera (O) o solo su base + s1 (H, E): sigue siendo la misma pieza.

### 5.1b Gota pequeña (de Jostin, 2026-12-10)
- **128 × 181.33** (17 celdas), CENTRO → AZUL SUP. Es la gota v4 con el alto a 17/22.
- Huecos medianos: P, R, A. La **gota grande** (128 × 234.67) queda para huecos grandes (O).
- Sus nodos M (altura 438.67) no caen en guía: excepción aceptada de la norma 3.

### 5.2 Esquina LAT (sistema C)
Arte, esquina superior derecha de un asta: `(1184,469.333) C (1159.298,469.333) (1066.667,469.333) (1066.667,568.14)` → 117.33 × 98.8, curvatura 0 sobre el techo. Las 4 esquinas de cada asta son esta pieza reflejada.

### 5.3 Conector (no es pieza: se calcula)
Une dos piezas con G2: un cúbico cuyos largos de manija se resuelven para igualar curvaturas en ambos extremos (función `single()` en `build_hoe2.py`). Si no tiene solución limpia (lazo, manija mayor que la distancia), **no fuerces**: cambia el punto de unión (ver H) o usa un nodo de transición.

## 6. Letras (estado 2026-12-09, mesa EXPERIMENTOS)
| Letra | id VectorCraft | Nodos | Receta | Estado |
|---|---|---|---|---|
| I v0.4 | 707 | 8 | LAT ×4 + campana; ancho 234.67 | Aprobada (falta pasar relleno a Espresso #382F2D: hoy está en #161616) |
| H v0.5 | 726 | 28 | Astas de la I. Contraformas arriba/abajo: base de la gota (arco + s1) con su base en TERCIO 2 / TERCIO 1. **Hombro interior corrido D = C/2 = 5.333 hacia adentro** (tramo recto sobre el techo + LAT trasladada) y conector LAT→M. Simetría exacta en x = 1002.667 y y = 821.333 (arte) | Le gusta a Jostin |
| O v0.5 | 725 | 10 | Exterior 4 nodos (cuarto cúbico P0→P3 con manijas 217.92 / 253.55, G2 por simetría, desvío ≤ 1.5 u vs v0.4). Hueco = gota v4 entera, base en TERCIO 1 | Le gusta |
| E v0.5 | 727 | 21 | Asta + LAT a la izquierda; ola de la familia vieja; canales con la base de la gota girada 90° (punta a la derecha), base en x = 2346.667 (borde del asta), centros y_arte 679.667 y 963.0 (simétricos en 821.333); conectores a la ola; 8 nodos heredados ladeados 2–3° pasados a extremo exacto (`refine.py`) | Le gusta. Puntas derechas de los brazos algo cuadradas: propuesta pasarlas a LAT (pendiente) |
| P v0.5 | 729 | 15 | Mitad izquierda de la I exacta + panza 512 de ancho hasta TERCIO 1 + gota v4 entera (base en CENTRO) + cintura en y=161.67 (`build_p.py`) | Auditada 2026-12-10, falta aprobación |
| R v0.6 | 745 | 25 | Curvas de la panza de la P corridas 85.33 (tramo recto arriba); pies = H; cintura en TERCIO 1 entra 59 u; ancho 597.33; hueco gota pequeña centrado sobre la ranura (`build_r2.py`). v0.5 (id 743) oculta: Jostin la rechazó (pata salida y desigual) | Falta aprobación |
| Gota v4 | 728 | 6 | — | Molde oficial (naranja) |
Ocultas (no borradas): 708–710 (H/O/E v0.4), 718–724 (gotas del boceto).

**Por qué la punta de la gota no se ve en la H ni en la E** (no repetir el intento): el asta tiene hombro convexo y la gota es concava para la tinta; con tangentes verticales en la misma x hacen falta 3 inflexiones. Solución aprobada: unir en el nodo M de la gota y correr el hombro 5.333 hacia adentro. La punta queda en la abertura.

## 6b. v0.7 (2026-12-10) · ids H 754, E 755, P 756, R 757 · `build_v07.py` · falta aprobación de Jostin
- Idea de Jostin: cada gota calza exacta; huecos centrados en TERCIO 2 / TERCIO 1; brazos de la E tipo I.
- E: remates = esquina LAT a 1.1875 (alto 234.67), una sola pared repetida 4 veces en espejo; canales = gota grande.
- H: ranuras = gota pequeña (hombro D = 8). P: rincón = gota grande acostada. R: cintura = gota pequeña acostada.
- Excepción norma 3: nodos donde se corta la gota exacta o en su M.
- Versiones anteriores ocultas en la capa, no borradas.

## 6c. 2026-12-10 (noche)
- E v0.7 APROBADA por Jostin ("ya se siente de la familia").
- R v0.8 (id 758, `build_r08.py`): panza que Jostin ajustó al ojo, llevada a G2 y techo exacto (desvío máx 2.54 u). R v0.7 oculta. La panza de la P no se tocó.
- N v0.1 (id 759, `build_n.py`) falta aprobación: ancho 853.33 (el estándar 597.33 no admite 2 ranuras), media letra + giro 180, tapa de ranura = gota cortada (16°/10°) base en AZUL INF / AZUL SUP. Alternativa probada: ancho 768 (cxb 277.33, xr 8).
- Mesa 29 ensanchada de 4267 a 5120.

## 6d. 2026-12-09 22:3x · REGLA DE JOSTIN: ninguna letra más ancha que la O (597.33), M y W incluidas
- N v0.2 (id 763, `build_n.py`) falta aprobación: 597.33; ranuras = gota pequeña exacta (arco + s1 hasta M) donde él puso sus guías (centros x0+208 y x0+389.33); giro 180; bocas -24/+18 (42 u). N v0.1 (853, id 759) RECHAZADA y oculta.
- Ocultos (no borrados): 759, guías de la N 760 y 762, R/P viejas 745, 743, 733.

## 6e. 2026-12-09 22:5x
- N v0.2: bocas se quedan en 42 u (Jostin: abrir solo si no daña la gota; abrirlas obliga a soltarla antes).
- Z v0.1 (id 764, `build_z.py`) falta aprobación: ancho 512; ranuras = gota pequeña acostada centrada en TERCIO 2 / TERCIO 1; pared del lado de la diagonal sale del arco a 24° (la otra sigue la gota hasta M); giro 180. La versión con gota completa en ambos lados se leía como "2".
- Mesa 29 ensanchada a 5600.

## 6f. 2026-12-10 · Z v0.2 (id 767) falta aprobación
- Jostin: la Z v0.1 hace disonancia con la N; quiere la de la marca vieja (ranuras inclinadas). v0.1 (764) y borrador 766 ocultos.
- Calco por código de su Z vieja: ancho 597.33 (= N/O), alto 704, giro 180, punta de ranura = círculo r64 de la gota (centro x0+240, y arte 666.67), esquinas LAT.
- EXCEPCIÓN pendiente de su OK: ranuras inclinadas (no son giro de 90° de la gota) y nodos de transición fuera de guía. Trazo guardado: herramienta/sistemaC/z2_d.txt.

## 6g. 2026-12-09 23:1x · Z v0.3 (id 768) falta aprobación
- Jostin trajo la silueta que propuso otra IA (Z con diagonal gruesa, brazos con entalle) y pidió adaptarla con las gotas inclinadas dentro.
- Ancho 597.33, alto 704, giro 180. Fondo de cada hueco = gota pequeña exacta (arco + s1 hasta M) inclinada ~19°. Remates = molde LAT + LAT reflejado. Brazos con entalle de 1 celda (10.67).
- EXCEPCIONES pendientes de su OK: gota inclinada (no 90°/180°) y nodos de transición fuera de guía. v0.1 (764), v0.2 (767) y borrador 766 ocultos. Trazo: herramienta/sistemaC/z3_d.txt.

## 6h. 2026-12-09 23:3x · Z v0.4 (id 770) falta aprobación · v0.3 RECHAZADA
- v0.3 RECHAZADA por Jostin: picos casi de 90° (cuello de gota) y exceso de nodos. REGLA: la gota es GUÍA de curvatura y forma del hueco, no se pega literal; G2 por código no basta, mirar que no se lea como esquina.
- v0.4: 18 nodos; remate libre del brazo = extremo de la I acostado (LAT girado), entalle de la I (19.14); fondo del hueco = cuarto de círculo r64; solo 2 nodos fuera de extremo/guía (inflexión del brazo derecho y su giro).

## 6i. 2026-12-09 23:4x · Z v0.4 OK "de momento" · N v0.3 (id 771) falta aprobación
- Jostin: la Z v0.4 (id 770) está bien por ahora. La N v0.2 se veía muy delgada; TODAS las letras deben parecer del mismo peso, haciendo valer los huecos de gota.
- N v0.3: 597.33; fondo de hueco = cuarto de círculo r64 (centro en CENTRO); ranuras acortadas a 416 (59% del alto); bocas 42 u; 22 nodos. Esquinas de las dos astas angostas = LAT escalado a 0.70 (EXCEPCIÓN Apple, pendiente su OK). v0.2 (763) oculta.
- Límite geométrico: con dos gotas de 128 lado a lado en 597.33, cada trazo máx. 114 u donde se cruzan (H = 229).

## 6j. 2026-12-09 · N v0.3 RECHAZADA · N v0.4 (id 772) falta aprobación
- Jostin sobre v0.3: disonancia; las ranuras verticales evocan algo cuadrado frente a la diagonal de la Z, y las masas se ven abultadas. REGLA: la N lleva diagonal, como la Z.
- v0.4: dos gotas inclinadas 34° (bulbo r64, centro a 250 u de techo/piso), giro 180° exacto, 597.33×704, esquinas LAT completas (sin escalar), 26 nodos, diagonal mínima ≈153 u (Z ≈146).
- v0.3 (771) oculta.

## 6k. 2026-12-10 · BOCETOS COMPLETOS (46) · mesa «ALFABETO v1 (bocetos)» (índice 30, base 0)
- Jostin envió 5 láminas (A–Z+Ñ, 0–9, & ! ? $ % + - . ,): «vas a pasarlos a vector craft perfeccionándolos carácter por carácter».
- Mesa nueva: celdas 704×1024, 10 columnas; origen (0, 13312); TECHO = celda+160 (fila 1: y=13472, PISO 14176). Guías puestas solo en fila 1.
- Método: calcar el boceto, justificar a guías, G2, nodos en extremos/guías, ancho ≤597.33; piezas aprobadas exactas donde el boceto coincide.
- N v0.4 (id 772) RECHAZADA («picos, rectas»); la N saldrá del boceto. N v0.5 no se subió.
- Los bocetos NO son Flame Bold (esta tiene remates; propiedad de Burger King).
### A v1 (id 781, capa 06 Trabajo) · falta aprobación
- Ancho 581.33 × 704. Pies = pie de la H copiado exacto. Esquinas de arriba nuevas (lados diagonales; la LAT no empalma).
- Lados: 3 curvas por lado, nodos en y 121.33 y 469.33, desvío ≤1 u del boceto.
- Muesca nueva «corta»: techo en AZUL INF 533.33, ancho 96–102.4, cuello en 605.19.
- Hueco gota angosta como boceto: 96×213.33, de 202.67 a 416 (barra 117.33 hasta la muesca), hombro en TERCIO2. NO es la gota pequeña (decisión pendiente).
- Auditoría: G2 ≤0.001×10⁻³ en diseño (el SVG exportado redondea y marca 0.006), radio convexo mín 76.9, sin cruces, tinta 71.5 %.

## 6l. 2026-12-10 02:36 · ALFABETO v1 COMPLETO (46) puesto en mesa 30 · falta revisión de Jostin
- Orden de Jostin: gota pequeña exacta, patas como en EXPERIMENTOS (última revisión), seguir los bocetos, rápido y sin preguntar letra por letra.
- Capa 06 Trabajo, nombres g_A…g_Z, g_N_tilde, g_0…g_9, g_ampersand, g_excl, g_interrog, g_peso, g_porciento, g_mas, g_guion, g_punto, g_coma. Ocultos (no borrados): A v1 (781), N v0.4 (772).
- Exactas aprobadas: E H I O P R y Z v0.4. L = brazo bajo y costado de la E + remates de la I. W = M girada 180°. 9 = 6 girado.
- Huecos (propuesta de Claude): A/P/R gota pequeña vertical; B 6 8 9 gota pequeña HORIZONTAL; D Q gota grande; A muesca = muesca de la H.
- V ranura recta como el boceto + base redonda. Ñ = N completa + tilde sobre TECHO. % comprimido a 597.5.
- N: esquina angosta nueva (G2, radio mín 34) arriba-der y abajo-izq (la terminal mide ~169 u: no cabe la LAT completa).
- Auditoría CONFIRMADA 2026-12-10: 46 sin cruces; G2 salto ≤0.04×10⁻³ salvo P (15.3) y R (11.8), por ajustes a mano de Jostin.
- Archivos: `vistas/alfabeto_v1.svg`; scripts y trazados en `herramienta/alfabeto_v1/` (ver LEEME.txt).
- Mañas: para meter muchas letras: SVG + `file.place {path, link:false, at:centro del arte}` + `object.ungroup`.

## 6m. 2026-12-10 03:01 · FUENTE «Prenzao Bold» v1.000 generada e instalada
- Origen: mesa 30 (46 glifos, sin cambios). Salida: `fuente/Prenzao-Bold.otf` (instalada en Linux) y `fuente/Prenzao-Bold.ttf` (celular/apps). Regenerar: `.venv/bin/python herramienta/alfabeto_v1/mkfont.py`.
- Métricas: UPM 1000, techo 700, piso -4, ascender 960 / descender -240. Familia «Prenzao», estilo Bold, diseñador Jostin. 69 glifos; las minúsculas escriben mayúsculas.
- PROVISIONAL (falta su OK): espaciado óptico automático (recto ≈33, redondo ≈19, diagonal 8-9, espacio 210), kerning automático (2321 pares), acentos = gota pequeña inclinada 34°, Ü = 2 gotas, comillas rectas = gota invertida, comillas curvas = coma subida, : ; = · desde punto/coma/guion, / \ ° desde el %, ¿ ¡ = ? ! girados 180°. Licencia: «todos los derechos reservados».
- Sin dibujar aún: ( ) # @ * € « » _ [ ].
- Linux: `/usr/local/share/fonts/prenzao/Prenzao-Bold.otf` (fc-list OK, también como dexuser).
- Celular: copia en `/sdcard/Download/Prenzao_Fuente/`. Android sin root: importar en cada app; ponerla como fuente del sistema NO recomendado (solo mayúsculas).
- Respaldos: `respaldos/Prenzao-Bold_v2026-12-09.otf`, `respaldos/Prenzao_Bold_Kit_grilla_antes_guardar_2026-12-10.vectorcraft`.

## 6n. 2026-12-10 11:42 · ALFABETO v2 «pesos igualados» (mesa «ALFABETO v2 (final)», índice 31) · fuente v1.100 instalada
- REGLA NUEVA de Jostin (11:22): primero el peso visual igual en todas, después la gota. Se permite pasar el ancho de la O cuando haga falta (M, W, N, Z). Debe cumplir parámetros de Bold oficial.
- Medición (CONFIRMADA hoy, `herramienta/alfabeto_v2/thick.py`): grosor local de trazo = 2 × distancia al borde sobre el esqueleto. Referencia H mediana 228 / O 236.
| Letra | Cambio | Grosor mediana v1 → v2 | Trazo más delgado (p5) v1 → v2 |
|---|---|---|---|
| N, Ñ | Como la referencia de Jostin: astas con remates de la H, bocas de 128 y cuñas con punta exacta de gota grande en CENTRO. Ancho 640 | 130 → 228 | 76 → 155 |
| M, W | Boceto de Jostin intacto (ranuras y cuña exactas); piernas exteriores +70 y central +16. Ancho 749; W = M girada 180° | 157 → 197 | 120 → 148 |
| B | Como su imagen: gota pequeña (forma de A/P/R) al 86 %, girada 27° (espejo abajo), puntas hacia la cintura; cintura r ≥ 32 | 172 → 203 | 104 → 124 |
| V | Remates de la U, boca 128 = gota; hueco = gota grande invertida (M en TERCIO 2, punta en CENTRO); costados convergentes | 180 → 216 | 156 → 200 |
| U | Hueco = base de la gota grande en TERCIO 1 + s1 a CENTRO (como la O); se quitó un quiebre del costado | 216 → 208 | 192 → 188 |
| Z | Mitades separadas 48 (ancho 645.33) | 208 → 214 | 137 → 173 |
| K | Muesca derecha acortada 50 | 197 → 197 | 95 → 122 |
| A, P, R | Gota pequeña trasladada hacia arriba (A 21.33, P y R 26.67) para igualar paredes | — | A 126→145, P 123→137, R 128→144 |
| C, X, G, Q | Rincones con pico suavizados (radio ≥ 24–33) | — | — |
- Descartadas por Jostin hoy: B con gotas verticales (una arriba/una abajo = «huevos»), B con gota pequeña a tamaño completo (adelgaza), N diagonal exagerada (v0.5), M/W rectas (M2–M4).
- Fuente v1.100: `fuente/Prenzao-Bold.otf/.ttf` (v1.000 en `fuente/v1.000/`). Bold oficial: usWeightClass 700, fsSelection BOLD+USE_TYPO_METRICS, macStyle bold, nombre «Prenzao» / «Bold», fontRevision 1.1, BlueValues [-12 0 700 712], StdHW 150, StdVW 230, subrayado -120/60, tachado 320/60. Avances: M y W 814, N 705, Z 670, B 611, H 662, O 636.
- Linux: instalada (fc-query: Prenzao Bold, peso 200 = Bold de fontconfig). Celular: `/sdcard/Download/Prenzao_Fuente/`.
- Respaldos: `respaldos/Prenzao_Bold_Kit_grilla_antes_v2_2026-12-10.vectorcraft`, `respaldos/NORMAS_antes_v2_2026-12-10.md`. Scripts y glifos: `herramienta/alfabeto_v2/` (R5.pkl, LEEME.txt).
- Pendiente (medido, sin tocar): E/F brazos 149 (más delgado 112), G (112, muesca del espolón r≈10 del boceto), Q cola (121), Y/X/S diagonales (138–147), puntas de ranuras de M/W r≈20 (boceto).

## 6o. 2026-12-10 12:20 · ALFABETO v2.1 «banda E» (mesa «ALFABETO v2.1 (banda E: N Ñ M W)», índice 32) · fuente v1.200 instalada
- REGLA NUEVA de Jostin (12:05, boceto en la mesa 31): en N, Ñ, M y W los huecos no cruzan la **banda del brazo medio de la E** (TECHO+277.33 a TECHO+426.67, alto 149.33). Lo de arriba termina en 277.33 y lo de abajo empieza en 426.67; la banda queda llena, como en la E.
- Guías nuevas para nodos: 277.3333 y 426.6667 (se suman a las de §2 solo para estas letras).
| Letra | Cómo quedó | Fidelidad a su boceto | Grosor medio 2·área/perímetro v2 → v2.1 (H = 216) |
|---|---|---|---|
| N, Ñ | Cuñas con punta de gota grande (t 0.45) que terminan exacto en 277.33 (arriba) y 426.67 (abajo); se quitó el quiebre y los cruces del boceto | desvío máx 10.1 (donde estaba el quiebre), p95 3.3 | 192 → 218 |
| M | Cuna central cierra en 277.33; remate de las ranuras = copia exacta del de v2 trasladado +86.57 (tope en 426.67); paredes de las ranuras ajustadas a su boceto con G2 | desvío máx 3.0, p95 1.8 | 191 → 216 |
| W | M girada 180° (misma banda: ranuras de arriba hasta 277.33, cuna de abajo desde 426.67) | — | 191 → 216 |
- Auditoría (CONFIRMADA hoy): cruces 0, salto G2 máx 0.0011 (N) y 0.0002 (M/W), ángulo 0°. Anchos sin cambio: N 640, M/W 749.33. Recta más larga de M/W 46 u (es el remate de su boceto, ya estaba).
- Su boceto (rojo y la N bloqueada) sigue intacto en la mesa 31. Mesa 32 = alfabeto completo v2.1 (46 objetos `g21_*`, capa 06 Trabajo).
- Fuente v1.200: `fuente/Prenzao-Bold.otf/.ttf` (v1.100 en `fuente/v1.100/`), fontRevision 1.2, instalada (fc-query fontversion 78643) y copiada a `/sdcard/Download/Prenzao_Fuente/`. Espécimen `fuente/especimen_v1.200.png`; prueba `fuente/prueba_instalada_v1.200.png`.
- Respaldos: `respaldos/Prenzao_Bold_Kit_grilla_antes_v21_2026-12-10_1717.vectorcraft` (hora UTC), `respaldos/Prenzao_grilla_edicion_Jostin_2026-12-10_1205.vectorcraft` (su edición sin guardar), `respaldos/NORMAS_antes_v21_2026-12-10_1717.md`. Scripts y glifos: `herramienta/alfabeto_v21/` (R6.pkl; M = `b17.py` M13(2,2); N = `b9.py` N3 con yt 277.3333, t0 0.45).
- Pendiente (medido, sin tocar): E/F brazos (más delgado 112), G (112), Q cola (121), Y/X/S diagonales (138–147).

## 6p. 2026-12-10 16:5x · LOGO v2 «revisión pro» (mesa «LOGO PRENZAO v2 (revisión pro)», índice 34) · falta aprobación de Jostin
- Jostin editó el logo v1 (mesa 33, queda INTACTA con su edición): Z más suave y gota oficial inclinada en vez de mi coma. Pidió: Z no tan gruesa, nodos limpios para imprenta y aviso 3D, y que el apóstrofo sea una **gota de salsa de ajo** con las gotas grandes de la familia, un poco más inclinada que su referencia (la de 20°).
- Diagnóstico de la Z v1 (CONFIRMADO por código): al alargar el brazo 250 u dejé la muesca en su sitio y la diagonal quedó con 330–440 u de grosor (mediana 340) frente a 228 u de la H. En su edición el brazo de arriba subió a ~338 u y el pan quedó 26 u metido respecto al borde izquierdo de la P.
- **Z v2** (`herramienta` = `logo_v2/herramienta/zbuild.py`): módulos exactos de la Z de la fuente (esquinas LAT, olas, filete de la muesca, filete de la cuña) + diagonales S con G2 exacto + pan de abajo = espejo del pan de arriba.
  Medidas con módulos: brazo alargado E = 234.67 (alto de gota grande); muesca superior corrida dn = 117.33 (ancho de esquina LAT); cuña inferior corrida dw = −58.67 (media esquina LAT). Resultado: diagonal mediana **228 u** (p5 213, p95 263) = mediana de la H.
- **Gota de salsa**: molde exacto de la gota grande (hueco de la O) ×1.5 (largo 352 = alto del pan), giro 26.565° (pendiente 1:2; su colocación fue 26.35° y ×1.56, la referencia 20°), punta abajo-izquierda, arriba a la línea de mayúsculas, derecha al ras del borde del bloque (x = 2411.333).
- Espaciado (`place.py`): huecos ópticos iguales por fila + separación mínima real ≥ 40 u (en PREN antes P–R 27.7 u; ahora ≥ 40.9). Separaciones mínimas CONFIRMADAS: P–R 40.9, R–E 74.1, E–N 45.7, Z–A 74.8, A–O 115.3, O–gota 45.4; filas y panes 98.81 (= esquina LAT).
- Limpieza: 3 nodos de menos (nodo recto en la base del pan de arriba; micro-segmentos de 0.106 u heredados en la P y la R de la fuente → **pendiente corregir en la fuente**); cierres exactos; contornos con sentido consistente (tinta +, huecos −); un solo trazo compuesto.
- Auditoría (CONFIRMADA hoy): cruces 0 en todo el logo; Z salto de curvatura máx 0.0008×10⁻³ (antes 15×10⁻³); P 0.04, R 0.10, E 0.02, O 0.02, A 0.007, gota 0.012 (×10⁻³, heredado/numérico, invisible); 157 nodos, 113 en extremos H/V; radio mínimo de hueco 32 u, de punta 44 u (a 1 m de ancho: 13.3 mm y 18.3 mm; 1 u = 0.4147 mm); bloque 2411.333 × 2408.420 (1.001), bordes izquierdo y derecho al ras en pan de arriba, P, Z+pan, N, gota.
- Archivos: `logo_v2/` (SVG maestros naranja/espresso transparentes, 4 versiones SVG+PNG, lámina de construcción, `herramienta/` con scripts y `logo_final.pkl`). Mesa 34 con el maestro naranja. Respaldos: `respaldos/Prenzao_grilla_antes_logo_v2_2026-12-10_2159.vectorcraft` (tu edición de la mesa 33, hora UTC) y `respaldos/NORMAS_antes_logo_v2_*.md`.
- Pendiente: aprobación de Jostin; PDF/X-4 de una tinta (3 mm sangrado, FOGRA39/51 o GRACoL 2013) y DXF para el aviso 3D (no hechos); corregir micro-segmento de P y R en la fuente.

## 6q. 2026-12-11 · LOGO v3 (mesas 35 «v3 B (recomendada)» y 36 «v3 A (Z a la pata de la R)») · DECIDIDO 2026-12-11: B final (ver §6r)
- Pedido de Jostin (2026-12-10 18:12, boceto azul en la mesa 34): la Z debe salir de la Z de la fuente, sin engordar ni adelgazar; la última pata hace de pan; espacios justificados con regla Apple; la N se lee como H; auditoría para imprimir en 2D y 3D.
- Diagnóstico v2 (CONFIRMADO): diagonal mediana 228 pero hombro de arriba ~300 y pan de 352; contra el pan, la diagonal se ve flaca al final.
- **Z v3** (`herramienta/logo_v3/zb4.py`): módulos exactos de la Z de la fuente (esquinas LAT, ondas del borde de arriba, filetes de las muescas) + diagonal con 2 curvas S G2 (una cúbica cada una). La posición de las muescas sale de pedir grosor uniforme = 215 (mediana del trazo de la familia: 218). **Pan de abajo = brazo inferior de la Z, alto HB 234.67** (mismo grosor del brazo de la fuente; queda 2/3 del pan de arriba, 352). Arriba plano con la muesca de la fuente + subida G2; esquina arriba-der = seg 9 exacto; esquinas de abajo HB × (HB−LAT) G2; sin ondas.
- **Opción B (recomendada)**: la Z llega al borde del hueco de la R (x 955.62). La Z queda 1.48× más ancha y 1.47× más alta que la de la fuente: **misma proporción (0.92)**. Diagonal 205–225 (mediana 217.6), con la misma «cintura» de −8 % que las astas de la familia. **Todas las parejas de letras a 90.89** (P-R, R-E, E-N, Z-A, A-O, O-gota); entre filas y panes 98.81; letras contra panes 98.81. Bloque 2523.693 × 2291.087.
- **Opción A**: la Z hasta el final de la pata izquierda de la R (x 813.62, tu boceto). PREN queda a 77 y ZAO' a 123.9: la fila 2 lleva 60 % más aire (ZAO' es más corta).
- **N del logo** (`nfix6.py`): huecos en cuña inclinada 55°, pegados al asta (derecha arriba, izquierda abajo), punta r 34; la banda entre huecos = banda E (149.33) inclinada. Los huecos siguen sin entrar en 277.33–426.67 (el más hondo llega a 261.6). Solo en el logo: **la N de la fuente no se cambió** (pendiente) → HECHO el 2026-12-11: la fuente v1.300 lleva esta misma N (§6r).
- Auditoría B (CONFIRMADA hoy, código): cruces 0; salto de curvatura máx 0.0985×10⁻³ (R, heredado); ángulo máx 0.093° (P, heredado); 160 nodos (112 en extremos H/V); radio cóncavo mínimo 29.4 u (N) = 11.6 mm a 1 m; separación mínima 90.89 u = 36.0 mm a 1 m; 9 piezas sin solapes; tinta 63.7 %; SVG ida y vuelta 0.0004 u; STL 1000×40 mm: 9 piezas estancas.
- Archivos (2026-12-11: lo final está en `entrega_final/02_Logo/`; las exportaciones viejas, en `_obsoleto/logo_v3_exportes/`; los scripts, en `herramienta/logo_v3/`; los PDF viejos de esta lista los reemplaza `entrega_final/03_Imprenta/`): `logo_v3/` (SVG maestros naranja/espresso, 4 colores SVG+PNG, PDF Pantone 166 C 1 tinta, PDF espresso CMYK, PDF crema sobre naranja con sangrado 3 mm, DXF 1000 mm en polilíneas y en splines exactas, STL 1000×40 mm, lámina de construcción, comparación, N antes/ahora, `alternativa_A/`, `herramienta/`). Respaldos: `respaldos/Prenzao_grilla_antes_logo_v3_*.vectorcraft`, `respaldos/Prenzao_grilla_edicion_Jostin_Zazul_*.vectorcraft`, `respaldos/Prenzao_grilla_recuperado_antes_logo_v3_*.vectorcraft`, `respaldos/NORMAS_antes_logo_v3_*.md`.
- Pendiente: elegir B o A; pasar la N nueva a la fuente (v1.300); preflight PDF/X-4 de la imprenta (los PDF son vectoriales con tinta directa, sin certificar X-4). → RESUELTO el 2026-12-11 en §6r, salvo la certificación PDF/X-4 (sigue sin certificar).

## 6r. 2026-12-11 · FAMILIA v1.300 (Bold + Regular + Sans) · LOGO B FINAL · PAQUETE DE IMPRENTA
- Pedido de Jostin (2026-12-11 10:14): dejar la **N nueva** (la del logo B) en el logo y en la tipografía oficial; completar la familia con Regular y Sans; dejar todo listo para imprenta; dejar los archivos finales y eliminar lo obsoleto.
- Decisiones de Jostin: **logo B final** (A archivado en `entrega_final/02_Logo/_archivo_alternativa_A/`, no borrado) y **N nueva oficial**. Interpretación mía, **falta su aprobación a ojo**: Regular = mismas formas con el trazo más fino; Sans = monolineal con terminales redondos (trazo constante 124).
- **N de la fuente = N del logo** (CONFIRMADA por código: distancia de Hausdorff 0,0000 u entre los dos contornos). Bold v1.300 contra v1.200: solo cambian `N` y `Ntilde` (el resto de glifos, las métricas y los 2315 pares de kerning son idénticos).
- **Familia v1.300** (`fuente/` y `entrega_final/01_Tipografia/`; instalada en `/usr/local/share/fonts/prenzao/` y copiada a `/sdcard/Download/Prenzao_Fuente/`):

| Estilo | Archivo | Peso | Trazo mediano (CONFIRMADA) | Pares de kerning |
|---|---|---|---|---|
| Prenzao Bold | `Prenzao-Bold` | 700 | 206 u | 2315 |
| Prenzao Regular | `Prenzao-Regular` | 400 | 124 u (0,60 × Bold) | 2357 |
| Prenzao Sans | `PrenzaoSans-Regular` | 400 | 124 u constante (0,60 × Bold) | 2110 |

  69 glifos y 108 caracteres iguales en los 3 estilos. Solo mayúsculas (las minúsculas se ven como mayúsculas). UPM 1000, altura de mayúscula 700, ascendente 960, descendente −240, espacio 210.
- QA por código (CONFIRMADA): OTS correcto ×6, sin contornos inválidos ni solapes, caracteres idénticos entre estilos, desviación máxima del ajuste de curvas 1,0 u. Reconstruyendo desde `herramienta/familia_v1300/` salen los 6 archivos con contornos, métricas y kerning idénticos.
- **Riesgo conocido:** la mesa 32 de VectorCraft («ALFABETO v2.1») conserva la N **vieja**. La fuente oficial sale de `herramienta/familia_v1300/R7.pkl`, no de la mesa: si se regenerara con `prenzao fuente` volvería la N vieja. Para reconstruir la familia: `cd herramienta/familia_v1300 && PRENZAO_WEIGHT=bold|regular|sans PRENZAO_VER=1.300 PRENZAO_OUT=/ruta python3 mkfont2.py` (ver `herramienta/LEEME_Fuente_tecnica.md`).
- Limitaciones de Regular y Sans (ya dichas a Jostin): derivadas por código, no redibujadas a mano; H, M, N y W conservan la «cintura» de Bold; a tamaño pequeño la N nueva se parece a una H en texto corrido; sin minúsculas.
- **Imprenta** (`entrega_final/03_Imprenta/`, empezar por `LEEME_IMPRENTA.md`): 3 PDF de 1 tinta (Pantone 166 C, Pantone 412 C, negro K100); 4 combinaciones × {CMYK de proceso, 2 tintas planas Pantone} con sangrado 3 mm y marcas de corte; carta de verificación de color A/B/C; paleta ASE y CSV; especificación de color; reporte de preflight. Preflight por código **12/12 OK** (cajas, OutputIntent FOGRA39 incrustado, Info y XMP PDF/X-4, sin RGB ni imágenes, TAC máx. 266 %, qpdf, poppler, Ghostscript con separaciones reales).
- Color: receta CMYK frente a su HEX (ΔE2000, FOGRA39; CONFIRMADA por código): Naranja 2,1 · Dorado 4,1 · Espresso 3,7 · Crema 4,5 · Cilantro 5,8. Para color exacto de marca, tinta plana Pantone; la carta A/B/C decide en la imprenta.
- Tamaño mínimo del logo (separación mínima 90,88 u = 3,6 % del ancho): 13,9 mm en offset o digital y 22,2 mm en serigrafía o vinilo (los umbrales de 0,5 y 0,8 mm son ESTIMADA).
- **Límites:** los PDF **no están certificados PDF/X-4** (sin Acrobat ni PitStop); el perfil FOGRA39L viene de CTAN (`colorprofiles`) y **no es el archivo oficial del ECI**; sin prueba en prensa; fuentes sin probar en Word, Canva, Illustrator ni InDesign.
- Archivos: `entrega_final/` (todo lo final, con `SHA256SUMS.txt`); `herramienta/familia_v1300/`, `herramienta/imprenta/`, `herramienta/logo_v3/` (scripts y datos); `_obsoleto/` (fuentes v1.000–v1.200, `logo_v1`, `logo_v2`, `logo_v3_exportes`: movidos, no borrados). No se tocó `Prenzao_Bold_Kit_grilla.vectorcraft`.
- Pendiente de Jostin: aprobar Regular y Sans; licencia de la tipografía (hoy «Todos los derechos reservados»); prueba de contrato (proof) en la imprenta; borrar o no `_obsoleto/`.

## 7. Auditoría (obligatoria antes de reportar)
`cd ~/Prenzao_Bold_Kit/herramienta/sistemaC && ~/Prenzao_Bold_Kit/.venv/bin/python audit_hoe.py`
Revisa por contorno: huecos entre tramos, salto G2 máx (×10⁻³, límite 0.001), ángulo máx (límite 0.01°) y nodos fuera de norma (no extremo, no guía, no transición). Resultado 2026-12-09:

| | Nodos | Salto G2 máx | Ángulo máx | Fuera de norma |
|---|---|---|---|---|
| Gota v4 | 6 | 0.0000004 | 0° | 0 (en la mesa) |
| O v0.5 | 10 | 0.0000004 | 0° | 0 |
| H v0.5 | 28 | 0.0002 | 0° | 0 |
| E v0.5 | 21 | 0.000000002 | 0° | 0 |
Además verifica con código que las piezas compartidas son copias exactas (≤ 0.01 u).

## 8. Scripts `herramienta/sistemaC/` (corre con `~/Prenzao_Bold_Kit/.venv/bin/python`)
| Archivo | Qué hace |
|---|---|
| `gota_lib.py` | Bézier, curvatura `kc`, constantes de la gota (r 64, H 234.6667, punta 32) |
| `gv4b.py` | Recalcula la gota v4 (mínimos cuadrados con curvatura unimodal) → `gota_v4b.npy` |
| `v04.py` | Contornos v0.4 de H, O, E (texto SVG, coordenadas de la mesa) |
| `build_hoe2.py` | Construye O, H, E v0.5: `parse`, `place(gota, cx, base_y, rot 0/90/180)`, `single()` (conector G2) → `hoe_out.pkl` |
| `build_hoe3.py` | Exterior de la O de 4 nodos, soldado de redondeos, `refine` de la E → `hoe_out.pkl` |
| `refine.py` | Fija piezas, lleva tangentes a < 6° de H/V a exactas y resuelve largos de manija para G2 en todos los nodos |
| `audit_hoe.py` | Auditor §7 |
| `tod.py` | Convierte a `d` SVG en coordenadas de documento (`hoe_d.json`) para `draw_path` |
| `sistemaC_moldes.json` | Moldes y letras con coordenadas exactas |
Para una letra nueva: copia `build_hoe2.py` como plantilla, arma con `place()` + piezas + `single()`, pasa `refine()` si hay tramos heredados, audita, `tod.py`, dibuja.

## 9. Paleta oficial (imprentas de El Restrepo, Bogotá)
| Nombre | Pantone | CMYK | HEX | Uso |
|---|---|---|---|---|
| Naranja Brasa | 166 C | 0 76 100 0 | #E35205 | marca, moldes en vistas |
| Dorado Plancha | 130 C | 0 32 100 0 | #F2A900 | apoyo |
| Espresso Tostado | 412 C | masas 45 55 55 85 / texto K100 | #382F2D | **letras** |
| Crema Ajo | 7506 C | 0 7 26 0 | #EFDBB2 (pantalla #F7F0E2) | fondo |
| Verde Cilantro | 348 C | 96 0 100 12 | #00843D | solo acento |
Impresión: FOGRA39/51 o GRACoL 2013, PDF/X-4, sangrado 3 mm, prueba impresa. Paquete listo en `entrega_final/03_Imprenta/` (§6r): receta CMYK frente a HEX, ΔE2000 de 2,1 a 5,8 (CONFIRMADA 2026-12-11); para color exacto, tinta plana Pantone.

## 10. VectorCraft MCP: mañas conocidas
- La primera llamada después de un rato falla con **Broken pipe**: haz `doc_inspect` (mira `objects`/`revision` para saber si corrió) y repite.
- `doc_inspect` no da los trazados: exporta la mesa con `export` (format svg, artboard 29) a una ruta dentro de `/home/dexuser` y léela.
- Agrupa cambios en `command_batch` con `atomic:true` y un `label` "Claude: …" (un solo Deshacer para Jostin).
- Relleno sin trazo: `fill:"#382F2D", stroke:"none"`.
- El contenedor de Claude es temporal: lo importante vive en el PC (`herramienta/sistemaC/`).

## 11. Siguiente paso y pendientes (decisiones de Jostin)
**2026-12-11 (gana sobre lo de abajo):** familia v1.300 (Bold, Regular, Sans), logo B final y paquete de imprenta entregados (§6r, carpeta `entrega_final/`). Pendiente de Jostin: aprobar Regular y Sans a ojo; licencia de la tipografía; prueba de contrato (proof) en la imprenta; borrar o no `_obsoleto/`. Riesgo: la mesa 32 de VectorCraft aún tiene la N vieja (no regenerar la fuente desde la mesa).
**2026-12-11 (gana sobre lo de abajo):** logo v3 en mesas 35 (B, recomendada) y 36 (A) (§6q). Jostin elige B o A; después: N nueva en la fuente (v1.300) y preflight PDF/X-4 con la imprenta.
**2026-12-10 16:5x (gana sobre lo de abajo):** logo v2 «revisión pro» en mesa 34 (§6p). Jostin lo revisa; siguiente: PDF/X-4 una tinta y DXF para aviso 3D, y quitar micro-segmentos de P y R en la fuente.
**2026-12-10 12:20 (gana sobre lo de abajo):** alfabeto v2.1 «banda E» y fuente v1.200 (§6o). Jostin revisa la mesa 32; siguiente: E/F/G/Q/X/Y/S según §6o.
**2026-12-10 11:42 (gana sobre lo de abajo):** alfabeto v2 y fuente v1.100 (§6n). Jostin revisa la mesa 31; siguiente: E/F/G/Q/X/Y/S según §6n.
**2026-12-10 03:01 (gana sobre lo de abajo):** fuente v1.000 instalada (§6m). Sigue: Jostin la prueba y decide espaciado/kerning, acentos, nombre y licencia.
**2026-12-10 02:36 (gana sobre lo de abajo):** Jostin revisa la mesa 30 letra por letra → después espaciado, kerning y OTF. La A ya usa la gota pequeña (propuesta).

Desde 2026-12-10 manda el boceto de 46 (sección 6k): una letra a la vez; después de la A sigue la B.
Siguiente (propuesto, falta su sí): letras base de PRENZAO con esta receta: **P, R, N, Z, A** (sistema C + gota v4 + ola/personalidad de la familia vieja; referencia vieja en el contenedor `FAMILIA_OFICIAL.pkl`, no está en el PC: si hace falta, redibujar desde la imagen PRENZAO que él mostró).
Pendientes:
- Puntas derechas de la E → ¿LAT?
- Relleno de la I a Espresso.
- Anchos finales de M/W; R (horquilla); A v1: ¿hueco angosto como boceto o gota pequeña?
- Pasar `prenzao ajustar/auditar/fuente` al sistema C y regenerar el OTF.
- Espaciado/kerning, minúsculas, números, signos, licencia, nombre final.
