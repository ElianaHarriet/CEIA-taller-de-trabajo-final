# Tracking interno — pendientes entrega 5

> Documento interno. No va al PDF entregable. Registra el estado de los
> comentarios de la corrección de María Carina Roldán (entrega 4).

## Correcciones resueltas (para traza)

| ID | Ubicación | Corrección | Estado |
|---|---|---|---|
| R1 | Cap.3 3.1.5, 3.4.5, Tabla 3.1, 3.1.3 | Separador decimal con coma (19 casos en Cap. 1–3) | resuelto |
| R2 | Cap.1–3, 9 tablas | Fuente de tabla igual a la principal (`\scriptsize` fuera) | resuelto |
| R3 | Cap.1–3, 9 tablas | Cabeceras en frase, sin `\textsc` | resuelto |
| R4 | Cap.3 Tabla 3.5 | Punto solo en celdas de texto, no en numéricas | resuelto |
| R5 | Cap.2 2.2 | Contradicción "datos de terceros" / "propios" | resuelto |
| R6 | Cap.2 2.3 | Renombrar a "Modelos de inteligencia artificial" | resuelto |
| R7 | Cap.2 Fig. 2.1 | Quitar "Detalle con 38 individuos en capítulo 3" | resuelto |
| R8 | Cap.3 3.1 | Quitar redundancia "fuente original está en capítulo 2" | resuelto |
| R9 | Cap.2 2.4 | Mencionar QGIS + entrada bibliográfica `qgis2024` | resuelto |
| R10 | Cap.3 3.1.5, 3.2.2, 3.4.2, 3.4.3, 3.4.5 | Dividir párrafos de más de 8 líneas (11 → 4) | resuelto |
| R11 | Cap.3 §17 | `\FloatBarrier` + `check_rendered.py` (figuras en su subsección) | resuelto |
| R12 | Cap.1–3 | Nombres científicos en cursiva | ya cumplido |
| R13 | Cap.1–3 | Familias botánicas en cursiva junto al binomio | resuelto |
| R14 | Cap.1, Cap.3 | Referencias `INTA2026eea`, `yellowscan2026`, `qgis2024` | resuelto |
| R15 | Cap.1–3 §15 | Extensiones con `\texttt{}` (regla invertida por decisión de la alumna) | resuelto |
| R16 | Cap.1–3 | "trabajo" en lugar de "proyecto", salvo *Project Charter* y "proyecto QGIS" | resuelto |

## Pendientes que requieren decisión

Ninguno abierto. Los que estaban (P1–P3) se resolvieron:

| ID | Ubicación | Pendiente | Resolución |
|---|---|---|---|
| P1 | Cap.1 p15, Cap.2 p17 | Referencia bibliográfica (estación INTA Yuto; herramientas del INTA) | **Resuelto.** Se agregaron `INTA2026eea` y `yellowscan2026` a `references.bib` |
| P2 | Cap.1 1.1, Cap.2 2.2, Cap.3 3.1.1, 3.4.2 | `\texttt{}` en extensiones `.las`/`.laz`/`.shp` | **Resuelto 30/09.** Se invierte §15, §19.2, §11 y `check_monoespaciado.py` |
| P3 | Cap.2 2.2, Cap.3 3.2 | "trabajo" en lugar de "proyecto" | **Resuelto.** Se conserva *Project Charter* y "proyecto QGIS" |

## Pendientes técnicos (falta insumo)

Ninguno abierto.

| ID | Ubicación | Pendiente | Resolución |
|---|---|---|---|
| P4 | Cap.3 Fig. 3.1 y Fig. 3.5 | Decimales con punto **dentro de las imágenes** | **Resuelto.** Ambas regeneradas en Graphviz con coma decimal; el código `.dot` quedó versionado (§17.1) |
| P5 | Cap.3 Fig. 3.1, 3.4, 3.5, 3.6, 3.7 + Cap.1 `diagBloques` | Figuras con Arial/Helvetica/CM embebidos en vez de Palatino | **Resuelto** junto con P4, siguiendo el estilo de `fig3_6_sistema.dot` |

## Pendientes de maquetación — diagnóstico corregido 2026-10-01

**El diagnóstico anterior de esta sección era erróneo.** Atribuía los huecos a figuras "más altas que el espacio restante" y concltaba que había que encogirlas. La causa real es que **un flotante `[htbp]` no se coloca en línea**: LaTeX difiere la ubicación hasta el cierre de página, así que el objeto se va a la página siguiente aunque quede espacio.

Detalle y evidencia en **§17.2 de la guía**.

| ID | Ubicación | Estado |
|---|---|---|
| P6 | Cap.3 Fig. 3.1 | **Resuelto.** Era diferida de `[htbp]`, no tamaño. El hueco era 360pt |
| P7 | Cap.2 Fig. 2.2 | **Resuelto.** Mismo mecanismo; sin cambio de tamaño |
| P8 | Cap.3 Fig. 3.2 | **Parcial.** Quedan 102pt en la p28. `[H]` empeora el total (991pt), así que se deja como está |
| P9 | Cap.3 Fig. 3.5 | **Resuelto.** `[H]` + `0.86` la deja en la página impresa 18, dentro de la banda §17 |

**Comentarios de hueco que quedaban abiertos, estado final:**

| Comentario | Ubicación | Antes | Ahora |
|---|---|---|---|
| #3 | Cap.1, bajo Fig. 1.2 | 353pt | **16pt** |
| #23 | Cap.3, antes de Fig. 3.1 | ~350pt | 55pt |
| #33 | Cap.3, bajo Fig. 3.7 | ~205pt | **22pt** |

**Resultado global:** 45 → 43 páginas. Huecos >90pt en Cap. 3: 4 (888pt) → 2 (513pt). Los dos que quedan son p28 (102pt) y p39 (411pt), que es el cierre normal del capítulo y no fue marcado por la corrección.

## Excepciones a la banda de ancho §17

Dos figuras quedan fuera de 0,85–0.92 a propósito, para cerrar comentarios explícitos de la correctora. Registradas en §17.2 de la guía:

- `diagBloques` (Cap. 1) en 0,62 — cierra el comentario #3
- `fig3_1_pipeline_datos` (Cap. 3) en 0,60 — cierra P6

**No normalizar estos anchos sin releer §17.2**: subirlos reabre los dos huecos de ~350pt.

## Pregunta abierta para la cátedra

| ID | Asunto | Estado |
|---|---|---|
| Q1 | Corrección: *"puede ser que sea una fuente distinta a la de la plantilla?"* | **Respondida con evidencia:** la fuente es la misma. `MastersDoctoralThesis.cls:205` carga `\RequirePackage{palatino}` en la plantilla y en la memoria, y los `.cls` son idénticos (md5 `d3db1adf`). El cuerpo renderiza `URWPalladioL-Roma` 10.9pt en ambos. Lo que la corrector vio fue que `\textsc` **finge** versalitas escalando Palatino al 80% (8.7pt), por eso las cabeceras parecían otra tipografía. **Resuelto al quitar `\textsc`** |

## Pendiente de contenido (no es de maquetación)

| ID | Ubicación | Pendiente |
|---|---|---|
| C1 | Cap.3 §3.2 | **macro-F1 se usa 6 veces y nunca se define ni se justifica**, pese a que el desbalance 23/15 es el eje del trabajo. Se intentó agregar la definición y la justificación del particionado espacial: empeoraba la maquetación (4 huecos nuevos, 887pt → 1358pt), así que se revirtió. **Conviene escribirla en §3.4 o en el Cap. 5**, donde no compite con la paginación |

---

*Actualizado: 2026-10-01 — 35 comentarios de María Carina Roldán sobre la entrega 4, todos resueltos. Se corrige el diagnóstico de maquetación de P6–P9 y se registra la excepción de la banda de ancho §17.2.*
