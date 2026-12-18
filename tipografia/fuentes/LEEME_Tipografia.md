# Familia tipográfica Prenzao · Bold y Regular v3.601 · Sans v3.601 en 4 estilos (18-dic-2026)

> **Bold y Regular v3.601 (18-dic-2026), versión oficial.** Base: la v3.600 que Jostin aprobó el 18-dic-2026 («aprobé Bold y Regular v3.600 como la base oficial»), tomada tal cual: siluetas, grosores, gotas y nodos sin tocar (las siluetas de Bold son idénticas a la v3.600; en Regular solo se movieron 11 glifos de lado, sin cambiar su forma). Pase final hecho sobre esa base:
> - **Kerning GPOS rehecho con el método IBO** sobre los glifos armonizados, los 34 acentuados nuevos y los signos nuevos: Bold 14 427 pares, Regular 15 854 (antes 6189 y 1278). Los pares entre letras que no cambiaron conservan el valor aprobado; ningún par deja la tinta a menos de 30 u (o de lo que ya tenía el par aprobado).
> - **Márgenes finos en Regular:** superíndices ¹ ² ³, fracciones ¼ ½ ¾ y ⁄, ¶ y • con la ley de espaciado; < y > al mismo ancho (573) que los demás operadores.
> - Versión 3.601 en nombres, head y CFF; rangos Unicode de OS/2 recalculados.
> - **Control de calidad:** Font Bakery universal 0 FAIL en OTF y TTF. Los 2 ERROR son la consulta en línea de nombres (namecheck.fontdata.com), que la red de trabajo no deja abrir. En TTF quedan 2 WARN de conteo de contornos en la @ (4 contornos por su diseño de anillo más a; se ve bien, comprobado al render). OTS (Chrome y Firefox): OK en OTF, TTF y WOFF2 de los dos pesos. Contornos con sentido correcto en los 6 archivos (huecos abiertos en O D Q a b d g o p q, ver `Control_de_calidad/Contraformas_v3601.png`).
> - 193 glifos y 194 caracteres por peso. Para web: `web/Prenzao-Bold.woff2` y `web/Prenzao-Regular.woff2`.
> - **Pendiente de decisión de Jostin:** las cifras de Regular son proporcionales (lo de «cifras de ancho fijo» de abajo ya no aplica a Regular).
> - Herramientas en `tipografia/herramienta/v3601/`. La versión anterior (Bold v2.201 y Regular v2.100) está en `tipografia/historico/fuentes_v2.201/`. Lo que sigue abajo es historia de versiones anteriores.


> **Prenzao Sans v3.601 en 4 estilos (18-dic-2026), versión oficial.** Jostin pidió el 18-dic-2026 «Sans ya, Condensed espera»: pulir y publicar las 4 Sans del paquete de familia v3.600; la Condensed no se publica hasta que él la revise.
> - **Estilos:** Regular, Italic, Bold y Bold Italic (familia «Prenzao Sans» con los 4 estilos enlazados). Las cursivas son la versión recta inclinada 10° (no son cursivas dibujadas aparte), con los mismos anchos.
> - **Formas sin tocar:** siluetas, anchos y métricas son los del paquete v3.600. 193 glifos y 194 caracteres por estilo. Las cifras son de ancho fijo (594) para alinear precios.
> - **Kerning rehecho por estilo** con el método IBO, tomando como referencia el kerning aprobado de la Sans v2.100: Regular 11 103 pares, Bold 11 300 (antes los 4 estilos llevaban los mismos 8553 pares de la Sans v2.100, y en Bold y Bold Italic 23 y 24 pares chocaban). Las cursivas usan el kerning de su recto, porque al inclinar las dos letras por igual el blanco entre ellas no cambia. El kerning cubre letras y puntuación; cifras, operadores y símbolos van sin kerning, con su espaciado propio.
> - **Choques:** 0 pares se tocan en los 4 estilos y ningún par deja la tinta a menos de 12 u (medido con la forma completa, acentos incluidos).
> - **Datos de estilo (STAT)** añadidos: ejes de peso (Regular 400, Bold 700) e inclinación (recta o Italic), para que los programas agrupen bien la familia.
> - Versión 3.601 en nombres, head y CFF; rangos Unicode de OS/2 recalculados.
> - **Control de calidad:** Font Bakery universal 0 FAIL en OTF y TTF (`Control_de_calidad/FontBakery_Sans_OTF.html` y `_TTF.html`). Los ERROR son la consulta en línea de nombres, que la red de trabajo no deja abrir. En TTF quedan 3 WARN: conteo de contornos de la @ en Bold y Bold Italic (por su diseño) y el ángulo de Bold Italic, que Font Bakery estima mal desde los contornos (las astas miden 10° a la derecha, como dice la fuente). OTS: OK en los 12 archivos (OTF, TTF y WOFF2). Contornos con sentido correcto en los 8 archivos. Espécimen: `Control_de_calidad/Especimen_Sans_v3601.png`.
> - Para web: `web/PrenzaoSans-Regular.woff2`, `-Italic`, `-Bold` y `-BoldItalic`.
> - La Sans v2.100 (solo Regular) está en `tipografia/historico/fuentes_v2.201/`. Herramientas en `tipografia/herramienta/v3601/sans/`.
> - **Pendiente de Jostin:** Prenzao Condensed (Regular y Bold) del paquete v3.600 queda sin publicar hasta su revisión: es la Display comprimida al 80 % con las astas vueltas a engrosar, y su kerning es el de la Display ×0,8.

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
