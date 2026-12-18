# Plantillas visuales de Prenzao · cómo retomar

Estado al 18-dic-2026, 8:52 AM (Bogotá). El trabajo quedó en pausa por límite de uso. Nada de esto está aprobado: todo es borrador para que Jostin lo audite.

## Qué pidió Jostin
- Una "plantilla" es un .md visual, no una plantilla rígida: un sistema de formas, tipografía, color y escenarios. Sirve para que una IA haga promociones sin inventar y sin salirse de la marca.
- Identidad muy Prenzao: nada de rectas bruscas ni picos. Todo fluido, curvo y redondeado.
- Cada forma (píldoras, olas, cremas, etc.) se justifica desde la tipografía, como se hizo con la gota y los huecos: la misma forma de la letra a otra escala, pulida para su escenario.
- Nada genérico. Tiene que ser algo que la gente recuerde como Prenzao.
- La meta es impacto visual. No quiere gastar en diseño e impresión para que boten el volante o la tarjeta.

## Última corrección de Jostin (18-dic, 8:52 AM), sin aplicar todavía
1. Café, crema y dorado no sirven como combinación principal. Hay que resaltar los colores primarios del logo, para que la gente asocie y recuerde la marca. En `color/paleta.json` los protagonistas son naranja_brasa y espresso_tostado.
2. Encerrar el sándwich en la gota es un problema, porque no se ve todo el producto. El producto no debe quedar encerrado. Debe tener un efecto óptico, como si se saliera de la pantalla o del papel.
3. Estudiar cómo funciona el marketing moderno con TikTok y Reels, y ser "revolucionarios pero inteligentes".

## Lo que sigue en pie (no lo ha rechazado)
- **Unidad:** u = altura de mayúscula del titular / 700. Asta = 234,67 u. Margen = 2 astas.
- **Construcción:** continuidad G2 en todas las curvas. Nada se escala de forma no uniforme.
- **Rectas:** ninguna recta de más de 255 u fuera de las letras. 255 u es la recta más larga de Prenzao Bold (brazos de E, F y L). C, D, O, S, el punto y el guion tienen 0.
- **Formas de origen tipográfico:** gota v4 (128 × 234,67 u, base r64, punta r32), esquina LAT (117,33 × 98,8 u), punto (4 esquinas LAT), O (manijas al 73 % y 72 %) y guion (píldora ovalada). Las curvas están en `borrador_2026-12-18/lib.py`.
- **Titular "prensa":** palabra corta en Bold encima de la palabra larga en Condensed Bold. Condensed si la palabra pasa de 8 letras. Nunca se deforma la letra: si no cabe, se baja el tamaño.
- **Jerarquía:** subtítulo y precio a 1/3 de la altura del titular; texto en Prenzao Sans de 1/6 a 1/5,5.
- **Paleta:** solo los 5 colores de `color/`. Jostin los combina libremente; no importa parecerse o no a Burger King.

## Lo que Jostin rechazó y por qué
- **v1 (ola, marco O, banda de pan, 4 ambientes):** simple y genérica.
- **v2 (placas de prensa, marcas de parrilla, gota grande con precio):** rectas largas que chocan con la tipografía; gota gigante que tapa producto y deja tinta vacía.
- **v3 (`borrador_2026-12-18/post_pollo_champinon_v3.png`):** fondo espresso con dorado y crema como combinación principal, y producto encerrado en la gota.
- También dijo que se notaba el afán y la falta de autoauditoría. Antes de mostrar algo, hay que auditarlo.

## Siguiente paso
1. Investigar con fuentes (no de memoria): qué detiene el scroll en TikTok y Reels, efecto de producto fuera de cuadro, y activos distintivos de marca (Romaniuk, Ehrenberg-Bass).
2. Proponer un post v4 de Pollo Champiñón:
   - fondo naranja o espresso como protagonista;
   - el producto recortado saliendo del marco o de una forma curva, sin quedar encerrado;
   - el logo P1 de `logo/`.
3. Auditarlo antes de mostrarlo:
   - mirarlo a 360 px de ancho (feed) y a tamaño real;
   - medir las rectas con `auditar_rectas` de `gen4.py`;
   - confirmar que ningún texto tape producto y que no haya forma vacía.
4. Con su aprobación, reescribir `MANUAL_VISUAL_PRENZAO_borrador.md`. Hoy describe la v1 y está desactualizado.

## Lo que falta de Jostin
- Foto real del sándwich, vertical y con buen recorte; la de prueba es horizontal y salen dedos.
- Precio real; $17.000 es de ejemplo.

## Pendientes técnicos
- No se ha auditado la continuidad G2 de la tarjeta I ni del goteo.
- Falta medir el contraste de crema sobre naranja en texto pequeño: da 2,74:1, así que solo sirve en titulares.

## Archivos en `borrador_2026-12-18/`
- `MANUAL_VISUAL_PRENZAO_borrador.md`: primer borrador del manual (desactualizado).
- `lib.py`: formas (gota, píldora, marco O, tarjeta I, ola), texto con las fuentes Prenzao y exportación a PNG.
- `gen.py`: hoja de formas. `gen2.py`: v1. `gen3.py`: v2. `gen4.py`: v3 con las auditorías.
- `hoja1_formas.png`, `post_pollo_champinon_v3.png`, `comparacion_v2_v3.png`.
- Los scripts usan rutas del entorno de trabajo (`/tmp/work/formas`, `/mnt/project-files/prenzao/`). Para correrlos, cambia las rutas de las fuentes en `lib.py` a `tipografia/fuentes/` de este repo. Requieren fontTools, uharfbuzz, cairosvg, Pillow y numpy.
