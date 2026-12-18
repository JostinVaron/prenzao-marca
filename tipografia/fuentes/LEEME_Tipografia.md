# Familia tipográfica Prenzao · Bold y Regular v3.605 · Sans v3.603 en 4 estilos · Condensed v3.605 en Bold y Regular (18-dic-2026)

> **Prenzao Condensed v3.605 en Bold y Regular (18-dic-2026).** Jostin revisó la Condensed del paquete v3.600 (de la otra IA) y pidió rehacerla desde la v3.605 «solo si darás mejores resultados». Se rehízo, se le mostró la comparación y aprobó publicar después de corregir la z y la Z de Regular. Archivos: `PrenzaoCondensed-Bold` y `PrenzaoCondensed-Regular` (.otf y .ttf) y sus `.woff2` en `web/`.
> - Método: la Prenzao v3.605 al 80 % de ancho, con los trazos verticales vueltos a engrosar sobre las mismas curvas (10 u por lado en Bold, 7 en Regular), esquinas a inglete y redondeo a enteros sin quiebres nuevos. Los puntos (i, j, tildes, diéresis, signos) se escalan parejo para que no se deformen; comillas, «» y ™ se abren para que sus piezas no se peguen.
> - Kerning: el de la v3.605 ×0,8, completo: Bold 14.433 pares y Regular 15.858, ninguno se toca ni queda a menos de 10 u. La de la otra IA traía 6.189 y 1.278 pares, con 7 choques en Bold.
> - Grosores fieles a la madre: relación o/n Bold 1,036 (madre 1,046; otra IA 0,974) y Regular 1,17 (madre 1,18; otra IA 1,075). Casi la mitad de nodos que la de la otra IA.
> - Pedido de Jostin, solo en Condensed Regular: diagonal de la z engrosada (centro 94 → 112 u, asta de la n 117) y de la Z (centro 64 → 99 u, asta de la H 104; eligió «+22: igual a la z»). Se hizo con un campo suave sobre la diagonal, sin quiebres. La Prenzao Regular madre tiene la z y la Z igual de delgadas (99 y 61 u) y no se tocó.
> - Símbolos con el engrosado reducido para que no se cierren: en Bold %, ©, «», ®, ¼, ½, ¾ y ‰; en Regular %, ½ y ‰.
> - OTS OK en los 6 archivos, contornos bien, Font Bakery OTF 0 FAIL / 0 WARN, TTF 0 FAIL / 2 WARN (los conocidos de la @). Los 2 ERROR son la consulta a namecheck.fontdata.com, que la red no deja hacer.
> - Herramientas en `tipografia/herramienta/condensed_v3605/` (`build.sh` arma todo desde las Prenzao v3.605). Control en `Control_de_calidad/`: `Condensed_v3605_vs_otra_IA.png`, `Antes_y_ahora_Condensed_z.png`, `Condensed_Z_opciones.png`, `FontBakery_Condensed_OTF.html` y `FontBakery_Condensed_TTF.html`.

> **V y G redondeadas (18-dic-2026): Bold y Regular v3.605.** Jostin pidió darle a otras letras el mismo trato que al pie de la M. Se midió el ancho a 20 u de cada punta en Regular contra Bold: solo la G y la V quedaban en pico donde Bold es redondo. Jostin aprobó publicar. Cambios, solo en Regular:
> - G: el pie de la gota (una espina de 52 u) se rehízo con la construcción del pie de Bold (muesca vertical y esquina redonda): 73 u.
> - V: la punta de abajo se redondeó con los lados continuos: 72 → 85 u.
> - Se revisaron y quedan igual: W (cabeza del medio igual a la de Bold, escalada), Q, C, S, v, w, y, k (misma proporción frente a Bold que el resto de la Regular). Sans es de trazo parejo con remates redondos y no tiene este problema.
> - Mismos anchos y kerning, sin choques. Bold solo cambia el número de versión. OTS OK, contornos bien, Font Bakery OTF 0 FAIL / 0 WARN, TTF 0 FAIL / 2 WARN (los conocidos). Herramientas en `tipografia/herramienta/v3605/`; antes y ahora en `Control_de_calidad/Antes_y_ahora_V_G.png`. La v3.604 está en `tipografia/historico/fuentes_v3.604/`.

> **Mayúsculas Regular sin huecos (18-dic-2026): Bold y Regular v3.604, reemplazada por la v3.605 (solo cambiaron V y G).** Jostin vio que las mayúsculas de Regular se veían «llenas de huecos»: sus astas son la mitad de gruesas que en Bold, pero las muescas eran casi el doble de anchas. Eligió «la mejor opción para no afectar las demás letras y que se vea profesional» (muescas a mitad de camino entre Regular y Bold), pidió engrosar el palo del medio de M y W y redondear la punta de la M, y aprobó publicar. Cambios, solo en Regular:
> - H M N U K X Y W y Ñ Ù Ú Û Ü: muescas a mitad de camino (por ejemplo, H 225 → 170 u, M 150 → 92, N 237 → 186, U 174 → 135). Astas con el mismo grosor; acentos centrados; mismos márgenes, así que la letra se angosta (H 592 → 537, M y W 749 → ~655). La Z no cambia: no tiene muescas.
> - M y W: palo del medio de 75 a 100 u, tomado de las ranuras; mismo ancho de letra.
> - M: la punta del medio pasa a ser un pie redondo como el de Bold, sobre la línea base.
> - Kerning sin cambios y sin choques; solo la Y queda unas 16 u más cerca de signos bajos (sigue a 68 u o más).
> - Bold solo cambia el número de versión. OTS OK, contornos bien, Font Bakery OTF 0 FAIL / 0 WARN, TTF 0 FAIL / 2 WARN (los mismos avisos conocidos). Herramientas en `tipografia/herramienta/v3604/`; comparaciones en `fuentes/Control_de_calidad/`. La v3.603 está en `tipografia/historico/fuentes_v3.603/`.

> **W nueva (18-dic-2026): Bold y Regular v3.603, reemplazada por la v3.604.** Jostin eligió la opción A: el pico central de la W baja a 600 u (antes llegaba a 700 como las astas), para que no se lea como H. Solo cambia la W; su ancho, sus lados y el kerning quedan iguales. La W ya no es la M girada 180°; la M no cambia. Borradores en `tipografia/auditoria/propuestas/w_v3602/`. OTS OK, contornos bien, Font Bakery sin FAIL. La v3.602 está en `tipografia/historico/fuentes_v3.602/`.

> **Espacio de la j (18-dic-2026): Bold y Regular v3.602, Sans v3.603.** Al ver la familia completa, Jostin notó un hueco entre la i y la j y pidió «solucionalo de forma profesional».
> - **Causa:** en Regular y Sans la j llevaba su margen izquierdo medido desde la punta de la cola, así que el asta quedaba 108 u (Regular), 97 u (Sans) y 102 u (Sans Bold) más lejos de la letra anterior que el asta de la i. En Bold la j ya estaba bien (su cola entra bajo la letra anterior).
> - **Arreglo:** la j se corrió a la izquierda esas unidades, sin cambiar su forma ni su margen derecho; ahora su asta queda donde la de la i y su cola entra bajo la letra anterior, como en Bold. Anchos nuevos de la j: 287 (Regular), 233 (Sans) y 262 (Sans Bold), casi iguales a la i. Cada par letra + j toma el kerning de letra + i, y se abrió de a 5 u donde la cola quedaba cerca: g, q y signos como ( [ { | _ ¡ ¿. En Bold solo se abrieron ( [ { | _ con j, que se tocaban.
> - **Comprobado:** el blanco de aj, ij, nj, uj, hj, oj y ej es igual al de ai, ii, ni, ui, hi, oi y ei (±3 u) en Regular y en los 4 Sans. Ninguna letra queda a menos de 30 u de la j en Bold y Regular, ni a menos de 12 u en Sans; los signos, a 12 u o más. Solo cambió la j; los demás glifos son idénticos. Font Bakery 0 FAIL en los 4 informes, OTS OK, contornos bien. Antes y ahora: `Control_de_calidad/Antes_y_ahora_j.png`. Muestrario de la familia: `Familia_Prenzao_naranja.png` y `_crema.png`.
> - Kerning: Regular 15 858 pares, Bold 14 433, Sans 11 057, Sans Bold 11 265. Versiones anteriores en `tipografia/historico/fuentes_v3.601/` y `fuentes_v3.602_sans/`. Herramientas en `tipografia/herramienta/v3602/j/`.

> **Bold y Regular v3.601 (18-dic-2026), reemplazada por la v3.602 (solo cambió la j).** Base: la v3.600 que Jostin aprobó el 18-dic-2026 («aprobé Bold y Regular v3.600 como la base oficial»), tomada tal cual: siluetas, grosores, gotas y nodos sin tocar (las siluetas de Bold son idénticas a la v3.600; en Regular solo se movieron 11 glifos de lado, sin cambiar su forma). Pase final hecho sobre esa base:
> - **Kerning GPOS rehecho con el método IBO** sobre los glifos armonizados, los 34 acentuados nuevos y los signos nuevos: Bold 14 427 pares, Regular 15 854 (antes 6189 y 1278). Los pares entre letras que no cambiaron conservan el valor aprobado; ningún par deja la tinta a menos de 30 u (o de lo que ya tenía el par aprobado).
> - **Márgenes finos en Regular:** superíndices ¹ ² ³, fracciones ¼ ½ ¾ y ⁄, ¶ y • con la ley de espaciado; < y > al mismo ancho (573) que los demás operadores.
> - Versión 3.601 en nombres, head y CFF; rangos Unicode de OS/2 recalculados.
> - **Control de calidad:** Font Bakery universal 0 FAIL en OTF y TTF. Los 2 ERROR son la consulta en línea de nombres (namecheck.fontdata.com), que la red de trabajo no deja abrir. En TTF quedan 2 WARN de conteo de contornos en la @ (4 contornos por su diseño de anillo más a; se ve bien, comprobado al render). OTS (Chrome y Firefox): OK en OTF, TTF y WOFF2 de los dos pesos. Contornos con sentido correcto en los 6 archivos (huecos abiertos en O D Q a b d g o p q, ver `Control_de_calidad/Contraformas_v3601.png`).
> - 193 glifos y 194 caracteres por peso. Para web: `web/Prenzao-Bold.woff2` y `web/Prenzao-Regular.woff2`.
> - **Pendiente de decisión de Jostin:** las cifras de Regular son proporcionales (lo de «cifras de ancho fijo» de abajo ya no aplica a Regular).
> - Herramientas en `tipografia/herramienta/v3601/`. La versión anterior (Bold v2.201 y Regular v2.100) está en `tipografia/historico/fuentes_v2.201/`. Lo que sigue abajo es historia de versiones anteriores.


> **Prenzao Sans v3.602 en 4 estilos (18-dic-2026), reemplazada por la v3.603 (solo cambió la j).** Jostin eligió el 18-dic-2026 «Mantener 95 y corregir»: se conserva el trazo de 95 u del estudio de peso de la otra IA y se corrigen los defectos que ese estudio dejó en puntos y guiones (ver el informe técnico ampliado de la Sans v3.600).
> - **Puntos redondos:** el ensanche +5,5 u (Regular) y +25 u (Bold) seguido de un reescalado vertical había dejado los puntos aplastados (Bold: punto 150 × 100, puntos de : ; i j ¨ 150 × 137; Regular 111 × 100). Ahora son círculos del ancho que tenían: Regular 111 × 111, Bold 150 × 150, apoyados en la línea base o con el tope donde estaba. Glifos: . : ; ! ¡ ? ¿ … · • ÷ ¨, i, j y las letras con diéresis (en Regular solo hacía falta en . … · • ¨).
> - **Guiones al grosor de las letras:** - – — pasan de 75 u a 85 u (Regular) y 117 u (Bold), el grosor de los brazos de la E; − queda en 84 / 113, igual que la barra del +; _ también en 85 / 117. Puntas redondas, mismo largo.
> - **Raya y guion bajo sin margen:** — y _ vuelven a tocar los bordes de su ancho (como en la v2.100), sin los 14 u que les había puesto el piso de márgenes. Ancho de —: 971 (Regular) y 1010 (Bold); de _: 551 y 590.
> - **Cursivas:** las mismas formas nuevas inclinadas 10°, con los mismos anchos.
> - **Kerning:** se mantienen los valores de la v3.601 (Regular 11 103 pares, Bold 11 300). Al rehacer el IBO con los guiones más gruesos, todos los pares letra–guion subían +10 / +25 por el cambio de área de la banda y no por espaciado real; por eso no se tomó. Se reabrieron 9 pares en Regular y 11 en Bold (sobre todo C, F y Ç con guiones y ·, guiones con J, Ï) hasta dejar al menos 12 u de tinta.
> - **Choques:** 0 pares se tocan y ninguno queda a menos de 12 u en los 4 estilos (forma completa, acentos incluidos).
> - **Control de calidad:** Font Bakery universal 0 FAIL en OTF y TTF (mismos ERROR de consulta en línea y los mismos 3 WARN de la v3.601 en TTF). OTS: OK en los 12 archivos. Contornos con sentido correcto en los 8. Antes y ahora: `Control_de_calidad/Antes_y_ahora_puntos_guiones.png`; espécimen: `Control_de_calidad/Especimen_Sans_v3602.png`.
> - Pendiente fuera de este pase: el estudio convirtió los bordes rectos en muchos nodos curvos (la H pasó de 40 a 144 nodos); las astas siguen rectas y no se ve en pantalla ni impreso, así que no se tocó.
> - Para web: `web/PrenzaoSans-Regular.woff2`, `-Italic`, `-Bold` y `-BoldItalic`.
> - La Sans v3.601 está en `tipografia/historico/fuentes_v3.601_sans/`. Herramientas en `tipografia/herramienta/v3602/sans/`.

> **Prenzao Sans v3.601 en 4 estilos (18-dic-2026), reemplazada por la v3.602 el mismo día.** Jostin pidió el 18-dic-2026 «Sans ya, Condensed espera»: pulir y publicar las 4 Sans del paquete de familia v3.600; la Condensed no se publica hasta que él la revise. (Resuelto: la Condensed se rehízo desde la v3.605 y se publicó el 18-dic-2026.)
> - **Estilos:** Regular, Italic, Bold y Bold Italic (familia «Prenzao Sans» con los 4 estilos enlazados). Las cursivas son la versión recta inclinada 10° (no son cursivas dibujadas aparte), con los mismos anchos.
> - **Formas:** siluetas, anchos y métricas son los del paquete v3.600. 193 glifos y 194 caracteres por estilo. Las cifras son de ancho fijo (594) para alinear precios.
> - **Kerning rehecho por estilo** con el método IBO, tomando como referencia el kerning aprobado de la Sans v2.100: Regular 11 103 pares, Bold 11 300 (antes los 4 estilos llevaban los mismos 8553 pares de la Sans v2.100, y en Bold y Bold Italic 23 y 24 pares chocaban). Las cursivas usan el kerning de su recto, porque al inclinar las dos letras por igual el blanco entre ellas no cambia. El kerning cubre letras y puntuación; cifras, operadores y símbolos van sin kerning, con su espaciado propio.
> - **Choques:** 0 pares se tocan en los 4 estilos y ningún par deja la tinta a menos de 12 u (medido con la forma completa, acentos incluidos).
> - **Datos de estilo (STAT)** añadidos: ejes de peso (Regular 400, Bold 700) e inclinación (recta o Italic), para que los programas agrupen bien la familia.
> - Versión 3.601 en nombres, head y CFF; rangos Unicode de OS/2 recalculados.
> - **Control de calidad:** Font Bakery universal 0 FAIL en OTF y TTF (`Control_de_calidad/FontBakery_Sans_OTF.html` y `_TTF.html`). Los ERROR son la consulta en línea de nombres, que la red de trabajo no deja abrir. En TTF quedan 3 WARN: conteo de contornos de la @ en Bold y Bold Italic (por su diseño) y el ángulo de Bold Italic, que Font Bakery estima mal desde los contornos (las astas miden 10° a la derecha, como dice la fuente). OTS: OK en los 12 archivos (OTF, TTF y WOFF2). Contornos con sentido correcto en los 8 archivos. Espécimen: `tipografia/historico/fuentes_v3.601_sans/Especimen_Sans_v3601.png`.
> - La Sans v2.100 (solo Regular) está en `tipografia/historico/fuentes_v2.201/`. Herramientas en `tipografia/herramienta/v3601/sans/`.
> - **Resuelto el 18-dic-2026 (Condensed v3.605, arriba):** Prenzao Condensed (Regular y Bold) del paquete v3.600 quedaba sin publicar hasta su revisión: es la Display comprimida al 80 % con las astas vueltas a engrosar, y su kerning es el de la Display ×0,8.

> **Bold v2.201 (17-dic-2026):** pulido de las 27 minúsculas aprobado por Jostin el 17-dic-2026 (detalle en `tipografia/auditoria/propuestas/pulido_bold.md`). Cambios frente a la v2.200: peso igualado en v, x, z y e; nodos llevados a las guías y simetrías exactas (c, s, w, n, u); espaciado de las minúsculas con la ley medida en las mayúsculas; 803 pares nuevos de kerning con minúsculas, medidos con el método IBO (`tipografia/herramienta/pulido_bold/`). Kerning total: 6189 pares. Las mayúsculas, cifras, signos y sus 5386 pares son idénticos a la v2.200 (comprobado glifo por glifo en OTF y TTF). Font Bakery universal: 0 FAIL en OTF y TTF; el único aviso nuevo es que la versión de Bold (2.201) ya no coincide con Regular y Sans (2.100), y se resuelve cuando ellas reciban sus minúsculas. OTS: OK en OTF, TTF y WOFF2. Para web: `web/Prenzao-Bold.woff2`. La v2.200 está en `tipografia/historico/fuentes_v2.200/`.

> **Bold v2.200 (16-dic-2026):** las 27 minúsculas (a–z y ñ) son las aprobadas por Jostin en las rondas 1 a 6 del Sistema C. Los acentuados á é í ó ú ü y la ı sin punto son copia exacta de las bases aprobadas más la tilde y la diéresis copiadas de Á y Ü (opción B, aprobada por Jostin el 16-dic-2026). Se quitaron los 3407 pares de kerning que tocaban esas 34 letras; quedan 5386 pares entre mayúsculas, cifras y signos. Las mayúsculas, cifras y signos son idénticos a la v2.100 (comprobado glifo por glifo). La v2.100 de Bold está en `tipografia/historico/fuentes_v2.100/`. Lo que dice abajo sobre las minúsculas de Bold es de la v2.100.

| Estilo | Archivo | Para qué | Tamaño |
|---|---|---|---|
| Prenzao Bold | Prenzao-Bold.otf / .ttf | logo, títulos, avisos, precios destacados | ≥ 18 pt |
| Prenzao Regular | Prenzao-Regular.otf / .ttf | subtítulos, nombres de producto, empaques, redes | 12–36 pt |
| Prenzao Sans | PrenzaoSans-Regular / -Italic / -Bold / -BoldItalic (.otf / .ttf) | texto corrido, descripciones del menú, app, tickets | 7–14 pt |

## Sistema de diseño (Bold y Regular)
- Siluetas tipo pan con cintura y contraformas en **gota**. En Bold se usa el molde exacto de la gota de la O: 128 × 234,67, con base de radio 64 y punta de radio 32. Las ranuras abiertas son la gota más un canal del ancho de la punta, igual que en la H.
- Grilla de tercios (1 tercio = 234,67): altura x = 2 tercios (465,33), ascendentes al techo (700), descendentes a 1 tercio bajo el piso (−238,67), mayúsculas = 3 tercios.
- Bold: asta 234,67. Mayúsculas, cifras y signos de la v1.300 intactos, con sus 2315 pares de kerning.
- Regular: asta 150 y gota a escala (×1,25 en minúsculas, ×1,7 en mayúsculas), para aligerar sin perder la forma.
- Sans: monolínea neutra para texto. Cifras de ancho fijo en Regular y Sans, para alinear precios.

## Especificación técnica
- UPM 1000. Métricas verticales iguales en hhea, typo y win: 960 / −250, interlineado 0. Sin recorte en ninguna plataforma.
- 140–141 caracteres: A–Z, a–z, 0–9, ÁÉÍÓÚÜÑ y sus minúsculas, ı, puntuación del español, signos de moneda (€ ¢ $), © ® ™, º ª y signos matemáticos de igual ancho.
- Kerning GPOS automático por perfil óptico, con un tope que impide que dos letras queden más cerca de 1,1 veces el margen: Bold 8793 pares, Regular 6884, Sans 8553.
- Nombres: familias de estilo «Prenzao» (Regular y Bold enlazadas; en Word, Ctrl+N cambia a Bold) y «Prenzao Sans», agrupadas en la superfamilia tipográfica «Prenzao». Página de códigos Latin-1. fsType 0 (instalable).
- TTF con control de dropout y tabla gasp.

## Control de calidad (ver Control_de_calidad/)
- Font Bakery, perfil universal: **0 FAIL y 0 WARN en los OTF**. En los TTF, 0 FAIL y 5 avisos menores (conteo de contornos distinto al de fuentes latinas típicas, que es propio del diseño en gota, y segmentos solapados que deja la conversión a cuadráticas).
- OTS (validador de Chrome y Firefox): OK en los 6 archivos.

## Uso
Computador: doble clic en el .otf. Android (CapCut, PixelLab): importar el .ttf.
