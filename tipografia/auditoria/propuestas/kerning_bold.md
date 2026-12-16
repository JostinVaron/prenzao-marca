# Propuesta para auditar · kerning de minúsculas de Prenzao Bold v2.200 (16-dic-2026)

> **Reemplazada (16-dic-2026):** esta propuesta quedó sin efecto. La vigente es `pulido_bold.md` (pulido + espaciado + kerning medido con el método IBO).

**Decide:** Jostin. No está en la fuente oficial: `tipografia/fuentes/Prenzao-Bold.otf` sigue sin kerning de minúsculas.

- Hoja: `tipografia/especimenes/auditoria/propuesta_kerning_bold.png` (arriba sin kerning, abajo con la propuesta).
- Fuente para probar: `Prenzao-Bold_kerning_propuesta.otf` y `.ttf` en esta carpeta.
- Todos los pares: `kerning_bold_pares.tsv` (de más apretado a más suelto).
- Código: `tipografia/herramienta/kerning_bold/kerning_minusculas.py`.

## Cómo se calculó
El mismo método de la familia v2.1: se mide el blanco entre cada par de letras cada 10 unidades de alto y se lleva hacia el blanco de n n (99,7 u) o de H H (91,1 u). Nunca deja dos letras más cerca de 36 u (1,1 × el margen de 33 u). Valores redondeados a 5 u; se descartan los menores de 15 u.

Los 5386 pares que ya había entre mayúsculas, cifras y signos no se tocan.

## Qué agrega
| Tipo de par | Pares | Rango |
|---|---|---|
| Total con alguna minúscula | 3962 | −95 a +35 |
| Minúscula con minúscula | 276 | −60 a +30; la mayoría entre −15 y −30 |
| Mayúscula con minúscula | 242 | hasta −90 (T con a, e, o…) |

## Puntos a mirar
- **j:** como ya se sale 28 u a la izquierda, los pares que terminan en j son los más apretados (f j, l j, r j en −60).
- **f:** f a, f g, f q en −55; f o en −50.
- **T y V con minúscula:** T a, T o en −90.

| # | Punto | Decisión de Jostin | Nota de Jostin |
|---|---|---|---|
| 1 | ¿Se aprueba el kerning tal cual, más apretado o más suelto? | | |
| 2 | Pares sueltos que quieras cambiar | | |
