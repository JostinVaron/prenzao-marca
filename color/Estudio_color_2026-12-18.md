# Estudio y calibración de color · 2026-12-18

Decisión de Jostin (18-dic-2026): se mantienen **166 C** (Naranja Brasa) y **7506 C** (Crema Ajo); cambian **412 C → Black 4 C** (Espresso), **130 C → 2007 C** (Dorado) y **348 C → 349 C** (Verde). Hoja comparativa: `Estudio_color_2026-12-18.png`.

## Método
- Lab D50 de las bibliotecas Pantone+ Solid Coated V3 y Uncoated V3 (copia de los archivos .acb de Adobe, no Pantone Connect).
- Diferencias en ΔE2000. HEX por conversión Lab → sRGB (Bradford D50 → D65). CMYK con el perfil FOGRA39 (intención colorimétrica relativa), recetas redondeadas.
- Contraste según WCAG.

## Por qué cada cambio
| Color | Antes | Ahora | ΔE entre ambos | Razón |
|---|---|---|---|---|
| Espresso | 412 C | Black 4 C | 5.8 | 412 C es casi gris carbón (croma 4.5); Black 4 C es café de verdad (croma 8.9) y más oscuro. Contraste sobre crema 9.7 → 10.9. A 13.6 del café de Burger King. |
| Dorado | 130 C | 2007 C | 4.6 | 130 C quedaba a 2.3 del amarillo de Burger King (valor aproximado). Sin estucar, 130 se iba a naranja (tono 75° → 64°); 2007 aguanta (78° → 73°). |
| Verde | 348 C | 349 C | 9.0 | 348 C no cabe en pantalla (ΔE 4.2 de recorte) y queda a 5.3 del verde de Subway (#028940). 349 C es el mismo tono más oscuro: cabe en pantalla y en CMYK, queda a 11.6 de Subway y sobre crema sube de 3.6 a 5.0. Se descartó 7731 C por quedar a 2.3 de Subway. |
| Naranja | 166 C | 166 C | 0 | A 10.5 del rojo de Burger King y a 4.9 del naranja de El Corral (valor no oficial). La alternativa 7579 C quedaba a 1.7 de El Corral. |
| Crema | 7506 C | 7506 C | 0 | El más estable entre papeles (C vs U 2.4). La receta CMYK anterior quedaba a 4.7; la nueva a 1.4. |

## Contrastes (HEX nuevos)
Crema/naranja 2.74 (logo y títulos grandes, no texto pequeño) · crema/espresso 10.88 · espresso/dorado 6.77 · crema/verde 5.02.

## Competencia del nicho (información, no asesoría legal)
- En Colombia (Decisión 486 de la CAN) un color aislado no se registra como marca; se protege delimitado por una forma o en combinación. Desde 2021 la SIC pide reivindicar los colores de los logos (por Pantone, RGB, etc.). El riesgo está en la combinación y la imagen del local (Ley 256 de 1996, confusión e imitación), más que en un Pantone suelto.
- Qbano (marca notoria según la SIC): Q amarilla, verde intenso, naranja, verde limón y blanco en locales y empaques (tesis ICESI TG01120). No se consiguieron sus valores exactos.
- Ninguna de las 4 combinaciones del logo junta naranja, amarillo y verde.
- **Propuesta pendiente de aprobación de Jostin** (no es norma todavía): nunca naranja, dorado y verde juntos; verde solo como acento; nada de verde limón.

## Pendientes
- Confirmar si el crema de pantalla `#F7F0E2` (a ΔE 9.7 del 7506 C) es intencional; por ahora se mantiene.
- En papel sin estucar el espresso sale mucho más claro (Black 4 U a ΔE 19.3 del C); pasaba igual con 412 (15.2).
- Recetas solo para FOGRA39 (estucado): no hubo acceso a perfiles de papel sin estucar.
- Los PDF de imprenta se regeneraron cambiando solo colores y metadatos; falta prueba en prensa.
