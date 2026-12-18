# Manual visual Prenzao (borrador para auditar, 18-dic-2026)

Para leer ANTES de diseñar cualquier pieza de Prenzao. Todo sale de la tipografía Prenzao Bold v3.605 y del logo P1. Si algo no está aquí, no se inventa: se pregunta.

Estado: BORRADOR. Nada de esto es decisión hasta que Jostin lo audite. Las uniones G2 de la tarjeta I y del goteo no se han auditado con el script de curvatura.

## 1. Unidad

- `u` = altura de mayúscula del titular de la pieza ÷ 700.
- Asta = 234,67 u (un tercio de la caja). Celda = 10,67 u.
- Margen de la pieza = 2 astas.
- Todas las medidas de forma se dan en u. Nada se mide "a ojo".

## 2. Tipografía en la pieza

| Nivel | Fuente | Mayúscula |
|---|---|---|
| Titular | Prenzao Bold (Condensed Bold si la palabra pasa de 8 letras) | c |
| Subtítulo y precio | Prenzao Bold | c ÷ 3 |
| Texto | Prenzao Sans (Regular o Bold) | c ÷ 6 |

- Titular siempre en MAYÚSCULAS. Las minúsculas de la familia están en rediseño: no usarlas en titulares.
- Si el titular no cabe entre márgenes, se baja la mayúscula. Nunca se estira, se aplasta ni se cambia de fuente.
- Interlineado del titular = c ÷ 3 (un tercio).

## 3. Formas (todas salen de una letra)

| Forma | Sale de | Regla de medida | Uso | Límite |
|---|---|---|---|---|
| Píldora | El punto (4 esquinas LAT, 117,33 × 98,8 u) | Alto = 2 esquinas = mayúscula del texto × 5/3. Solo se estira a lo ancho | Precio, etiqueta, botón | Se puede repetir |
| Marco O | Exterior de la O (manijas 73 % y 72 %) | Se estira al tamaño de la foto | Foto protagonista | 1 por pieza |
| Tarjeta I | Esquinas LAT a 2u + cintura de la I (19/704 del alto) | Esquina = ancho del asta | Carta, catálogo, POS | — |
| Ola | Cresta = punta del brazo de la E, valle = base de la gota | Pico a valle = 1 asta; largo de onda = 8 tercios (1.877 u); curva cos t − 0,0627 cos 2t | Divisor entre dos bandas | 1 por pieza, horizontal |
| Goteo | La gota v4 (hueco de la O) colgando | Bulbo = ancho del asta; cuello = 0,62 del bulbo; unión = esquina LAT a media escala; largos y separaciones fijos en tercios | Queso, salsa, miel | 1 por pieza, colgando de una banda |
| Pan | Pan del logo P1 | Alto = ancho × 0,1395 | Encabezado y pie (carta, historias, aviso) | No en la misma franja del logo |
| Separador | El punto, subido a 348 u | Mismo tamaño que el texto | Entre palabras | — |

Prohibido: esquinas vivas, rectángulos de esquina redonda genérica (radio circular), círculos perfectos, picos, estrellas, ráfagas, flechas, iconos de otra fuente.

## 4. Color

Paleta (calibrada 18-dic): Naranja Brasa `#E65404` · Espresso Tostado `#30261D` · Crema Ajo `#EFDBB4` (pantalla `#F7F0E2`) · Dorado Plancha `#E1A526` · Verde Cilantro `#006939`.

Ambientes (una pieza = un ambiente; reparto 60/30/10):

| Ambiente | Fondo | Titular | Formas | Píldora / texto | Logo |
|---|---|---|---|---|---|
| BRASA | Naranja | Crema | Espresso | Dorado / espresso | Crema |
| TOSTADO | Espresso | Crema | Naranja | Dorado / espresso | Dorado |
| PLANCHA | Dorado | Espresso | Naranja | Espresso / crema | Espresso |
| AJO | Crema | Naranja | Espresso | Verde / crema | Naranja |

Contraste medido (WCAG): espresso/crema 10,88 · espresso/dorado 6,77 · crema/verde 5,02 · naranja/espresso 3,97 · naranja/crema 2,74 · naranja/dorado 1,71.

Reglas:
- Texto pequeño nunca en crema o dorado sobre naranja: va en espresso o dentro de una píldora.
- Crema sobre naranja y naranja sobre crema: solo logo y titulares grandes.
- Naranja, dorado y verde nunca juntos en la misma pieza. Verde solo como acento.
- Ningún color fuera de la paleta: nada de rojo, verde lima ni blanco puro.

## 5. Escenarios

| Escenario | Tamaño | Mayúscula del titular |
|---|---|---|
| Post IG 4:5 | 1080 × 1350 px | 150 px (u = 0,214; margen 100 px) |
| Historia | 1080 × 1920 px | 170 px |
| Carta | media carta | 14 mm |
| Tarjeta | 90 × 55 mm | 5 mm |
| POS (tablet) | pantalla | 40 px |

## 6. Orden de armado de un post (ejemplo: post_pollo_champinon_brasa.png)

1. Fondo del ambiente.
2. Logo P1 arriba a la derecha, ancho = 3 astas.
3. Titular a la izquierda, en dos líneas.
4. Foto en marco O, de margen a margen, debajo del titular.
5. Banda inferior con ola; la foto se monta un poco sobre la ola.
6. Píldora de precio y línea de ingredientes con separador punto, dentro de la banda.

## 7. Lo que la IA no hace

- No inventa formas, colores ni fuentes.
- No usa manos ilustradas ni bloques rectos de crema y café (eso es de Burger King).
- No pone más de un marco O, una ola o un goteo por pieza.
- No escribe precios ni ingredientes que no le dieron.
