# Familia tipográfica Prenzao v2.100 · 2026-12-11

Estado: **vigente (v2.100)**. Reemplaza a la v2.000 y a la v1.300. En la v2.000 Jostin rechazó dos cosas: las minúsculas de Bold perdían la gota, y la Regular tenía terminales en “pepa” y no se veía de la familia. Cifras CONFIRMADAS por código el 2026-12-11.

## Sistema
- Bold y Regular comparten construcción: siluetas tipo pan con cintura, contraformas en **gota** y ranuras abiertas hechas con gota más canal del ancho de la punta, como en la H.
  - Bold usa el molde exacto de la O: 128 × 234,67.
  - Regular usa la gota a escala: ×1,25 en minúsculas, ×1,7 en mayúsculas.
- Grilla de tercios:
  - altura x = 2 tercios (465,33)
  - ascendentes al techo (700)
  - descendentes a 1 tercio bajo el piso (−238,67)
- Astas: Bold 234,67, Regular 150. Sans: monolínea de trazo 84, neutra para texto.

| Estilo | Uso | Glifos | Kerning |
|---|---|---|---|
| Bold | logo, títulos (≥18 pt) | 136 | 8793 pares (2315 de la v1.300 conservados) |
| Regular | subtítulos, producto, empaques (12–36 pt) | 139 | 6884 |
| Sans | texto, menú, app, tickets (7–14 pt) | 138 | 8553 |

## Control de calidad
- Font Bakery (perfil universal): OTF con 0 FAIL y 0 WARN; TTF con 0 FAIL y 5 avisos menores, documentados.
- OTS OK en los 6 archivos.
- Métricas verticales de familia: 960 / −250, iguales en hhea, typo y win.
- Superfamilia «Prenzao»: Regular y Bold enlazadas para negrita; Sans va como estilo aparte.

## Archivos (PC de Jostin)
- Fuentes: `~/Prenzao_Bold_Kit/entrega_final/01_Tipografia/` (con informes de Font Bakery) y `fuente/`. Instaladas en Linux y copiadas a `/sdcard/Download/Prenzao_Fuente/`.
- Código: `herramienta/familia_v2.1/`.
- Archivado en `_obsoleto/`: v2.000 y v1.300.

## Límites
- Las minúsculas de Bold y toda la Regular se generaron por código: bloques, redondeo, cintura y trazado vectorial.
  - Las gotas cerradas son exactas.
  - Las siluetas tienen una precisión de unos 1–2 u y no tienen nodos en extremos garantizados.
  - Falta la aprobación a ojo de Jostin.
- El kerning es automático, sin revisión par por par.
- Sin pruebas en Word, Canva ni InDesign. Solo español.

## Pendiente de Jostin
1. Aprobar a ojo Bold (minúsculas) y Regular.
2. Elegir la licencia.
