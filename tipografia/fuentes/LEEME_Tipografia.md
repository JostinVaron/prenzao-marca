# Familia tipográfica Prenzao v2.100 (11-dic-2026) · Bold v2.200 (16-dic-2026)

> **Bold v2.200 (16-dic-2026):** las 27 minúsculas (a–z y ñ) son las aprobadas por Jostin en las rondas 1 a 6 del Sistema C. Los acentuados á é í ó ú ü y la ı sin punto son copia exacta de las bases aprobadas más la tilde y la diéresis copiadas de Á y Ü (opción B, aprobada por Jostin el 16-dic-2026). Se quitaron los 3407 pares de kerning que tocaban esas 34 letras; quedan 5386 pares entre mayúsculas, cifras y signos. Las mayúsculas, cifras y signos son idénticos a la v2.100 (comprobado glifo por glifo). La v2.100 de Bold está en `tipografia/historico/fuentes_v2.100/`. Lo que dice abajo sobre las minúsculas de Bold es de la v2.100.

| Estilo | Archivo | Para qué | Tamaño |
|---|---|---|---|
| Prenzao Bold | Prenzao-Bold.otf / .ttf | logo, títulos, avisos, precios destacados | ≥ 18 pt |
| Prenzao Regular | Prenzao-Regular.otf / .ttf | subtítulos, nombres de producto, empaques, redes | 12–36 pt |
| Prenzao Sans | PrenzaoSans-Regular.otf / .ttf | texto corrido, descripciones del menú, app, tickets | 7–14 pt |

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
