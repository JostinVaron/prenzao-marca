# MANUAL VISUAL Y SISTEMA DE PLANTILLAS — PRENZAO (v1.0)

**Fuente única de verdad:** `jostinvaron/prenzao-marca` · **Fecha de cierre:** 18-dic-2026  
**Alcance:** Empaques y local, Web, App Móvil, POS/Kiosco, WhatsApp Business, TikTok/Reels y Publicidad impresa/digital.  
**Filosofía:** *Menos es más, pero pulido al milímetro.* Piezas atómicas, limpias y matemáticamente fieles a **Prenzao Bold** y al **Logo P1 (pan espejo)** para que cualquier diseñador, desarrollador o IA ejecute sin improvisar ni alucinar.

---

## 1. Fundamentos Innegociables (ADN Prenzao)

### 1.1 Logo Oficial — Logo P1 (pan espejo)
- Archivo oficial: `logo/Prenzao_Logo_forma_sin_fondo.svg` (`viewBox="0 0 2523.6931 2408.4201"`).
- Zona de respeto perimetral mínima: `234,67 u` por lado.
- Ancho mínimo impreso: `13,9 mm` (offset/digital) · `22,2 mm` (serigrafía/vinilo/bordado).
- Escalado estrictamente uniforme (jamás estirar ni deformar).

### 1.2 Familia Tipográfica Oficial (`tipografia/fuentes/`)
- **Titulares cortos y precios:** `Prenzao Bold` (`Prenzao-Bold.ttf`).
- **Titulares largos (>8 letras), badges y etiquetas UI:** `Prenzao Condensed Bold` (`PrenzaoCondensed-Bold.ttf`).
- **Cuerpo de texto, descripciones y UI secundaria:** `Prenzao Sans` (`PrenzaoSans-Regular.ttf` / `PrenzaoSans-Bold.ttf`).
- **Regla Titular "Prensa":** palabra corta arriba en `Prenzao Bold` + palabra larga abajo en `Prenzao Condensed Bold`.
- **Prohibido:** caer en fuentes rectas genéricas del sistema (Arial, Inter, Roboto, DejaVu). Verificar siempre fuentes incrustadas en PDF con `pdffonts`.

### 1.3 Paleta Calibrada y Reglas Ópticas de Contraste
| Token | Hex | Rol principal |
| :--- | :--- | :--- |
| `naranja_brasa` | `#E65404` | Protagonista · Energía, acento, CTAs, Avatar |
| `espresso_tostado` | `#30261D` | Protagonista · Fondos oscuros, texto principal |
| `crema_ajo` | `#EFDBB4` | Superficie cálida, tarjetas, texto sobre oscuro |
| `crema_pantalla` | `#F7F0E2` | Lienzo digital/impreso cálido (reemplaza el blanco) |
| `dorado_plancha` | `#E1A526` | Destacados, novedades, acentos de sabor |
| `verde_cilantro` | `#006939` | WhatsApp Business, disponibilidad, envío |

**Reglas ópticas cerradas (obligatorias):**
1. **Sobre Naranja Brasa (`#E65404`):** texto y logo van **SIEMPRE en Crema (`#F7F0E2` / `#EFDBB4`)**. **JAMÁS** poner texto en Espresso (`#30261D`) ni Dorado (`#E1A526`) sobre Naranja Brasa (el Espresso sobre Naranja se usa únicamente para formas u ondas gráficas).
2. **Cero blanco puro (`#FFFFFF`) y cero negro puro (`#000000`):** en UI y publicidad las superficies siempre son cálidas (`#F7F0E2`, `#EFDBB4`, `#30261D`) y las sombras llevan tinte Espresso (`rgba(48, 38, 29, 0.08)`).
3. **Cero esquinas a 90° y cero bordes cartoon:** la jerarquía visual nace del contraste limpio entre superficies cálidas, nunca de contornos gruesos ni sombras caricaturescas.

---

## 2. Pilar 1 — Patrones Puros de Gran Marca (Cero Collage)

**Regla de oro:** máximo **1 a 2 motivos por patrón** con aire generoso. Prohibido mezclar logo + frases + cápsulas en una misma trama y prohibidos los mosaicos con aspecto de engranaje.

1. **P1A · Rejilla Sello P1 (2 tintas — Papel antigrasa y cajas):** `Logo P1` en Espresso + `gota_v4` mínima en Naranja Brasa en rejilla escalonada (*half-drop* a `-12°`) sobre `#F7F0E2`. ~65 % aire limpio; legible incluso al arrugar el papel.
2. **P1B · Rejilla Sello P1 (1 tinta Kraft — Bolsas de domicilio y flexografía):** exacta misma geometría en una sola tinta Espresso (`#30261D`) sobre papel kraft natural (`#C9A276`).
3. **P2 · Trama Tipográfica Pura (Envoltura, murales y banners):** únicamente la palabra `PRENZAO` en `Prenzao Bold` escalonada a `-8°` alternando Espresso y Naranja Brasa sobre Crema Ajo.
4. **P3 · Onda Brasa (`ola: cos t - 0.0627 cos 2t`):**
   - *P3A Cinética:* ondas Naranja/Dorado sobre Espresso para laterales de cajas y transiciones de video.
   - *P3B Sutil (10–14 %):* tono sobre tono detrás de menús POS, Web, App y producto 3D libre.
5. **P4 · Tape Prenzao (Cinta de cierre física y marquesina digital):** únicamente 2 elementos por ciclo (`Logo P1` + `separador_punto` + `PRENZAO` o `BIEN PRENZAO`) entre rieles `ola`.

---

## 3. Pilar 2 — Kit Atómico Digital (Web, App Móvil, POS y WhatsApp)

Todos los valores exactos viven en `plantillas/tokens.json` para importar directo a código o prompts.

- **Botones y CTAs (limpios, sin borde):**
  - `capsula_I` (derivada de la `"I"` de `Prenzao Bold` rotada 90°) para acciones cortas de **1–2 palabras** (`PEDIR`, `AGREGAR +`, `VOLVER`).
  - `capsula_O` para acciones largas de **3+ palabras** (`VER MENÚ COMPLETO`, `PEDIR WHATSAPP`).
  - Primario: `#E65404` + texto `#F7F0E2` · Oscuro: `#30261D` + texto `#EFDBB4` · Dorado: `#E1A526` + texto `#30261D` · WhatsApp: `#006939` + texto `#EFDBB4`.
- **Badges de estado (`capsula_I`):** `NUEVO` (Dorado/Espresso), `MÁS PEDIDO` (Espresso/Dorado), `DISPONIBLE` (Verde/Crema), `COMBO` (Naranja/Crema).
- **Tarjetas de Producto (Web / App / POS):**
  - Radio tarjeta `20 px`, radio foto interna `14 px`, base de espaciado `8 px`, área táctil mínima en POS/App `48 × 48 px`.
  - Foto limpia del producto sin marcos forzados ni texto encima de la comida. Sirve por igual para Prenzados, hamburguesas, papas, bebidas y combos.
- **WhatsApp Business:**
  - Avatar 1:1 oficial: círculo `#E65404` + `Logo P1` en `#F7F0E2` respetando zona segura.
  - Stickers de pedido: `marco_O` en `#E65404` + `Logo P1` y texto corto en `#F7F0E2` (`¡YA SALE!`, `¡GRACIAS!`, `BIEN PRENZAO`).
  - Catálogo/respuestas: máximo 3 líneas por ítem + 1 CTA en Verde Cilantro.
- **Divisores individuales:** `ola` para cambio de sección, `goteo_g2` máximo 1 por pantalla (borde de campaña), `separador_punto` y `gota_v4` para categorías inline.
- **Iconografía:** íconos **sólidos rellenos duotono** con el mismo peso grueso y redondeado de `Prenzao Bold`. Prohibidos los íconos genéricos de línea fina.

---

## 4. Pilar 3 — Publicidad, Redes (TikTok / Reels) y Producto 3D Libre

### 4.1 3 Modos Libres de Producto 3D / Fotografía (Anti-Alucinación)
Jamás forzar todos los productos dentro de una misma ventana o ángulo:
1. **Modo 1 · Libre sobre Onda Sutil 12 %:** catálogo, apps, POS y promos rápidas. Cualquier producto en su ángulo más apetitoso.
2. **Modo 2 · Ruptura de Borde (`ola` 3D):** el producto cruza parcialmente una ola de color creando profundidad sin encerrar la comida. Ideal para Prenzados, hamburguesas altas o combos.
3. **Modo 3 · Escena Contextual / Barra (Opcional):** solo para campañas hero del local (ej. pedido saliendo de la barra). Nunca obligatorio.

### 4.2 Kit de Video 9:16 (TikTok / Reels)
- **Zonas seguras:** dejar libre 14 % superior (UI), 18 % derecha (botones) y 22 % inferior (descripción/audio).
- **Subtítulos (2 estilos sin borde cartoon):** *A · Hook* (`Prenzao Condensed Bold` Crema + palabra clave en `capsula_I` Naranja/Crema) y *B · Narración* (`Prenzao Bold` Crema con palabra de sabor en Dorado `#E1A526`).
- **Transición y ritmo:** cortinilla `ola` de `0,35 s`, marquesina `P4 Tape Prenzao`, estructura `0–2 s Hook` → `2–12 s Cortes cada 1,5–2 s` → `Últimos 2 s Logo P1 + 1 CTA`.

### 4.3 Retículas Maestras de Anuncio (1:1 · 4:5 · A6 Print)
Toda pieza publicitaria resuelve exactamente 4 bloques:
1. **Logo P1** arriba con aire limpio.
2. **Titular "Prensa"** (`Prenzao Bold` corto + `Prenzao Condensed Bold` largo).
3. **Producto protagonista (50–60 % del área)** libre, sin texto encima.
4. **1 solo CTA** (o dirección + QR en volante impreso).

---

## 5. Reglas de Copy y Checklist Anti-Alucinación para IA

- **Copy genuino hacia el cliente:** `PRENZAO`, `SAZÓN COLOMBIANO`, `SAZÓN AL MOMENTO`, `HECHO AL MOMENTO`, `BIEN PRENZAO`, `SALSA DE AJO PRENZAO`, `¡YA SALE!`.
- **Nota estrictamente interna de cocina/renders (JAMÁS usar como frase comercial):** el pan del Prenzado va sin marcas de parrilla (liso y dorado uniforme). Nunca escribir *"plancha lisa"* en empaques, volantes ni anuncios.
- **Prompts de producto 3D / fotografía:** sin manos humanas ni personas de fondo, iluminación cálida apetitosa, colores oficiales del sistema, sin bordes cartoon, texto siempre en Crema sobre Naranja Brasa.
