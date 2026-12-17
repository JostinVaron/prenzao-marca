# Encargo: Prenzao Regular (mayúsculas y minúsculas) a partir de Prenzao Bold v2.201

Eres la IA que dibujó las minúsculas de Prenzao Bold. Ahora vas a hacer **Prenzao Regular**: A–Z, Ñ, a–z y ñ (54 letras).
Jostin diseña y decide. Tú dibujas y mides. Claude audita, espacia, hace el kerning y arma la fuente final. Nada es definitivo hasta que Jostin lo apruebe.

## Archivos adjuntos
1. `Prenzao-Bold.otf` v2.201: la referencia oficial y aprobada. Toma todas las medidas de aquí, no de kits anteriores.
2. `CORRECCIONES_MINUSCULAS_BOLD.md`: lo que falló en tus minúsculas Bold y las reglas que salieron de eso. Aplícalas desde el principio.
3. `REGLAS_CONSTRUCCION_MAYUSCULAS.md`: cómo se construyen las mayúsculas de Bold (tercios, gota, esquina LAT, piezas).

## La idea: la misma letra con menos peso
Regular no es una tipografía nueva: es la Bold con el trazo más delgado. Cada letra de Regular sale de su gemela de Bold.
- **Igual que en Bold:** guías, alturas, piezas, simetrías y relaciones entre letras (d = espejo de b; u = n girada 180°; ñ = n + virgulilla de la Ñ; p y q salen del contorno de b con la gota del hueco sin voltear; la H presta asta y esquinas a otras letras, etc.).
- **Lo único que cambia:** el grosor del trazo, el tamaño de la gota de las contraformas y el ancho de cada letra.
- Si una letra pide algo distinto de la Bold, dilo con la medida y el motivo. No lo cambies por tu cuenta.

## Medidas fijas (iguales a Bold)
| Medida | Valor |
|---|---|
| UPM | 1000 |
| Techo / base / piso | 700 / 0 / −4 |
| Altura x | 465,33 |
| Descendente | −238,67 |
| Tercio | 234,67 |
| Guías | 529,33 · 348 · 230,67 · 166,67 |
| Rebase de minúsculas redondas (o c e s) | −12 abajo, 473,33 arriba |
| Mayúsculas | sin rebase: −4 y 700 |

## Entrega 1: propuesta de peso y moldes, con 4 letras de control
Medidas de Bold v2.201 (medidas por código el 17-dic-2026):
- Asta: H 227–228 (a y = 520), n 217 (y = 230), o 228, l 200, i 208.
- Gota de mayúscula 128 × 234,67; gota de minúscula 116 × 164.
- Avances: H 662, O 636, n 640, o 604.

Regular v2.100 (vieja y sin aprobar, solo como referencia): asta de la H 137–138, n 151, o 135–137; avances H 598, O 582, n 526, o 520. Su gota se escaló a ojo (×1,25 y ×1,7) y la v2.000 se rechazó por terminales en «pepa». No la copies.

Propón, con cifras:
1. **Grosor del asta de Regular.** Punto de partida: 0,60 × el de Bold (unos 137 en la H), como la v2.100. Si propones otro, justifícalo con una medida.
2. **Contraste.** Mide en Bold la razón entre trazos horizontales y verticales (barra de la e, arco de la n, panzas) y conserva la misma razón en Regular.
3. **Moldes de gota de Regular**, uno para mayúsculas y otro para minúsculas, con la misma forma que los de Bold (base redonda, punta arriba, misma razón entre radios). Se definen una vez con cifras exactas y cada letra usa copia exacta. Nada de escalar letra por letra.
4. **Esquina LAT y cintura de la I/H** de Regular, con sus cifras.
5. **Regla de ancho.** Di cuál usas y por qué: conservar el hueco de Bold (la letra se angosta lo que pierde el trazo) u otra regla medible.

Con eso dibuja solo **H, O, n, o**. Entrega la hoja de control (Bold arriba, Regular abajo, con «HOno», «Hamburguesa» y «PRENZAO») y **detente ahí**. Jostin aprueba o corrige antes de que sigas, para no redibujar 54 letras sobre un peso equivocado.

## Entrega 2 (solo después del sí de Jostin): las 54 letras
Orden para ir rápido, primero las piezas base y luego las que se copian de ellas:
- Mayúsculas: I → H → L, T, E, F → O → C, G, Q, D → P, R, B → U, J → N, Ñ, M, W → A, V, Y, X, K → S, Z.
- Minúsculas: n → h, m, u, ñ → o → c, e → b → d, p, q → a, g, s → i, l, j, f, t, r → v, w, y, x, k, z.

## Reglas que no se rompen
- G2 en todas las uniones (salto de curvatura ≤ 0,001 × 10⁻³), sin esquinas, sin filos y sin rectas.
- Nodos solo en extremos con tangente horizontal o vertical exacta, o sobre las guías.
- Toda pieza repetida es copia exacta (≤ 0,01 u): solo traslado, reflejo o giro de 90° o 180°.
- Simetría exacta en las letras simétricas. En Bold fallaron z, n/u, x, c, v, s y w.
- Mismo peso visual en todas las letras: primero el peso, después la gota. Cuidado con v, x, z y e, que en Bold salieron más pesadas.
- La gota guía la forma del hueco; no es una calcomanía. Si una unión se lee como cuello o esquina, está mal aunque pase G2.
- Nada de terminales en «pepa», de fuentes ajenas ni de rasgos de otras marcas.
- No toques la Bold. No hagas acentos (á é í ó ú ü, Á É Í Ó Ú Ü, ı), cifras, signos, espaciado fino ni kerning: eso lo hace Claude.

## Formato de entrega (igual al kit de Bold)
1. `fuente_flotante_regular.json` con:
   - `glyphs`: por letra, `d` (trazado SVG en coordenadas de fuente, y hacia arriba, con decimales), `adv` (avance) y márgenes provisionales.
   - `moldes`: asta, gotas y esquina de Regular, con coordenadas exactas.
   - `audit`: por letra, contornos, nodos, rectas (0), avance, márgenes, alto mínimo y máximo, grosor medido del asta y salto máximo de curvatura.
2. `Prenzao-Regular_kit.otf` con los mismos nombres de glifo que la Bold (A–Z, Ntilde, a–z, ntilde).
3. Una hoja PNG por entrega: Bold arriba y Regular abajo, letras en Espresso #382F2D sobre Crema #F7F0E2 y guías en Naranja #E35205. Palabras: «Hamburguesa», «PRENZAO», «pan prensado», «nnonn», «HHOHH».
4. Una tabla corta con lo que no pudiste cumplir y por qué. No digas que algo cumple sin la medida que lo respalde.
