# Familia tipográfica Prenzao (versión final, 18-dic-2026)

Familia completa aprobada por Jostin: **Prenzao Bold y Regular v3.605**, **Prenzao Condensed Bold y Regular v3.605** y **Prenzao Sans v3.603** en 4 estilos. Esta carpeta tiene solo los archivos finales. Las versiones anteriores, las herramientas y las rondas de auditoría se quitaron del repo el 18-dic-2026; siguen en el historial de git (cualquier commit anterior a la limpieza).

## Archivos
| Familia | Archivos (.otf y .ttf) | Web (`web/`) | Para qué | Tamaño |
|---|---|---|---|---|
| Prenzao Bold | `Prenzao-Bold` | `Prenzao-Bold.woff2` | logo, títulos, avisos, precios destacados | ≥ 18 pt |
| Prenzao Regular | `Prenzao-Regular` | `Prenzao-Regular.woff2` | subtítulos, nombres de producto, empaques, redes | 12–36 pt |
| Prenzao Condensed | `PrenzaoCondensed-Bold`, `PrenzaoCondensed-Regular` | `PrenzaoCondensed-*.woff2` | las mismas letras de Bold y Regular, angostas, para cuando el texto no cabe a lo ancho | como Bold y Regular |
| Prenzao Sans | `PrenzaoSans-Regular`, `-Italic`, `-Bold`, `-BoldItalic` | `PrenzaoSans-*.woff2` | texto corrido, descripciones del menú, app, tickets | 7–14 pt |

Muestra de la familia: `Control_de_calidad/Familia_Prenzao_crema.png` y `Familia_Prenzao_naranja.png`.

## Cómo instalar
- Computador: doble clic en el `.otf` y luego Instalar.
- Android (CapCut, PixelLab y similares): importar el `.ttf`.
- Web: los `.woff2` de `web/`.

## Diseño
- Bold y Regular: siluetas tipo pan con cintura y contraformas en gota, sobre una grilla de tercios (altura x de 2 tercios, mayúsculas de 3). Regular es la misma construcción con trazo más delgado.
- Condensed: Bold y Regular al 80 % de ancho, con los trazos verticales vueltos a engrosar para conservar el peso. En Condensed Regular, las diagonales de la z y la Z se engrosaron a pedido de Jostin (z 112 u, Z 99 u en el centro).
- Sans: trazo parejo con remates redondos, para leer en tamaños pequeños. Cifras de ancho fijo (594) para alinear precios. Las cursivas son la versión recta inclinada 10°.

## Datos técnicos (medidos el 18-dic-2026)
- UPM 1000. Métricas verticales iguales en hhea, typo y win: 960 / −250, interlineado 0.
- 193 glifos y 194 caracteres por estilo: A–Z, a–z, Ñ, vocales con tilde y diéresis, cifras, puntuación del español, monedas, © ® ™ y signos matemáticos.
- Kerning (pares): Bold y Condensed Bold 14.433; Regular y Condensed Regular 15.858; Sans y Sans Italic 11.057; Sans Bold y Sans Bold Italic 11.265. Ningún par se toca.
- Nombres: familias «Prenzao» (Regular y Bold enlazadas), «Prenzao Condensed» y «Prenzao Sans» (4 estilos enlazados, con tabla STAT). fsType 0 (instalable).

## Control de calidad (`Control_de_calidad/`)
- Font Bakery, perfil universal, corrido el 18-dic-2026 sobre estos mismos archivos: **0 FAIL en todos**.
  - OTF: 0 WARN en las tres familias.
  - TTF: 2 WARN en Bold/Regular y en Condensed (conteo de contornos de la @, por su diseño de anillo) y 3 en Sans (la @ de Bold y Bold Italic, y el ángulo de Bold Italic, que Font Bakery estima mal).
  - Los ERROR son solo la consulta en línea de nombres (namecheck.fontdata.com), que la red de trabajo no deja abrir.
- OTS (validador de Chrome y Firefox): OK en OTF, TTF y WOFF2. Contornos con el sentido correcto en todos.

## Pendiente de Jostin
- Licencia de la fuente.
- Las cifras de Regular son proporcionales (las de Sans son de ancho fijo). Decidir si se dejan así.
