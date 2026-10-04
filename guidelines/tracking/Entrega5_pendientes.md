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

## Decisiones tomadas por la alumna (2026-10-02)

| ID | Asunto | Decisión |
|---|---|---|
| D1 | Número principal del desempeño en grupo ecológico | **Se informa 0,705**, el de la corrida con la semilla 42 fijada de antemano en `params.yaml`. La salvedad por varianza de semillas ya está escrita en §4.2.2: el promedio de las cuatro corridas es 0,682 con desvío 0,037, el umbral se supera en 1 de 3 folds y en 2 de 4 semillas, y el hold-out norte queda en 0,580 |
| D2 | Capítulo 5 | **Fuera del alcance de este bloque.** Sigue con el texto de la plantilla. Antes de la entrega hay que redactarlo: es el único punto que impide entregar tal cual |
| D3 | Términos `precisión` y `sobreajuste` sin definir (C2) | **No se definen.** Decisión de la alumna |
| D4 | `references.bib` con 15 entradas de plantilla sin citar | **Se deja así.** No entran en la bibliografía porque biblatex solo imprime las citadas |
| D5 | Huecos de página | **Se dejan.** p40 (116 pt) y p43 (146 pt) por debajo del umbral de 90 pt que se venía usando; p45 (589 pt) es el cierre del capítulo y se llena al escribir §4.3 |
| D6 | Capítulo 1 §1.4 dice "≤6 clases" | **Se deja así.** No es falso, solo desalineado con el resultado |

## Pregunta abierta para la cátedra

| ID | Asunto | Estado |
|---|---|---|
| Q1 | Corrección: *"puede ser que sea una fuente distinta a la de la plantilla?"* | **Respondida con evidencia:** la fuente es la misma. `MastersDoctoralThesis.cls:205` carga `\RequirePackage{palatino}` en la plantilla y en la memoria, y los `.cls` son idénticos (md5 `d3db1adf`). El cuerpo renderiza `URWPalladioL-Roma` 10.9pt en ambos. Lo que la corrector vio fue que `\textsc` **finge** versalitas escalando Palatino al 80% (8.7pt), por eso las cabeceras parecían otra tipografía. **Resuelto al quitar `\textsc`** |

## Pendiente de contenido (no es de maquetación)

| ID | Ubicación | Pendiente |
|---|---|---|
| C1 | Cap.3 §3.2 | **RESUELTO 02/10** — la definición de macro-F1 se escribió en §4.1 del Cap. 4, que es donde corresponde metodológicamente. Quedan 9 usos en Cap. 3 que se benefician de ella |
| C2 | Cap.4 §4.2.3, §4.2.4 | **Terminos de metrica sin definir en primera mencion**: `exhaustividad`, `precision`, `sobreajuste` y `hold-out` se usan en §4.2 sin definicion. §8 pide definirlos la primera vez. Decidir si se agregan a §4.1 |
| C4 | Cap.4 §4.3 | **Seccion creada, sin redactar.** Debe analizar los casos en que el modelo falla, por tipo de error, patron y causa. Insumo ya verificado en `data/06_reporting/error_analysis/`: `error_report.md` (5 Dominante->Subdominante en la franja norte, tesela (4,3) con 67 % de error), `error_by_tile.csv`, `cv_errors.csv` (38 casos), `error_map.png`, `error_scatter_height_area.png`. Ademas el analisis de Confusion por especie: SCLO<->CAPA, ASQU->CAPA |
| C5 | Cap.4 §4.4 | **Seccion creada, sin redactar.** Debe presentar los ensayos del sistema completo integrado (modelo + capa de uso). Segun el CSV de la catedra: capturas del sistema funcionando, tabla de tiempos de inferencia y resultados en escenarios reales. Aclarar que el alcance excluye despliegue en produccion (Cap.3 §3.4.5) |
| C3 | Cap.3 §3.4.2 | **`fig3_6_sistema` y `fig3_7_inferencia` consecutivas** sin parrafo entre medio (§17, figuras pegadas). Se midio el costo de insertarlo: 47 → 49 paginas y hueco de 218--232 pt en la impresa 36. Se acepta el estado actual por decision propia; la correccion nunca lo senalo |

## Kit de validacion — 02/10/2026

| ID | Cambio | Detalle |
|---|---|---|
| V1 | `guidelines/.tmp/` → `guidelines/scripts/` | Los scripts estaban ignorados por el patron `.*/` del `.gitignore`, con lo que un clon del repositorio no los contenia. Ahora versionados. `validate_all.sh` se autolocaliza con `${BASH_SOURCE[0]}` |
| V2 | `validate_all.sh` cubre los 4 capitulos | Antes `check_italica`, `check_monoespaciado`, `check_decimales`, `check_tablas`, `check_figuras` y `check_parrafos` solo recibian Cap. 1-2, y `check_subseccion` solo llegaba a Cap. 3. Una violacion en Cap. 3 o 4 pasaba inadvertida |
| V3 | Whitelists completadas | `check_italica`: 5 familias botanicas (que §3.1 exige en cursiva) y expansiones de sigla DVC, TIN, SHAP. `check_monoespaciado`: `dropout`, `EarlyStopping`, `sbatch`, `dvc repro` (§19.1). `check_parrafos`: excluye bloques `\lstset{}` y verbatim |
| V4 | Bugs de `audit_chapter.py` | §2 compilaba con `IGNORECASE` marcando lo que esta bien en minuscula; §1 matcheaba "cuando" porque `\w+` absorbe "cu" y casa "ando"; §15 pedia que `.las` **no** llevar `\texttt{}` cuando esa regla fue invertida el 30/09/2026 (regla eliminada); `TEX = sys.argv[1]` solo leia el primer archivo |
| V5 | `audit_chapter.py` fuera del gate | Es lista de revision, no verificador binario. Como gate dejaba `validate_all.sh` permanentemente en rojo. Uso manual por capitulo |
| V6 | `validate_all.sh` unica excepcion | `check_figuras.py` falla en Cap. 3 por C3. Es el unico rojo del kit y esta acceptedo a proposito |

---

*Actualizado: 2026-10-02 — Cap. 4 §4.1 y §4.2 escritos con cifras verificadas contra `CEIA-proyecto_final`. Se crean §4.3 y §4.4 como secciones vacías (C4, C5). V5 sincronizada con el documento de trabajo (49 páginas). Decisiones D1–D6 registradas. C1 resuelto con la definición de macro-F1 en §4.1. Se versiona el kit de validación en `guidelines/scripts/` y se amplía a los cuatro capítulos.*
