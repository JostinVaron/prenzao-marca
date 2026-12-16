# Brief · cerrar la tipografía Prenzao (16-dic-2026)

Este documento es para la IA que audita la familia Prenzao. Léelo completo antes de mirar las imágenes.

## Cómo trabajamos (3 roles)
| Rol | Quién | Qué hace |
|---|---|---|
| Auditor | Tú (otra IA que ve imágenes) | Mira los especímenes letra por letra y escribe hallazgos en el formato de `AUDITORIA_PLANTILLA.md`. No dibuja ni decide. |
| Decisión | Jostin, diseñador de la marca | Marca cada hallazgo con sí o no. Nada se toca sin su sí. |
| Ejecución | Claude | Aplica solo los hallazgos aprobados, genera las fuentes, corre el control de calidad y sube un espécimen nuevo. |

Cada ronda cubre un grupo de letras. Después de los cambios, la siguiente ronda revisa ese mismo grupo hasta que Jostin lo apruebe, y entonces se pasa al siguiente.

## Estado de la familia v2.100
| Pieza | Estado |
|---|---|
| Prenzao Bold, mayúsculas | **Aprobada.** Es la referencia de la familia: no se cambia. |
| Logo B y la N nueva | Aprobados (la N de la fuente es la misma del logo). |
| Prenzao Bold, minúsculas | Generadas por código, **sin aprobar**. La v2.000 se rechazó porque perdían la gota. |
| Prenzao Regular | **Sin aprobar.** La v2.000 se rechazó por terminales en «pepa» que no se veían de la familia. |
| Prenzao Sans | **Sin aprobar.** Monolínea pensada para texto pequeño (menú, app, tickets). |
| Kerning | Automático, sin revisión par por par. Fuera de esta etapa. |

Lo que Jostin pidió: mayúsculas y minúsculas mejor hechas, que se sientan de la misma familia que las mayúsculas de Bold.

## Criterios de la marca (palabras de Jostin, resumidas)
1. Rellena, redonda y suave. Divertida y a la vez formal. Única y legible.
2. Las contraformas (huecos) tienen forma de **gota de salsa de ajo**.
3. Cero filos y cero ángulos de 90°. Todas las uniones suaves (continuidad G2, «regla Apple»).
4. Idea del **sándwich prensado**: la letra se construye en tercios, como pan, relleno y pan.
5. Asimetrías ordenadas sí; caos no.
6. **Peso visual igual** en todas las letras: primero el peso, después la gota.
7. La gota es una **guía** de curvatura y de forma del hueco, no una pieza que se pega tal cual. Si una unión se lee como esquina o «cuello», está mal aunque la curva sea continua.
8. Pieza repetida = copia exacta (solo traslado, reflejo o giro de 90°/180°). Nada se escala a ojo.
9. Debe competir en fuerza con las grandes marcas de comida rápida sin parecerse a ninguna.

## Medidas de la familia (unidades de fuente, 1000 por em)
| Medida | Valor |
|---|---|
| Techo (altura de mayúscula y ascendentes) | 700 |
| Línea base / piso | 0 / −4 |
| Altura x en Bold y Regular | 465,33 (2 tercios) |
| Altura x en Sans | 500 (medida por código el 16-dic) |
| Descendentes | −238,67 (1 tercio bajo la base) |
| Tercio | 234,67 |
| Gota grande | 128 × 234,67 (base radio 64, punta radio 32) |
| Gota pequeña | 128 × 181,33 |
| Asta de Bold | 234,67 de diseño; la H mide 227–228 a y = 520 |
| Asta de Regular | 150 de diseño; la H mide 137–138 a y = 520 |
| Trazo de Sans | 84 constante |

Las medidas de cada minúscula (avance, márgenes, alto, grosor de trazos) están en `auditoria/medidas_minusculas.md`. Úsalas para dar cifras; no midas «a ojo» en píxeles si la tabla ya tiene el dato.

## Qué mirar (imágenes de `especimenes/auditoria/`)
| Archivo | Qué muestra |
|---|---|
| `grupo_<letras>.png` | El grupo de la ronda en Bold, Regular y Sans, con la H y la O de Bold (verde) como referencia y guías de techo, altura x, base y descendente |
| `<Estilo>_minusculas.png` | Las 27 minúsculas de un estilo (a–z y ñ), una por celda, con su ancho de avance (líneas doradas) |
| `<Estilo>_palabras.png` | Palabras reales del menú y cadenas de espaciado (nnonn, hhohh) a 72, 40 y 20 px |

## Grupos por ronda (en este orden)
| Ronda | Grupo | Por qué juntas |
|---|---|---|
| 1 | n m h u | Arco y asta: si estas quedan bien, el resto hereda |
| 2 | b d p q | Panza con asta y la gota del hueco |
| 3 | a e s | Formas cerradas con terminal o barra |
| 4 | c o g | Redondas y la cola de la g |
| 5 | f t r j i l | Astas con brazo, punto y gancho |
| 6 | k v w x y z | Diagonales |
| 7 | Mayúsculas de Regular y Sans | Solo después de cerrar las minúsculas |
| 8 | Cifras y signos | 0–9, $, %, puntuación |

Bold, Regular y Sans se revisan juntas en cada grupo, para que la familia quede pareja.

## Lo que el auditor NO debe hacer
- Redibujar o inventar letras nuevas desde cero, ni mandar imágenes generadas por IA como propuesta.
- Proponer fuentes ajenas o «parecidas a» otra (ya se rechazaron Fraunces, DM Sans, Titan One y «Prensada Black»), ni copiar rasgos de marcas existentes.
- Tocar las mayúsculas de Bold: son la referencia aprobada.
- Dar cambios vagos («más armónica», «más moderna»). Todo cambio va en cifras: unidades, grosor de asta, altura, rebase (overshoot), margen o ancho.
- Decir que algo «cumple» sin una medida que lo respalde.
- Decidir por Jostin. Si algo depende de gusto, va como pregunta, no como cambio.
- Usar colores fuera de la paleta (`../color/paleta.json`) en cualquier ejemplo.
- Llenar de hallazgos menores: máximo 5 por letra y por estilo, los más importantes primero.

## Cómo entregar la auditoría
1. Responde en el formato de `AUDITORIA_PLANTILLA.md`, en texto (tablas Markdown), sin cambiar las columnas.
2. Jostin pega tu respuesta en su chat con Claude; Claude la guarda en `auditoria/ronda_XX_<grupo>.md`.
3. Jostin llena la columna «Decisión de Jostin». Solo lo marcado «sí» se aplica.

## Archivos útiles del repo
- `../README.md` · resumen de la marca, paleta y logo.
- `NORMAS_Prenzao_Bold_v0.13.md` · construcción de las mayúsculas de Bold (gota, tercios, esquinas, piezas).
- `Familia_Prenzao_v1.300_2026-12-11.md` · familia v2.100 (el nombre del archivo es viejo; el contenido es el vigente).
- `herramienta/familia_v2.1/lc.py` · cómo se generaron las minúsculas por código.
- `../referencias/DIRECCIONES_RECHAZADAS.md` · lo que no se repite.
