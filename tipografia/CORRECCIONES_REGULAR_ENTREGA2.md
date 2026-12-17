# Prenzao Regular · correcciones a la entrega 2

Revisé tu entrega 2 (54 letras) midiendo con código contra la **Prenzao Bold v2.201** (te la adjunto: `Prenzao-Bold.otf`; tú trabajaste con una Bold local que no es la vigente). Lo que está bien se queda: G2 en todas las uniones, cero rectas, simetrías exactas (A H M O T U V W X Y m n o v w x, C E c, N S Z s z, W = M girada). No rehagas nada que esta lista no nombre.

Hay tres problemas, en este orden de prioridad: **peso desparejo**, **gota que no sigue la construcción de la Bold** y **nodos fuera de guías**. Al final hay una sección de estructura que **no** debes tocar todavía.

---

## 1. Peso parejo (lo más importante)

Medí el color de cada letra (tinta ÷ ancho) en relación con la Bold y lo normalicé a **H** (mayúsculas) y **n** (minúsculas). Meta: **cada letra dentro de ±5 % de su referencia**, comprobado en cadenas `HH?HH HO?OH` y `nn?nn no?on`.

| Letra | Desvío hoy | Causa medida | Qué hacer |
|---|---|---|---|
| B | +21 % | barra media 152 (Bold 106) y contraformas redondas | brazos y barra como en E (abajo); contraformas: ver punto 2 |
| P | +16 % | brazo superior grueso, contraforma estirada | brazo superior = brazo externo de E; contraforma: punto 2 |
| E | +15 % | brazos 145 · 151 · 145, más gruesos que el asta (127) | ver regla de contraste |
| G | +14 % | barra horizontal gruesa | barra = barra media de E |
| D | +12 % | brazos horizontales gruesos | = brazo externo de E |
| F | +12 % | brazos 152 · 145 | ver regla de contraste |
| I | +11 a +32 % | cintura que no aligera lo suficiente | revisar remates y cintura |
| R | +10 % | igual que P | igual que P |
| K | +10 % | cruce grueso | regla de cruces |
| X | +9 % | cruce grueso | regla de cruces |
| N | +8 % | uniones diagonales gruesas | regla de cruces |
| e | +13 % | tres horizontales 106 · 96 · 109 y ojo chico | barra ≈ 0,64 de la curva (Bold 99/154): barra 68–72, ojo más abierto |
| x | +11 % | cruce de 196 contra asta 131 (1,50×) | regla de cruces |
| k | +7 % | cruce grueso | regla de cruces |
| Y | −17 % | uniones de 75 (0,55 del asta) | regla de uniones |
| C | −13 % | terminales y curva finos | subir la curva a 140 en los costados |
| y | −18 % | trazos finos y unión de 75 | regla de uniones; ver sección 4 |
| ñ | −11 % | virgulilla fina | virgulilla más gruesa, mismo dibujo |
| w | −8 % | vértices finos | regla de uniones |

**Regla de contraste (como la Bold).** En la Bold el brazo externo de E mide 0,76 del asta (172/227) y la barra media 0,48 (108/227). En la Regular, con asta 140:
- brazos externos de E, F, B, D, P, R, L, T: **100–108**;
- barras medias (E, F, B, H, G, A): **72–80**;
- ninguna horizontal puede ser igual o más gruesa que el asta. Hoy la barra media de E (151) es más gruesa que sus brazos y que el asta.

**Asta real.** Dices asta 140, pero H mide 127 en y = 520 y el grosor del asta varía entre 128 y 168 según la altura. Las astas verticales (H I L E F T D B P R K N, n m h l i j u d b p q) deben medir **140 ± 3** en toda su altura (la cintura de I/H es la única excepción declarada). Minúsculas: n 132, o 138 están bien.

**Regla de uniones.** Donde dos trazos se juntan en punta (vértice de A, uniones de Y, y, V, v, W, w), el grosor en la unión no puede bajar de **0,8 del asta (≥ 112)**. Hoy A en y = 500 mide 81 por lado e Y llega a 75.

**Regla de cruces.** Donde dos trazos se cruzan (X x K k), el ancho de tinta en el cruce no puede pasar de **1,36 veces el asta** (proporción de la Bold, 296/217). Hoy x da 1,50.

**Curvas.** o mide 143 en el costado contra 131 del asta de n: bájala a 132–135. c arriba y abajo mide 109: está bien. s mide 105–113: súbela a 115–120 para igualar a c.

---

## 2. La gota: usar la construcción de la Bold (opción A, elegida por Jostin el 17 dic)

Tu gota no es la de la Bold con otro tamaño. La de la Bold tiene **fondo en semicírculo** (diámetro = ancho de la gota), **costados casi rectos** que se estrechan apenas (6 % del ancho hasta la cintura), un **nodo de cintura a media altura sobre guía** (348 en mayúscula, 230,67 en minúscula) y **punta redondeada**. La tuya es una lágrima clásica de 4 nodos: fondo plano y ancho, punta aguda y hombros cargados. Por eso en Regular se ve como cebolla: en Bold la gota es un acento dentro de paredes gruesas (128 de ancho en una O de 598), en Regular es casi toda la contraforma (234 en 514) y su forma manda en toda la letra.

Medí el grosor de la pared de la O a 45° arriba contra 45° abajo: Bold 1,06 (pareja), tu O 1,33 (hombros pesados), tu o 1,23. Con la construcción de la Bold baja a 1,13 y 1,10.

**Lo que tienes que hacer:**
1. Redibuja los moldes `gota_mayuscula_regular` (234 × 428) y `gota_minuscula_regular` (194 × 273,33) con la **misma construcción del molde de la Bold** (mira la contraforma de O y o en `Prenzao-Bold.otf`): 6 nodos, en este orden desde abajo:
   - nodo inferior en el eje (tangente horizontal);
   - nodo en el punto más ancho, a **W/2 del fondo** (centro del semicírculo), tangente vertical: el fondo es un semicírculo de radio W/2;
   - nodo de cintura **a media altura, sobre la guía** (348 / 230,67), con medio ancho = **0,94 × W/2** y tangente inclinada hacia adentro ≈ 0,1 (10 unidades horizontales por cada 100 verticales);
   - nodo de punta en el eje (tangente horizontal), con manija horizontal ≈ **0,3 del medio ancho de la cintura** (punta redonda, no aguda).
2. **No copies** el pequeño quiebre que tiene la gota minúscula de la Bold en la cintura (allí el segundo punto de control queda por debajo del primero y se forma una ondita). En Regular la unión cintura debe ser G2 limpia.
3. **A, P, R y B usan una sola gota pequeña**, igual para las cuatro, como en la Bold (allí A P R comparten un molde de 128 × 181, proporción 0,707). Hoy cada una tiene una forma distinta y estirada a mano: P 174 × 192, R 174 × 184, A 136 × 220, B 164 × 146 arriba y 190 × 174 abajo. Propuesta: **gota pequeña Regular 136 × 192,4** (proporción 0,707, misma construcción del punto 1). B lleva **dos copias exactas** de ese molde, giradas como en la B de la Bold. Ajusta el ojo de P y R a la gota, no la gota al ojo.
4. Regla Apple sin excepción: cada contraforma de gota es **copia exacta (≤ 0,01 u)** de uno de los tres moldes, solo trasladada (y en B girada). Nada estirado, nada escalado.

Tamaños de referencia que ya probé en una fuente de prueba (solo para orientarte; tu dibujo final manda si cumple las reglas):

```
grande 234 × 428   medio ancho máx 117 · cintura 114,3 en y=0 · punta en y=+214
minúscula 194 × 273,33   medio ancho máx 97 · cintura 95,6 · punta +136,67
pequeña 136 × 192,4   medio ancho máx 68 · cintura 67 · punta +96,2
(coordenadas relativas al centro de la caja de la gota)
```

---

## 3. Nodos fuera de extremos o guías

Unas 35 letras tienen nodos que no están ni en un extremo horizontal/vertical ni sobre una guía (700, 529,33, 473,33, 465,33, 348, 230,67, 166,67, 113,33, 582,67, 0, −4, −12, −238,67). Muévelos a extremo o a guía sin perder G2. Ejemplos medidos: A (426,440) (366,152) (202,152) (142,440); E 4 nodos; V 4; Y 4; y 5; g 4. También F G K N Q R S T Z, a e j r s v w z b d h k l p q t. Entrega la lista de cada letra con 0 nodos sueltos.

---

## 4. Estructura: NO cambiar todavía

Comparada con la Bold, la Regular cambió la construcción de varias letras: A con vértice en punta (la Bold tiene arco), E sin la ola en los brazos, K N V X Y Z k v w z con diagonales clásicas (la Bold usa muesca o ranura), Q con cola de gancho (la Bold, remolino), y dibujada como v con cola (la de la Bold es una u con descendente). **Jostin decide aparte si la Regular sigue a la Bold en esto.** Mientras tanto deja esas formas como están y corrige solo su peso (sección 1).

---

## 5. Entrega

Mismo formato que la entrega 2 (`fuente_flotante_regular.json`, `Prenzao-Regular_kit.otf`, hoja PNG), más:
- tabla por letra: grosor del asta medido, color relativo a H o n, y qué molde de gota usa cada contraforma;
- los tres moldes de gota en `moldes` con sus nodos;
- lista de lo que no pudiste cumplir y por qué.

Sigue sin hacer tildes, cifras, signos, espaciado ni kerning: eso lo hago yo después.
