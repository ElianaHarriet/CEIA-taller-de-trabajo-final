# Entrega 12 — correcciones del director (ronda del 13-nov-2026)

**Origen:** comentarios de Martín Galarza (INTA EEA Yuto) sobre la V11.
**Rama:** `entrega12` (desde `main` en `514840d`, que ya incluye el PR #11 de `entrega11`).
**Documento:** 58 páginas (igual que la V11).

## Correcciones aplicadas

| ID | Observación del director | Decisión | Dónde se aplicó |
|---|---|---|---|
| D1 | “es un bosque de Umbral al Chaco, no es Yungas” | Reemplazo total: se elimina toda mención a Yungas | Cap. 1 (§1.1 título y primer párrafo, objetivo general), Cap. 2 (§2.2 y tabla 2.2), Cap. 3 (vuelo), resumen y palabras clave |
| D2 | “revisaría el concepto de grupo subdominante; las categorías forestales son dominantes, codominantes, intermedios y suprimidos” | Renombrar el segundo grupo a **codominante** y describirlo como “dosel general” | Cap. 3, Cap. 4, Cap. 5, Fig. 2.1, Fig. 3.3, Figs. 4.1–4.3 y sus scripts |
| D3 | “CAPA creería que es guayacán y no palo blanco” | **Guayacán** (*Caesalpinia paraguariensis*, Fabaceae) | Cap. 2 (§2.2), Cap. 3 (familias), Cap. 4 (§4.3) |

## Detalle de cada corrección

### D1 — Umbral al Chaco, no Yungas

- §1.1: título “LiDAR e inteligencia artificial para segmentación y clasificación arbórea en el bosque Umbral al Chaco”.
- Primer párrafo: “Los bosques nativos del noroeste argentino… El trabajo se realizó sobre el bosque Umbral al Chaco, un bosque nativo de transición hacia el Chaco semiárido.”
- Objetivo general, §2.2, tabla 2.2 (“Vuelo Umbral al Chaco”), Cap. 3 y resumen: “bosques nativos del Umbral al Chaco”.
- Palabras clave: “bosque nativo, Umbral al Chaco”.
- Verificación: 0 apariciones de “Yungas” en el PDF y en los metadatos.

### D2 — Subdominante → Codominante

- Texto: 23 reemplazos en Cap. 3, Cap. 4 y Cap. 5 (`Codominante`, `codominante`, `Codominantes`, `codominantes`).
- §3.2: “codominante (dosel general, *Aspidosperma quebracho-blanco*, *Anadenanthera colubrina* y *Caesalpinia paraguariensis*)”, antes “estrato intermedio”.
- Figuras regeneradas (mismo tamaño en píxeles, solo cambia el rótulo): `fig2_1_distribucion.png`,
  `fig3_3_distribucion_antes_despues.png`, `fig4_1_error_map.png`, `fig4_2_error_altura_area.png`
  (fig4_3 no contenía el rótulo). Scripts actualizados: `fig2_figuras_distribucion.py`, `fig4_error_figures.py`.

### D3 — CAPA = guayacán

- §2.2: “*Caesalpinia paraguariensis* (guayacán) 14 (29,2 %)”, antes “*Calycophyllum multiflorum* (palo blanco)”.
- §3.2: “mapea cinco especies a **cuatro** familias”; ANCO y CAPA comparten Fabaceae. Se reescribió el párrafo
  que justificaba descartar el nivel de familia (antes afirmaba una relación uno a uno especie–familia).
- §4.3: “un CAPA (guayacán)”.

## Verificación

- Build: 0 errores · `validate_all.sh` ✅ · párrafos > 10 líneas: 0 · `??`: 0.
- 58 páginas · Cap. 1 = 5 · Cap. 2 = 5 · Cap. 3 = 16 · Cap. 4 = 15 · Cap. 5 = 2 → todo dentro de
  `Estructuras Memoria Tecnica.csv`.
- Huecos > 120 pt: solo portada/índices/listas (p3, p6, p7, p10), últimas páginas de capítulo
  (p15, p21, p38) y fin de bibliografía (p58).
- Figuras regeneradas sin cambios de dimensiones, por lo que la paginación se mantiene.

## Ronda del 14-nov-2026 (auditoría y jurados)

**Origen:** auditoría completa del PDF contra `Estructuras Memoria Tecnica.csv`, el
`CHECKLIST.md` y los lineamientos de estilo, más los nombres de los jurados.

### Jurados

Portada, p1: Esp. Ing. María Gabriela Bohórquez Hernández, Esp. Ing. Juan Miguel Chunga
Chunga y Mg. Ing. Bryan Leandro Quiroga Gavilán.

### Correcciones de la auditoría

| # | Hallazgo | Corrección |
|---|---|---|
| A1 | “Charter” en §4.1 | “plan de trabajo” |
| A2 | “performance” en §1.3 | “desempeño” |
| A3 | §2.2 no declaraba la condición de uso de los datos | Párrafo nuevo: titularidad del INTA Yuto, datos crudos restringidos, derivados CC BY 4.0, código MIT y autorización previa del INTA |
| A4 | GeoPackage, GeoJSON y pandas aparecían en Cap. 3 sin presentarse en Cap. 2 | Oración en §2.1 sobre pandas, NumPy y formatos de exportación |

### Decisiones sobre los hallazgos B1–B4

| # | Hallazgo | Decisión |
|---|---|---|
| B1 | §2.3 se titula “Modelos de inteligencia artificial” y el CSV pide “Modelos preentrenados y transfer learning” | **Se mantiene** como está (decisión de la autora del 14-nov): el contenido cubre los modelos sin entrenamiento previo y renombrar el título reabre el índice |
| B2 | §4.2 no remitía a la tabla 1.1 | **Corregido**: §4.2 abre con “La tabla 1.1 del capítulo 1 resume los trabajos revisados en la sección 1.3, y la comparación con ellos admite una lectura limitada por la métrica” (p44) |
| B3 | La Fig. 3.1 decía “features” y “vars estructurales” | **Corregido**: ver el detalle abajo. La observación apuntaba a la figura y afectaba a **dos** diagramas, no a uno |
| B4 | La guía §17.2 listaba anchos viejos | **Corregido**: tabla de excepciones verificada contra los `\includegraphics` de la V12, con las dos figuras a `\textwidth` que faltaban |

### B3 — terminología dentro de las figuras (detalle)

La auditoría atribuyó el hallazgo a la Fig. 3.1, pero los términos en inglés estaban en la
**Fig. 1.2** (`diagBloques`) y la Fig. 3.1 solo los abreviaba. Se corrigieron los dos diagramas:

| Figura | Antes | Después |
|---|---|---|
| Fig. 1.2 (`diagBloques`, p12) | “Extracción de features”, “vector features”, “vars estructurales”, “con especie + vars”, “(métricas, cross-site)” | “Extracción de rasgos”, “vector de rasgos”, “rasgos estructurales”, “con especie + rasgos”, “(métricas, intersitio)” |
| Fig. 3.1 (`fig3_1_pipeline_datos`, p23) | “27 estruct. + 84 RGB”, “= 111 vars” | “27 estructurales”, “+ 84 espectrales”, “= 111 rasgos” |

- `diagBloques` no tenía generador en este repositorio: el `.dot` vivía solo en el plan de trabajo
  (`CEIA-trabajo_final/gestion_de_proyectos/…`). Se agregó `memoria/Figures/diagBloques.dot` como
  copia con la terminología corregida y el PDF se regeneró con `dot`, sin tocar el submódulo
  (guía §17.1: el generador se versiona junto al artefacto).
- El lienzo pasó de 751 × 873 pt a 770 × 873 pt y la Fig. 3.1 de 464 × 498 pt a 464 × 515 pt, por
  el reacomodo de las líneas. La paginación no cambió: siguen 58 páginas y los capítulos arrancan
  en p11 / p17 / p23 / p39 / p55.

### Dos residuos de D2 que la verificación anterior no capturó

La búsqueda de “subdominante” daba 0 porque los restos estaban **abreviados**:

| Dónde | Antes | Después |
|---|---|---|
| Tabla 4.9 (cabecera, p45) | `Dom. a Sub.` / `Sub. a Dom.` | `Dom.→Codom.` / `Codom.→Dom.` |
| Fig. 3.1 (caja Empalme, p23) | “23 Dom / 15 Sub” | “23 Dom / 15 Codom” |

Verificación final: 0 apariciones de “Sub”, “subdominante”, “features” (fuera de nombres de archivo
como `tree_features_with_rgb.parquet`) y “cross-site” en todo el PDF.

La cabecera de la tabla 4.9 se resolvió con flecha y `\footnotesize` en esas dos celdas: con el texto
completo (“Dom. a Codom.”) la cabecera ocupaba dos líneas y, al ganar altura, la tabla desplazaba las
tablas 4.11 y 4.12 y abría huecos de 143 y 229 pt en p47 y p50. Con la flecha entra en una línea y la
paginación del capítulo 4 vuelve a la de la V12 (huecos > 120 pt: los mismos que antes).

## Pendientes

| ID | Pendiente | Por qué | Acción sugerida |
|---|---|---|---|
| P1 | **Merge de la rama del pipeline** | La taxonomía ya está renombrada en `feat/taxonomia-codominante` del subrepo `CEIA-trabajo_final` (3 commits, 137 + 60 tests en verde), pero falta mergearla a `main` | **Sin acción de nuestra parte** (14-nov): queda a cargo de la autora del subrepo. Al mergear, actualizar el puntero del submódulo con un `pull` |
| P2 | **`predictions.csv` desfasado** | `species_predictions/predictions.csv` dice 728 dominante / 1714 codominante; `species_predictions.gpkg`, del que sale el 1062 / 1380 de la memoria, dice otra cosa | Tarea del dev: reejecutar `predict_species` y `export_predictions` con el modelo final y verificar que el CSV y el GPKG coincidan |
| P3 | **Regenerar figuras y tablas del pipeline** | Las figuras de la memoria se generaron traduciendo el rótulo; el pipeline ya emite `Codominante` y `ordenar_clases()` fija el orden | **Sin acción** (14-nov): no afecta a la memoria |
| P4 | **Fecha de portada** | Hoy dice “diciembre de 2026” | La cátedra todavía no fijó fecha; se confirma antes del envío |
