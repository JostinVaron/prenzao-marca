# Prenzao Bold · Normas de construcción y kit v0.12 (SISTEMA C + GOTA v4)

> **COPIA DESACTUALIZADA (2026-12-11).** La versión vigente es `NORMAS_Prenzao_Bold.md` v0.13, en el PC de Jostin (`~/Prenzao_Bold_Kit/`, con copia en `entrega_final/04_Documentos/`). Aquí falta todo lo hecho desde el 2026-12-10 (§6b a §6r: alfabeto completo, fuente, logo v3 y familia v1.300). Para el estado actual de la marca ver `Familia_Prenzao_v1.300_2026-12-11.md`, `Logo_Prenzao_v3_2026-12-11.md` e `Imprenta_Prenzao_2026-12-11.md`. Lo de abajo sirve como historial de las reglas de construcción.
2026-12-09 · Jostin · cifras CONFIRMADAS por código en esta fecha salvo que se diga otra cosa.
Respaldo de la versión anterior: `vistas/NORMAS_v0.11_respaldo.md`. **Si algo de v0.11 choca con esta versión, gana esta.** Las secciones 4 y 5 de v0.11 (átomos ESQUINA 190×160, gota 128×193, anchos 436/764/968) quedaron OBSOLETAS: eran el sistema viejo.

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
| Gota v4 | 728 | 6 | — | Molde oficial (naranja) |
Ocultas (no borradas): 708–710 (H/O/E v0.4), 718–724 (gotas del boceto).

**Por qué la punta de la gota no se ve en la H ni en la E** (no repetir el intento): el asta tiene hombro convexo y la gota es concava para la tinta; con tangentes verticales en la misma x hacen falta 3 inflexiones. Solución aprobada: unir en el nodo M de la gota y correr el hombro 5.333 hacia adentro. La punta queda en la abertura.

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
Impresión: FOGRA39/51 o GRACoL 2013, PDF/X-4, sangrado 3 mm, prueba impresa.

## 10. VectorCraft MCP: mañas conocidas
- La primera llamada después de un rato falla con **Broken pipe**: haz `doc_inspect` (mira `objects`/`revision` para saber si corrió) y repite.
- `doc_inspect` no da los trazados: exporta la mesa con `export` (format svg, artboard 29) a una ruta dentro de `/home/dexuser` y léela.
- Agrupa cambios en `command_batch` con `atomic:true` y un `label` "Claude: …" (un solo Deshacer para Jostin).
- Relleno sin trazo: `fill:"#382F2D", stroke:"none"`.
- El contenedor de Claude es temporal: lo importante vive en el PC (`herramienta/sistemaC/`).

## 11. Siguiente paso y pendientes (decisiones de Jostin)
Siguiente (propuesto, falta su sí): letras base de PRENZAO con esta receta: **P, R, N, Z, A** (sistema C + gota v4 + ola/personalidad de la familia vieja; referencia vieja en el contenedor `FAMILIA_OFICIAL.pkl`, no está en el PC: si hace falta, redibujar desde la imagen PRENZAO que él mostró).
Pendientes:
- Puntas derechas de la E → ¿LAT?
- Relleno de la I a Espresso.
- Anchos finales de M/W; R (horquilla); A (gota con punta en TERCIO 1?).
- Pasar `prenzao ajustar/auditar/fuente` al sistema C y regenerar el OTF.
- Espaciado/kerning, minúsculas, números, signos, licencia, nombre final.
