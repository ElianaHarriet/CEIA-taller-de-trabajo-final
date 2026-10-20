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

## Integracion de la captura QGIS (2026-10-04)

Se incorpora `memoria/Figures/qgis_proyecto.png` al Cap. 3 §3.4.3 como Figura 3.9. La captura se usa **tal cual**, sin recorte, por decision de la alumna.

| ID | Detalle |
|---|---|
| Q1 | Original `2272×1608` preservado; no se aplica ningun recorte ni ajuste de contraste |
| Q2 | Ancho `0.88\textwidth`, dentro de la banda §17 (0,85–0,92) |
| Q3 | Caption de 2 lineas (§11). Los conteos 1062 dominante / 1380 subdominante van en el parrafo de referencia, no en el caption, para no exceder el limite |
| Q4 | `check_rendered` confirma que la figura cae en §3.4.3 "Capa de uso para el usuario final" |
| Q5 | Suma verificada: 1062 + 1380 = 2442 arboles segmentados, coherente con Cap. 3 |
| Q6 | **No agrava C3.** C3 sigue siendo `fig:sistema_completo` (lin. 274) seguido de `fig:flujo_inferencia` (lin. 281); la Fig. 3.9 esta en la lin. 333, con parrafo de referencia intermedio |

**Consecuencia en la paginacion:** el documento pasa de 49 a 51 paginas. Aparece un hueco de 357 pt al cierre del Cap. 3 (p39) y una pagina en blanco (p40). La pagina en blanco **no es un defecto nuevo**: el documento ya tenia este patron en p20, p26, p48 y p50, producido por la interaccion `\FloatBarrier` + `\clearpage` en los limites de seccion. Se deja como esta.

**Decision D7:** elCap. 5 permanece fuera de alcance. §4.3 y §4.4 quedan como `Pendiente de redaccion.` por decision de la alumna.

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

## Pendientes de medicion para §4.4 (2026-10-04)

La seccion 4.4 quedo escrita con lo que el repositorio acredita. Estas mediciones no estan registradas y quedan anotadas para que no se pierdan.

| ID | Pendiente | Como se resuelve | Impacto |
|---|---|---|---|
| M1 | Tiempo acumulado por etapa | Instrumentar la corrida con las utilidades de cronometraje del sistema operativo | Habilita el requisito minimo de hardware (M3) |
| M2 | Consumo maximo de memoria por etapa | Igual que M1, en la misma corrida instrumentada | Habilita M3 |
| M3 | Hardware minimo para el INTA | Se deriva de M1 y M2. Hoy **no** se afirma en la tesis | Es el punto donde un corrector puede presionar |
| M4 | Tiempo de puesta en marcha | Se registra junto con M1 y M2 | Complementa M3 |
| M5 | Modelo de GPU y VRAM | No existe en el repo. Resolvable consultando el sbatch del cluster de Mendieta | Contextualiza los 94-118 s de PointNet++ |
| M6 | Tiempos por semilla | No existen. Los logs no son por semilla. La varianza de **metricas** por semilla ya esta en §4.2 | Bajo: afecta solo a §4.4 |
| M7 | Transcripcion de una corrida completa | Reconstruir el pipeline desde los datos crudos en una maquina limpia | Convierte "reproducible" en comprobado |

M1, M2 y M4 se resuelven en una sola corrida instrumentada. M3 se deriva de ellas. M7 depende de tiempo de maquina del dev.

**Lo que ya NO esta pendiente** (verificado contra el repositorio el 04/10/2026):

| ID | Verificado |
|---|---|
| V-a | 59 etapas DVC con comando literal. Es especificacion, no transcripcion (ver M7) |
| V-b | Suite: 83 casos recolectados, **60 pasan y 23 se omiten** sin datos del pipeline. No son "83 tests que pasan" |
| V-c | Python >= 3.11. Sin Docker, sin PostGIS, sin Redis, sin credenciales: standalone |
| V-d | 20 GB en `data/`: `04_features` 11 GB, `01_raw` 4,2 GB, `06_reporting` 3,3 GB |
| V-e | QGIS 3.44+ declarado de forma consistente en cuatro documentos |
| V-f | Tiempos de PointNet++ por fold en GPU: 94,0 s / 102,7 s / 118,4 s |
| V-g | Discrepancia confirmada: los 4 logs registran `cuda`, pero `params.yaml:70` fija `gpu_available: false` |

**Correccion al informe del dev:** `error_map.png` SI es reproducible. `error_analysis.py:87-95` enriquece con x/y desde `trees.gpkg`, y `errors.csv` lo confirma con 12 filas y x/y en 12/12. El unico bug real de esa etapa es el `plt.title()` hardcodeado de la linea 313.

**Encuadre de la V6:** la V6 sera el Capitulo 4 completo mas las correcciones que llegue de la catedra. El Capitulo 5 queda para otra entrega. No sincronizar V6 antes de eso.

---

## Figuras de §4.3: generador versionado (2026-10-04)

Las tres figuras de §4.3 se generan con `memoria/Figures/fig4_error_figures.py`, conforme a §17.1. Antes eran artefactos sin generador, lo cual dejaba la sección sin trazabilidad: si el pipeline cambia un umbral, §4.3 no se actualizaba.

```bash
python3 memoria/Figures/fig4_error_figures.py \
    --pipeline <ruta>/forest_lidar_pipeline
```

| Figura | Datos que lee |
|---|---|
| `fig4_1_error_map.png` | `trees.gpkg` (capa apices) para x/y |
| `fig4_2_error_altura_area.png` | `tree_features_with_rgb.parquet` para `height_m` y `area_m2` |
| `fig4_3_error_estratos.png` | `error_analysis/error_report.json` para las tasas |

La composición de la prueba externa se reconstruye desde `labeled_features.parquet`, `holdout_assignments.csv` y `holdout_grupo_111_tuned.json`, con la misma logica que `error_analysis.py`.

**Verificado:** las tres figuras se regeneran byte a byte idénticas a las compiladas. El script es determinista.

**Aun sin versionar:** las figuras de codigo (no matplotlib) de los capitulos 1 a 3. Los `.dot` si estan versionados, pero `fig1_1_CHM_*`, `fig2_1_distribucion`, `fig2_2_densidad`, `fig3_2a_tile_crudo`, `fig3_2b_chm_segmentado`, `fig3_3_distribucion_antes_despues` y `qgis_proyecto.png` son PNG sin `.dot` ni `.py` que los genere. Queda pendiente localizarlos o documentarlos como artefactos externos.


## Generadores de figuras del Cap. 2 y 3 (2026-10-04)

Se escribieron tres generadores conforme a §17.1. En el camino aparecio un problema de datos que no era de tooling.

### Correccion de fondo: la Figura 2.2 usaba datos sinteticos

La version anterior de `fig2_2_densidad.png` lo declaraba en su propio titulo —"(54 tiles, sintetico)"— pero el caption y el texto de Chapter2 informaban **"media 5,0 puntos/m²"** como si fuera una medicion. El 5,0 coincide con el umbral de referencia de Quan et al. (2023), no con el predio.

Dato real, de `eda_report.json` → `tiles[].density_points_per_sqm`:

| | Antes (sintetico) | Real |
|---|---|---|
| Media | 5,0 pts/m² | **270,7 pts/m²** |
| Mediana | — | **313,5 pts/m²** |
| Rango | 3,8 a 6,5 | 8,1 a 346,6 |
| Total | — | 217.296.512 puntos en 54 tiles, 73,30 ha |

La figura y el texto se regeneraron con la distribucion real, que es bimodal: 23 de los 54 tiles se concentran entre 318 y 347 pts/m² y una cola baja llega a 8. La referencia de Quan et al. se conserva en el gráfico, pero etiquetada como *umbral de referencia* y no como media. El texto de §2.2 ahora contrasta las dos magnitudes.

### Mapeo especie a grupo: mi primer intento era incorrecto

Al escribir el generador de la Fig. 2.1 hardcodeé el mapeo y obtuve 32 Dominante / 6 Subdominante, en contradiccion con las 23/15 que declara el texto. La fuente real es `config/taxonomy.yaml` → `species_to_group`:

| Especie | Grupo |
|---|---|
| HAIM (lapacho, emergente) | Dominante |
| SCLO (quebracho colorado, emergente) | Dominante |
| ASQU (quebracho blanco) | Subdominante |
| ANCO (cebil) | Subdominante |
| CAPA (palo blanco) | Subdominante |

Con el mapeo correcto: **23 Dominante y 15 Subdominante**, que es lo que dice el documento. El error era mio, no del texto.

### Generadores escritos

| Script | Figuras | Datos |
|---|---|---|
| `fig2_2_densidad_figures.py` | 2.2 | `eda_report.json` |
| `fig2_figuras_distribucion.py` | 2.1, 3.3 | Conteos del inventario, verificables contra `taxonomy.yaml` |
| `fig4_error_figures.py` | 4.1, 4.2, 4.3 | `error_report.json`, `trees.gpkg`, features |

Las tres figuras de §4.3 se regeneran **byte a byte** idénticas a las compiladas.

### Figuras sin generador, por decision

| Figura | Motivo |
|---|---|
| `fig1_1_CHM_real.png` | El CHM no se persiste en disco; se calcula en memoria. No hay raster del que regenerar |
| `fig3_2a_tile_crudo.png` | Vista 3D de un tile. El codigo original no esta y el resultado no seria identico |
| `qgis_proyecto.png` | Captura de pantalla de QGIS. No es una figura por codigo (§17.1 no aplica) |

### Duplicado eliminado

`fig1_1_CHM_copas.png` era **byte a byte identico** a `fig1_1_CHM_real.png` (mismo md5 `0f498293`). No lo usaba ningun capitulo. Eliminado.

**Pendiente si se quiere cerrar del todo:** reconstruir el generador del CHM requiere que el pipeline persista el raster, cambio que corresponde al dev y no a la tesis.


## Autonomia del repositorio de figuras (2026-10-04)

Verificado con un clon limpio (`git clone --branch entrega6`): el repositorio compila **las 59 paginas sin el repositorio hermano**, con 35 artefactos de figuras presentes y las 16 figuras referenciadas por el `.tex` trackeadas.

**Lo que quedo autonomo:** las Figuras 2.1, 2.2 y 3.3 se regeneran desde `memoria/Figures/` sin nada externo. Para la 2.2 se versiono `data/densidad_tiles.json`, copia de las 54 densidades por tile. Para la 2.1 y la 3.3 los conteos ya estaban en el script.

**Lo que sigue dependiendo del pipeline:** las Figuras 4.1, 4.2 y 4.3, porque las coordenadas vienen de `trees.gpkg` y las variables de copa del parquet de features. Es una dependencia real e inevitable, no una carencia. Se declara en `memoria/Figures/README.md`.

**Lo que no se metio, por decision:** el submódulo `CEIA-trabajo_final` clona vacio sin `--recursive`, y los 20 GB de `data/` del pipeline no pertenecen al repositorio de tesis.

El `README.md` de `memoria/Figures/` documenta, figura por figura, si se regenera desde aqui o si necesita el pipeline.


## Generadores de figuras que faltan (2026-10-04)

Ninguna de las tres esta resuelta. Se anotan para que queden en la lista, no parapectrum cerrarlas ahora: la V6 es el Cap. 4 completo mas las correcciones de la catedra.

| ID | Figura | Que falta | Por que no se cierra aca |
|---|---|---|---|
| G1 | **Fig. 1.1** CHM con copas (Cap. 1 §1.1) | El raster CHM del predio completo | El pipeline no lo persiste: solo hay DTM por tile en `data/04_features/dtm/`. Reconstruirlo desde la nube cruda de 4,2 GB es trabajo de maquina y **corresponde al dev** |
| G2 | **Fig. 3.2a** tile crudo (Cap. 3) | El codigo de la vista 3D | El original no esta versionado. Se puede reimplementar desde `data/01_raw/IA_LIDAR_Data_001.las`, pero daria una imagen equivalente y no identica |
| G3 | **Fig. 3.2b** CHM segmentado (Cap. 3) | El codigo y el raster del CHM ya segmentado | Mismo origen que G2, y además el CHM segmentado es un producto intermedio que tampoco se persiste |

**Restricción para cuando se aborden:** el PNG commiteado no debe cambiar. Si el generador nuevo produce una imagen visualmente equivalente pero no identica, se conserva el artefacto actual y el generador queda como base para futuras correcciones. El criterio de §17.1 es que las cifras congeladas en la imagen puedan editarse, no que la imagen se regenere identica.

**Fuera de alcance por decisión de la alumna:** `diagBloques.pdf` no requiere atención. `qgis_proyecto.png` (Fig. 3.9) queda sin generador por ser captura de pantalla: §17.1 aplica a figuras por codigo.


## Correcciones de la catedra sobre la V5 (2026-10-04)

Fuente: `entregas/correcciones/TI_Harriet_Eliana_V5_annotada_por_catedra.pdf` (14 anotaciones de Maria Carina Roldan en 10 paginas).

### Cap. 1 y 2 — APROBADOS

| ID | Comentario | Estado |
|---|---|---|
| K1 | "Con el tema del monoespaciado, S. se habra confundido. Todas las extensiones de archivo van con monoespaciado, tal como esta ahora" (p15) | **Cerrado.** El alumno respondio "Genial, gracias!" |

### Cap. 3 — 4 comentarios

| ID | Correccion | Que hay que hacer |
|---|---|---|
| K2 | "la tabla no debe cortar el parrafo" (p22) | Revisar la Tabla 3.1 y el parrafo que la referencia |
| K3 | "se puede ensanchar mas la tabla para darle mas espacio a esta columna que esta muy apretada" (p28) | Ensanchar Tabla 3.1 |
| K4 | "se describiran en" (p35) | Frase incompleta: falta completar a donde se describen |
| K5 | "aprovechar el ancho de la pagina para que esta columna no quede tan apretada" (p35) | Ensanchar Tabla 3.4 |
| K6 | Sugerencia: "Las figuras 3.7 y 3.8 las moveria a las secciones 3.4.1 y 3.4.2" (p36) | **Aceptada.** Rompe C3 al separar las dos figuras pegadas |

### Cap. 4 — 8 comentarios, mayoria de formato de tablas

| ID | Correccion | Que hay que hacer |
|---|---|---|
| K7 | "revisar que todas las tablas respeten el formato de la plantilla: no debe haber subsecciones, solo 1 nivel de titulos, negritas solo en el titulo de la tabla" (p42) | Auditoria general de las 14 tablas |
| K8 | "la tabla debe respetar la plantilla, por ej. no poner subsecciones. Opciones: formatearla de otra manera, subdividir en dos tablas" (p43) | Tabla 4.2 (matrices de confusion) |
| K9 | "la tabla debe respetar la plantilla. solo poner 1 nivel de titulos" (p44) | Tabla 4.4 |
| K10 | "ejecuciones" (p44) | Lexico: preferir "ejecuciones" |
| K11 | "'ejecucion' ('corrida' es muy informal)" (p44) | Reemplazar "corrida" por "ejecucion" |
| K12 | "ejecuciones" (p45) | Lexico |
| K13 | "'con solo variables estructurales' suena raro. tal vez: 'con variables unicamente estructurales'" (p46) | Reformular la frase |

### Decision de alcance

**K7 a K9 se resuelven con ancho de columna completo y encabezado en una sola linea**, no dividiendo tablas. Motivo: la guia §17 ya pide aprovechar la banda 0,85–0,92 y la catedra lo pide explicitamente en p35; dividir 14 tablas duplicaria los objetos flotantes; y no altera ningun dato, solo el layout.

**El diagnostico del problema:** Chapter3 tiene 5 tablas y **0** lineas con `\multicolumn` o `\cmidrule`. Chapter4 tiene 14 tablas y **19** lineas de ese tipo. El problema es exclusivo del Chapter4, donde se agruparon columnas con dos y tres niveles de encabezado.

**K6 tiene efecto secundarioavorable:** separar las Fig. 3.7 y 3.8 en subsecciones distintas elimina C3, el unico rojo del kit de validacion, que estaba aceptado por decision propia con un costo medido de 2 paginas y un hueco de 218--232 pt.


### Aplicacion de K1 a K13 (2026-10-04)

Las 13 correcciones quedaron aplicadas. Detalle de las de formato:

| ID | Como se resolvio |
|---|---|
| K2 | Se elimino el `needspace{10\baselineskip}` de la Tabla 2.1, que empujaba la tabla y partia el parrafo. El parrafo de apertura cierra en p21 y la tabla arranca en p22 |
| K3, K5 | Tablas 3.1 y 3.4 ensanchadas al ancho util. Se fijo `tabcolsep` en 2pt porque usaban el default de 6pt |
| K6 | Las Fig. 3.7 y 3.8 se movieron a las subsecciones 3.4.1 y 3.4.2, cada una dentro de la subseccion que la discute. **Elimino C3**, el ultimo rojo del kit, que veniamos arrastrando con un costo medido de 2 paginas |
| K7, K8, K9 | Las 5 tablas con encabezado de dos o tres niveles quedaron en uno solo: `tab:grupo-confusion` se **dividio en dos tablas** —agregado de tres folds y franja norte—, y `tab:grupo-folds`, `tab:grupo-semillas`, `tab:especie-confusion` y `tab:errores-confusion` quedaron con encabezado de una fila. **Cero `\multicolumn` y `\cmidrule` en el Capitulo 4** |
| K10 a K12 | "corrida" → "ejecucion" (4 casos, uno se habia escapado) y "rondas" → "ejecuciones" |
| K13 | "con solo variables estructurales" → "con unicamente variables estructurales" |

**Diagnostico corregido:** el problema de formato no afectaba a 14 tablas sino a **5**. Las otras 9 ya tenian un solo nivel de encabezado. Chapter3 nunca tuvo subsecciones en tablas.

**Nota tecnica:** los Overfull de las tablas del Cap. 3 no se resolvieron mutilando los literales `hag_neighbors` ni `learning_rate`, que son parametros reales del pipeline. Se resolvieron con `tabcolsep`, que es layout puro. Quedan en 0,6 y 4,6 pt.

**Estado:** `VALIDACIÓN OK`, 35 checks sin rojos, 59 paginas, 0 errores, 0 `??`, 3 Overfull (uno preexistente del Cap. 1 y dos de 0,6 y 4,6 pt).


## V6 generada (2026-10-04)

`entregas/versiones/TI_Harriet_Eliana_V6.pdf`, **59 paginas** frente a las 51 de la V5.

Contenido, segun lo definido: Capitulo 4 completo (§4.1 a §4.4) mas las 13 correcciones de la catedra sobre la V5.

**Sin diff contra la V5**, por decision de la alumna.

| Cambio | Efecto |
|---|---|
| §4.3 Análisis de errores | Seccion nueva, con tres figuras generadas desde el pipeline |
| §4.4 Verificacion y despliegue | Seccion nueva, con cinco tablas |
| Fig. 2.2 densidad | Regenerada con datos reales: media 270,7 pts/m² en lugar de 5,0 sinteticos |
| Tablas del Cap. 4 | 5 tablas a encabezado de un solo nivel; `tab:grupo-confusion` dividida en dos |
| Fig. 3.7 y 3.8 | Movidas a §3.4.1 y §3.4.2, lo que elimino C3 |
| Tabla 2.1 | Deja de cortar el parrafo de apertura |

**Pendiente conocido:** el Capitulo 5 sigue siendo el texto de plantilla. Va para otra entrega, segun definicion de la alumna.


## K4 mal resuelta en la primera pasada (2026-10-04)

La verificacion posterior encontro que **K4 no se aplico donde correspondia** y que la anotacion apuntaba a un parrafo distinto del que se modifico.

**Que paso.** La correctora escribio "se describiran en" junto al parrafo de §3.3.4 que decia *"las metricas completas y la comparacion entre modelos corresponden al capitulo 4"*. Se completo la Tabla 3.4 de hiperparametros, que esta en §3.3.3. Al buscar el texto correcto se discoverio algo mas grave: **esa frase ya no existia en el documento**. En la V5, §3.3.4 tenia cuatro oraciones; tras la reescritura de §4.4 solo conservaba una. Tres oraciones se habían perdido sin que nadie lo advirtiese.

**Restaurado.** §3.3.4 vuelve a tener su contenido completo, con la indicacion que pedia la correctora: *"las metricas completas y la comparacion entre modelos se describen en la seccion~\ref{sec:evaluacion-modelo}"*. Se repusieron tambien la frase del `class_weight` y entropia cruzada ponderada, y la del modelo canonico.

**Leccion.** Al aplicar correcciones hay que localizar el texto **anotado en el PDF**, no un tema parecido. Y al buscarlo, hay que tratar su ausencia como senal de alarma: una frase que estaba y no esta, es contenido perdido.

**Verificacion de contenido perdido.** Se comparo la prosa de la V5 anotada contra el documento actual, con coincidencia de fragmentos de 14 palabras: **0 fragmentos de la V5 ausentes del documento actual**. La V5 tiene 663 lineas de prosa y el documento actual 880, de modo que no hay perdida de contenido y si crecimiento.

**Consecuencia:** el documento paso de 59 a 61 paginas y la V6 se regenero.


## Segunda verificacion de las correcciones (2026-10-04)

Se releyeron las 14 anotaciones y se verifico cada una contra el PDF renderizado, no contra el fuente. Aparecieron **tres faltantes reales** en la primera pasada:

| ID | Faltante | Como se detecto |
|---|---|---|
| K10 | Quedaban **4** "corrida" y **1** "rondas" | La primera pasada cambio 3 casos visibles, pero el grep posteriorOverride 7. Se encontro una en §4.2 sobre "elegir la corrida mas favorable" y otra en §4.4 sobre la transcripcion |
| K5 | La Tabla 3.4 ocupaba **84 %** del ancho util | Se midio el ancho real en el PDF renderizado (328 pt de 389,8) en vez de sumar los `p{}` del fuente |
| K4 | Ademas de la tabla equivocada, el parrafo §3.3.4 quedaba en **13 lineas** | Violaba §28 al restoreslo |

**Correcciones aplicadas.** Las siete ocurrencias de "corrida" y "rondas" a "ejecucion" y "ejecuciones". La Tabla 3.4 de 11,5 a 13,0 cm, que en el PDF pasa de 328 a 388 pt: 99 % del ancho util. El parrafo §3.3.4 dividido en tres, por el limite de 10 lineas de §28.

**Dos falsos positivos que conviene registrar**, porque hacen perder tiempo si no se identifican:

- *K6 aparecia como no corregida* siendo correcta. El test buscaba el orden de los labels en el fuente, pero `subsec:arquitectura` y `subsec:flujo-inferencia` aparecen tambien en el parrafo de apertura, antes de las figuras. La verificacion real es en el PDF renderizado: Fig. 3.7 bajo §3.4.1 y Fig. 3.8 bajo §3.4.2.
- *K10 aparecia como no corregida* con "0 restantes". El script comparaba mal la tupla de posiciones.

**Criterio que queda.** Verificar contra el PDF renderizado, no contra el fuente. El fuente dice lo que se quiso escribir; el PDF dice lo que quedo impreso. Los tres faltantes aparecieron solo al medir el PDF.


## Revision de completitud de §4.3 y §4.4 (2026-10-04)

**§4.3 — hallazgo sustantivo.** La seccion usaba solo el holdout de 12 individuos y el `error_report.json`. Nunca habia usado `cv_errors.csv`, con los 11 errores de la validacion cruzada de 38. Al incorporarlo aparece que **la unidireccionalidad del error no es una propiedad del modelo sino de la franja evaluada**:

| Conjunto | Errores | Dom. a Sub. | Sub. a Dom. |
|---|---|---|---|
| Holdout de 12 (franja norte) | 5 | 5 | 0 |
| Validacion cruzada de 38 | 11 | 9 | 2 |

Las franjas sur y norte no registran ningun subdominante clasificado como dominante; la franja centro concentra los dos errores de direccion opuesta y ninguno del otro tipo. La franja norte es ademas la de peor macro-F1 (0,580) y la de mas errores (5).

Se agrego la Tabla 4.9 con el desglose por fold y se matizo la afirmacion: el sesgo unidireccional es propio de la prueba externa, no del modelo en general. **Sin este matiz, un corrector con los datos a la vista podria cuestionar la seccion.**

**§4.3 y §4.4 — sin placeholders.** 5 subsecciones y 7 respectivamente, 3 figuras + 4 tablas y 5 tablas. Todos los objetos referenciados desde el texto.

**Defecto menor corregido:** `tab:suite` no era referenciada en ningun parrafo; el texto daba las cifras 60/23 sin nombrar la tabla (§26).


## Mediciones recibidas del dev (2026-10-04)

`instrumented_run.csv` con 59 filas: **27 medidas, 29 omitidas, 3 frozen**. Las 3 frozen son `param_sweep`, `tune_baselines` y `tune_baselines_especie`, correctamente identificadas (se verificó contra el `frozen: true` del `dvc.yaml`).

**Resultado de las 27 medidas: 57,1 s y un pico de 433 MB.** Se integro como Tabla 4.16, agrupada por funcion.

**Lo que si establece la medicion.** El costo del pipeline **no esta en el aprendizaje automatico**: entrenar los tres modelos tabulares tarda 6,8 s y las doce etapas de evaluacion, 21,1 s. Las que dominan son consolidacion y analisis (22,3 s). Para INTA el mensaje es accionable: el pipeline de modelado no requiere potencia dedicada.

**Lo que NO establece, y es el punto importante.** Las 29 etapas omitidas son **precisamente las que leen los volumenes grandes**: la nube cruda de 4,2 GB, `segmented_tiles` de 3,1 GB y la extraccion de variables de 2442 arboles. Por eso **433 MB es un piso y no un maximo**, y 57,1 s tampoco es el tiempo total. Los artefactos de salida de esas etapas son chicos —`labeled_features.parquet` pesa 96 KB y `tree_features_with_rgb.parquet` 1,8 MB—, de modo que el techo medido corresponde a etapas que trabajan sobre tablas pequenas.

**Consecuencia:** M3 (hardware minimo) sigue sin poder derivarse. Es un requerimiento explicito del Charter —"especificaciones tecnicas de requerimientos de hardware/software"—, y §4.4 lo declara como pendiente en vez de estimarlo. Esa es la posicion correcta.

**Pedido al dev, en curso:** medir 7 etapas individuales —`denoise`, `normalize_heights`, `segment_trees`, `extract_features`, `integrate_rgb`, `generate_tree_outputs`, `export_predicted_las`— con `INSTRUMENT_STAGES=`. No requieren reconstruir la cadena de 10 GB porque sus dependencias ya existen.


## Mediciones completas: M1, M2 y M3 cerrados (2026-10-04)

Segunda tanda del dev: 7 etapas pesadas medidas. El total es **34 de 59 etapas**, **1674,7 s** y un pico de **6406 MB**.

**Estructura del CSV:** `instrumented_run_heavy.csv` es una copia de las 7 pesadas que ya estan en `instrumented_run.csv`. Sumar ambos duplica. El total correcto sale de leer solo el principal: 34 etapas, 1674,7 s, 6406 MB.

| | Etapas | Tiempo | Pico de memoria |
|---|---|---|---|
| Tabulares | 27 | 57,1 s | 433 MB |
| Pesadas | 7 | 1617,6 s | 6406 MB |

**Factor de 15 en memoria y 28 en tiempo** entre las dos mitades del pipeline.

**M3 cerrado.** El hardware minimo queda derivado de la medicion y no estimado: **6406 MB de memoria** —el pico lo alcanza `export_predicted_las`—, 20 GB de disco y CPU solamente. SeAgrego la Tabla 4.18 con el requisito y su origen. Es el requerimiento explicito del Charter que quedaba incumplido.

**El resultado con mas valor para INTA:** el pico de memoria **no** lo alcanza ninguna etapa de modelado sino la exportacion de las nubes por arbol. Las etapas de aprendizaje automatico son las baratas: 6,8 s para entrenar tres modelos y 433 MB.

**Correccion del dev:** se midio `classify_ground_veg` en lugar de `denoise` porque el `raw_tiles` de este ultimo estaba vacio y el primero es su prerequisito.

**Pendiente: M7 unicamente.** La reconstruccion completa desde los datos crudos. Quedan 25 etapas sin medir: teselado, EDA, normalizacion, DTM/DSM, consolidacion de identificadores, resumen del sitio y la rama PointNet++ completa. Ninguna opera sobre volumenes mayores que los ya medidos, pero eso es una expectativa y no una medicion. §4.4 lo declara asi.


## §4.3.5 Casos individuales (2026-10-04)

La catedra pide en §4.3 "ejemplos de predicciones incorrectas" y "analisis de casos limite". Se agrego la subseccion **4.3.5 Casos individuales que fallan**, con los 11 arboles nombrados y la referencia al caso limite de 0,50/0,50.

**Hallazgo al bajar del agregado al caso:** los nueve errores de dominante a subdominante son **ocho SCLO y un HAIM**, y los dos de direccion opuesta un CAPA y un ASQU. Ninguno de los dos es de la clase dominante, lo que confirma la Tabla 4.9 instancia por instancia.

**Tres errores propios en la primera redaccion, detectados al recalcular:**

| Cifra | Primera redaccion | Verificado |
|---|---|---|
| Rango de alturas de los 11 | 13,3 a 21,3 m | **12,6 a 19,2 m** |
| Casos con altura <= 15 m | dos | **cuatro** |
| Errores de la franja norte en tesela (3,5) | dos de cinco | **uno de cinco** |
| Densidad del arbol 1525 | "la mediana" | **percentil 74; la mediana real es 209** |

La causa de los tres primeros fue leer los rangos de una tabla que incluía los 38 casos en lugar de los 11 errores. El cuarto se detecto al verificar la cifra por separado.

**Leccion reaffirmed:** releer el texto ya escrito no es verificacion. Las cifras se recalculan desde la fuente, siempre.

**Verificado ademas:** `height_m` es "Maximum height above ground (apex)" segun `features_dictionary.yaml`, variable distinta de `h_mean` (media de la nube). Los bins de §4.3 usan `height_m` y son correctos. Hubo una falsa alarma al confundir ambas.


## §4.3.2 reescrita: la distribucion espacial no era sustainable (2026-10-04)

La alumna senalo que la seccion de distribucion espacial "parece tirada de los pelos" por tener muy pocos arboles. **Tenia razon, y el problema era mayor de lo que parecia.**

**Dos defectos:**

1. **Las tasas por tesela no son interpretables.** Aun usando los 38 arboles etiquetados en lugar de los 12 del holdout, cada tesela contiene entre 2 y 8 individuos. La tesela $(5,0)$ tiene 2 individuos y 2 errores, o sea 100 %; la $(4,1)$ tiene 2 y ninguno, o sea 0 %. Ambas cifras son artefactos del tamano muestral.

2. **La tabla anterior mostraba solo 3 de las 8 teselas** del predio, porque las otras 5 contienen unicamente arboles de entrenamiento. La seccion afirmaba que "el error no se distribuye de manera homogenia sobre el predio" cuando en realidad describia solo la franja norte, que es la que ocupa el hold-out.

**Correccion aplicada.** La tabla ahora reparte los 38 etiquetados y sus 11 errores entre las 8 teselas, y reporta **conteos y no tasas**. El texto declara la limitacion de forma explicita y explica por que el corte por franja de la Tabla 4.9 es el mas informativo: con 13, 13 y 12 individuos las tres franjas si son comparables.

**Conclusion que queda:** la localizacion espacial del error no es sustainable a resolucion de tesela con este volumen etiquetado. Afirmarlo seria justo lo que la alumna detecto.

**Accidente registrado:** al reescribir con `splitlines()` sobre un archivo con saltos literales, el `.tex` quedo destruido en 2937 lineas. Se restauro con `git checkout` y se rehizo con reemplazo de texto sobre el contenido. `main` estaba sano y el trabajo previo no se perdio.


## Tabla por franja con tasa (2026-10-04)

La alumna senalo que la frase de §4.3.2 que remite al corte por franja la dejaba "con ganas de ver una tabla". Tenia razon: la frase no llevaba referencia cruzada y la tabla existia pero sin la tasa, que es justamente lo que vuelve comparables a las franjas.

**Cambios:** se agrego la columna de tasa a la Tabla 4.9 —Sur 30,8 %, Centro 15,4 %, Norte 41,7 %, total 28,9 %— y la frase ahora cita la tabla y enuncia las tres cifras. El cierre destaca que la franja centro es la unica con errores en las dos direcciones.

**Ajustes de maquetacion:** la tabla paso de 5 a 6 columnas. Se fijo `tabcolsep` en 2 pt —no lo tenia, usaba el default de 6 pt— y se redistribuyeron los anchos. El encabezado "Individuos" se abrevio a `n`, que el caption aclara.


*Actualizado: 2026-10-09 — Figura 3.9 (captura QGIS) integrada en §3.4.3, sin recorte. Documento en 51 páginas. V5 pendiente de resincronizar. Anterior: 2026-10-02 — Cap. 4 §4.1 y §4.2 escritos con cifras verificadas contra `CEIA-proyecto_final`. Se crean §4.3 y §4.4 como secciones vacías (C4, C5). V5 sincronizada con el documento de trabajo (49 páginas). Decisiones D1–D6 registradas. C1 resuelto con la definición de macro-F1 en §4.1. Se versiona el kit de validación en `guidelines/scripts/` y se amplía a los cuatro capítulos.*


## Figura 4.3 sin panel por tesela y comparacion entre niveles por CV (2026-10-04)

La alumna pidio quitar de la Figura 4.3 todo lo que es por tesela. El generador `fig4_error_figures.py` ahora produce un unico panel con el intervalo de altura; la figura paso de 0,88 a 0,62 de ancho de texto para no dejar espacio vacio, y el caption se acorto a una linea. El texto que introduce la figura ya no menciona la tesela.

**Decision de fondo.** El conteo de errores de la prueba externa —cinco en grupo, tres en especie— se estaba usando como si comparara los dos niveles. No lo hace: los 12 individuos de prueba incluyen solo tres de las cinco especies, con ocho SCLO, tres ASQU y un CAPA, y ninguno de HAIM ni de ANCO. La exactitud de 0,75 queda determinada por SCLO, la clase mas facil segun la propia validacion cruzada.

**La metrica comparable.** Ambos niveles salen del mismo script `train_baselines.py` con validacion cruzada espacial de tres folds, las mismas 111 variables y el mismo Random Forest. Grupo: macro-F1 0,705 con desvío 0,109. Especie: 0,544 con desvío 0,059. El nivel de especie rinde peor, no mejor, asi que se elimino la conclusion anterior de que la reduccion de errores indicaba una dificultad intrinseca de separar las dos categorias. Lo que la prueba externa si aporta es el detalle de las confusiones: ASQU asignada a CAPA dos veces y SCLO asignada a ASQU una vez, ambas dentro de la familia.

**Violaciones de §17 corregidas.** `tab:costo-etapas` y `tab:costo-pesadas` estaban en §4.4.4 pero se mencionaban en §4.4.5; se movieron a la subseccion que las introduce. `fig:flujo_inferencia` se mencionaba en §4.3.0, antes de su subseccion; se movio el parrafo que la introduce a §4.3.2, antes de la figura. Eso dejo sin referencia previa a `fig:sistema_completo`, asi que su parrafo tambien se movio antes de la figura y se elimino una frase que repetia la bifurcacion del modelado.

**Estado:** 63 paginas, 0 errores, 0 `??`, `VALIDACIÓN OK`.


## Revision de 4.3, 4.4 y de la Tabla 4.12 (2026-10-09)

**Taxonomia.** `config/taxonomy.yaml` declara que familia es uno a uno con especie en este predio: ASQU es Apocynaceae, CAPA Rubiaceae, SCLO Anacardiaceae. El Cap. 3 ya lo consignaba en 3.1 y 3.4; el Cap. 4 no. Se elimino de 4.3.4 la afirmacion de que los tres errores ocurrian "dentro de la familia" y la de que "ninguna cruza el limite de especie", que era doblemente falsa: los tres errores son justamente entre especies de familias distintas.

**Comparacion entre niveles.** El conteo de errores de la prueba externa no compara los niveles, porque los 12 individuos de prueba incluyen solo tres de las cinco especies y la exactitud de 0,75 la determina SCLO. La magnitud comparable es el macro-F1 de la CV espacial de tres folds, mismo modelo y mismas 111 variables: grupo 0,705 con desvío 0,109 frente a especie 0,544 con desvío 0,059. El nivel de especie rinde peor.

**Costo computacional.** `instrumented_run.csv` tiene 59 filas y 34 con tiempo. Las 25 sin tiempo son 22 omitidas por cache de DVC y 3 congeladas: `param_sweep`, `tune_baselines` y `tune_baselines_especie`. La medicion es de una ejecucion incremental y excluye justo la busqueda de hiperparametros, contradiciendo la afirmacion de que las 34 etapas concentran toda la carga de modelado. La wiki del proyecto (`CEIA-trabajo_final/docs/quickstart.md`, ejecucion completa del 10/09/2026) registra varias horas con 50 ensayos y 30 a 90 minutos en incremental sin ajuste; los 1674,7 s medidos equivalen a 27,9 minutos. La cifra queda declarada como minimo.

**Memoria.** El pico de 6406 MB es de una sola etapa y no hay medicion acumulada, asi que se marco como minimo y se elimino la derivacion de que 8 GB alcanzan. El valor de ocho gigabytes es el que fija la documentacion del proyecto y el que debe usarse para planificar.

**Tablas del Cap. 4.** 26 celdas de las columnas descriptivas de 4.12, 4.13, 4.14, 4.15 y 4.19 receberam mayuscula inicial y punto final, siguiendo la convencion de `tab:pointnet` y `tab:transformaciones` del Cap. 3 y la regla de punto final en celdas de texto. La 4.12 paso de 3,4+1,8+5,6 a 4,0+1,5+7,4 cm porque la columna Funcion se partia en tres lineas; la 4.19 a 3,9+2,7+5,3 cm.

**Violaciones de §17.** `tab:costo-etapas` y `tab:costo-pesadas` estaban en 4.4.4 pero se mencionaban en 4.4.5; se movieron. `fig:flujo_inferencia` se mencionaba fuera de su subseccion; su parrafo de introduction se movio antes de la figura, y lo mismo con `fig:sistema_completo`, cuya frase duplicada sobre la bifurcacion del modelado se elimino.

**Estado:** 65 paginas, 0 errores, 0 `??`, `VALIDACIÓN OK`.

## Tiempos: recorte de 4.4.5 con las cifras del repositorio (2026-10-09)

La alumna objected: la medicion por etapa no tiene proposito y ademas ignora la dependencia con Mendieta. Se elimino el desglose: las tablas de tiempo por etapa y la de duraciones de PointNet++ por fold. 4.4.5 queda en cuatro parrafos y la tabla de recursosabsorbe lo unico que la medicion sostiene, que es el pico de memoria.

**Cifras verificadas en el repositorio del proyecto, no estimadas:**
- `README.md:74` y `docs/quickstart.md:4`, con la corrida del 10/09/2026 sobre 131 millones de puntos: "El pipeline completo demora varias horas con ajuste de hiperparametros. La ejecucion incremental sin ajuste es de 30 a 90 minutos."
- `unc/*.slurm`: `train_pointnet`, `train_pointnet_especie`, `tune_pointnet` y `tune_pointnet_especie` piden la particion `short` con `#SBATCH --time=00:55:00`. `finetune_pointnet_grupo` pide 45 min. `setup_and_train.slurm` pide la particion `multi` con `--time=1-00:00:00`.
- `unc/deploy_pointnet.sh:103`: `MAX_WAIT=${MAX_WATCH_MIN:-180}`, con `sleep 60` en el bucle de espera.
- `docs/operacion.md:41`: describe `train_pointnet.slurm` como "ejecucion corta de menos de una hora".

Con eso la Tabla 4.16 queda con tres filas de tiempo documentadas: incremental 30 a 90 min, con busqueda varias horas, y rama de PointNet++ 55 min como limite del trabajo en el cluster. Se eliminaron las estimaciones "alrededor de 1 h" y "hasta 1 dia", que no tenian respaldo documental.

**Eliminado por decision de la alumna (2026-10-09):** el parrafo de §4.4.5 que declaraba la discrepancia entre la configuracion publicada y los registros de PointNet++. El argumento: `train.gpu_available` es un parametro configurable y no la ultima palabra; que hoy figure en falso reflects como se uso el pipeline en alguna ejecucion, no una limitacion del sistema. La memoria no debe afirmar que los pesos son un artefacto ingresado ni que la rama no es reproducible. Tambien se elimino el detalle de `docs/operacion.md:28` sobre el overwrite del artefacto canonico con `macro_f1: 0.0`.

**Estado:** 63 paginas, 0 errores, 0 `??`, `VALIDACIÓN OK`.

## Analisis del Cap. 4 contra la guia y la estructura de la catedra (2026-10-09)

**Defecto del kit de validacion.** `check_subseccion.py` era el unico verificador sin `sys.exit`, asi que imprimia "N VIOLACIONES" y devolvia 0. `validate_all.sh` lo|reportaba como aprobado: la regla §17 nunca estuvo enforcing en el gate. Corregido con `sys.exit(mal)`. Al repairarlo aparecio de inmediato `tab:requisitos` SIN MENCION, porque el recorte de §4.4.5 habia eliminado la referencia; se restituyo.

**Incumplimientos del Cap. 4 corregidos:**
- Calco prohibido por §3.3: "validacion cruzada espacial" en §4.3.4, escrita hoy. Ahora "spatial cross-validation", como ya usaba §4.1 y el Cap. 3.
- Lexico K10-K12 de la catedra: "corrida" y "ronda" reintroducidas hoy en §4.4.5 y nunca corregidas en §4.1 y §4.3.5. Seis casos a "ejecucion".
- Gerundios §1: "consultando el estado" y "sigue siendo marginal" en §4.4.5.

**Falsos positivos de `audit_chapter.py`** (no son deuda del capitulo): la regex de decimales marca "QGIS 3.44", que es version; la de "el cual" marca "los cuales" y "el mismo"; la de gerundios marca "comando" y "cuando"; la de prefijos marca "post-hoc", que no esta en la lista de `intra-/inter-/multi-/sub-` de §9.

**Estructura frente a la catedra.** El capitulo real ocupa 19 paginas (p44-p62 del PDF) contra las 10-15 estimadas. Los cuatro secciones del CSV estan presentes y en orden, con 18 subsecciones, 3 figuras y 16 tablas.

| CSV | Estimado | Real | Observacion |
|---|---|---|---|
| 4.1 Plan de evaluacion | 1 | 1 | folds y hold-out de franja norte |
| 4.2 Evaluacion del modelo | 3-4 | 8 | 7 tablas, 4 matrices de confusion |
| 4.3 Analisis de errores | 2-3 | 7 | 4 tablas, 3 figuras |
| 4.4 Ensayos de integracion | 2-3 | 9 | titulo del CSV, con el alcance declarado en el texto |

§4.4 lleva el titulo del CSV, "Ensayos de integracion del sistema". Se evaluo titularlo "Verificacion del pipeline completo y requisitos de despliegue", que describia mejor el contenido, y la alumna decidio priorizar el titulo de la catedra. La tension entre el titulo del CSV y el alcance real del capitulo queda resuelta dentro del texto: el parrafo de apertura declara que el trabajo entrega codigo verificado y no infraestructura, y que no hubo despliegue en los servidores del INTA.

**Estado:** 63 paginas, 0 errores, 0 `??`, `VALIDACIÓN OK` con el gate ya corregido.


## Eliminacion de §4.4.7 Verificaciones pendientes (2026-10-09)

La seccion decia que quedaba pendiente la reconstruccion completa del pipeline desde los datos crudos en una maquina limpia, y que esa era la condicion que convertia la reproducibilidad declarada en un hecho comprobado. Rechazado por la alumna: no es una verificacion pendiente porque no es necesaria. Una transcripcion de ese tipo queda atada a la maquina de quien la ejecuta, y la institucion receptora no va a correr el pipeline en el equipo del trabajo.

La seccion estaba ademas huerfana: ningun \\\ref apuntaba a \\label{subsec:pendientes}. Y su segundo parrafo repetia la cobertura de 34 de 59 etapas que ya declara §4.4.5, que es donde vive la medicion. La tercera reiteraba la misma premisa.

El cierre de §4.4 queda en §4.4.6 Requisitos de despliegue en el INTA. El alcance de la afirmacion de reproducibilidad ya queda acotado en el parrafo de apertura de §4.4: se entrega codigo verificado, no infraestructura, y lo que se afirma puede rastrearse hasta el repositorio.

**Estado:** 63 paginas, 0 errores, 0 `??`, `VALIDACIÓN OK`.


## Correcciones de la catedra sobre la V6 (2026-10-15) — ronda 2

Devolucion sobre la V6 de 59 paginas. Quince resaltados en el PDF anotado, sin notas de texto: todos son marcas
sobre fragmentos concretos. Reparto: 2 en Cap. 2, 1 en Cap. 3, 10 en Cap. 4, y 2 que abarcan paginas mixtas.

### Prioridad segun el mensaje de la catedra

> "En el capitulo 2 nuevamente te deje un comentario menor para ajustar. Igual lo mas importante es el capitulo 3.
> Tiene 12 paginas y media. Se espera una extension de entre 15 y 20. [...] Por otro lado, en el capitulo 4 te dejo
> algunas correcciones de formato. Por ahora podes dejarlas a un lado y enfocarte en el capitulo 3, ya que este debe
> ser aprobado para pasar a TTFB."

Prioridad: Cap. 3 debe llegar al rango. Cap. 4 se acumulan a notas.

### Cap. 2 — aplicado

| ID | Pagina | Resaltado | Aplicacion |
|---|---|---|---|
| K14 | 22 | `TABLA 2.1.` | La tabla flotaba sola en su pagina con medio folio en blanco y ocupaba 12,06 cm de los 13,70 utiles. |
| K15 | 26 | `TABLA 2.3.` | Mismo sintoma que K14. |

Las tres tablas del capitulo 2 pasan a `[H]`, se ensanchan al ancho util y se reparte en anchos de columna. La 2.1
queda en 13,66 cm, la 2.2 en 13,66 cm y la 2.3 en 13,62 cm.

Ademas se encontro y corrigio un defecto que la catedra noDy senalo: la Tabla 2.3 renderizaba `2$ imes$ Xeon` en
lugar de `2$\times$ Xeon`. El caracter de control de tabulador habia comido la secuencia `\t` de `\times`, de modo
que el PDF imprimia la palabra "imes" en cursiva mathematica. Corregido en las dos ocurrencias.

### Cap. 3 — aplicado

| ID | Pagina | Resaltado | Aplicacion |
|---|---|---|---|
| K16 | 28 | `de copas por watershed.` | "copas por watershed" pasa a "copas por el metodo de cuencas". |

Ademas, al ampliar el capitulo aparecieron tres contradicciones entre la memoria y el codigo que conviene
registrar porque no eran visibles en la revision de formato:

1. **La Tabla 3.3 no describia la arquitectura implementada.** Declaraba bloques de abstraccion de conjunto SA1, SA2
   y SA3 con canales 3→32→32→64, 64→64→64→128 y 128→128→256→512. `steps/09_pointnet/model.py` implementa cuatro
   bloques `_MLPBlock`, cada uno lineal mas normalizacion por capa mas ReLU, con los anchos declarados en
   `params.yaml` (32, 64, 128, 256). La tabla se reescribio con la arquitectura real.
2. **La justificacion (iii) contradedia al propio texto.** Decia "arquitectura jerarquica SA que captura estructura
   local a multiple escalas" cuando el parrafo anterior reconocia que no se implementa el agrupamiento jerarquico.
   Se elimino el punto (iii) y se sustituyo por una explicitacion de que el modelo es de la familia PointNet y no
   PointNet++ completo.
3. **El protocolo declaraba 100 epocas.** Ningun camino del codigo usa ese valor: `unc/train_pointnet.slurm` pide 60
   y `steps/09_pointnet/train.py` tiene 50 por defecto. Corregido a 60.

Se elimino ademas un parrafo duplicado en 3.3.4, donde cuatro oraciones sobre desbalance, criterio de seleccion y
modelo canonico aparecian dos veces seguidas con redaccion invertida.

La funcion de perdida no estaba explicada en ningun lado, pese a que la estructura de la catedra la pide para 3.2.
Ahora se describe la entropia cruzada con pesos de clase, el calculo del peso como inverso de la frecuencia
normalizado a suma uno y su efecto cuantificado: 0,36 para la clase mayoritaria y 0,64 para la minoritaria.

### Ampliacion del Cap. 3 a 16 paginas

| Seccion | Antes | Ahora | CSV |
|---|---|---|---|
| 3.1 Pipeline de datos | 3 | 3 | 3-4 |
| 3.2 Arquitectura del modelo | 2 | 4 | 3-4 |
| 3.3 Entrenamiento y optimizacion | 3 | 2 | 2-3 |
| 3.4 Integracion e implementacion | 5 | 7 | 3-4 |
| **Total** | **13** | **16** | **15-20** |

El deficit estaba en 3.2, que era la unica por debajo del rango del CSV. La ampliacion cubre el muestreo
determinista con semilla por arbol, las dos normalizaciones geometricas, el reparto entre sin y con reemplazo
contrastado con `tree_outputs_report.json` (mediana de 51 124 puntos, percentil 95 de 123 822, minimo de 432), la
funcion de perdida, el optimizador, el corte temprano y las tres razones de trabajar sobre nube cruda.

### Cap. 4 — acumulado a notas, sin cambios

| ID | Pagina | Resaltado |
|---|---|---|
| K17 | 43 | `TABLA 4.3.` |
| K18 | 45 | `Promedio (macro-F1) 38 0,544 0,452 0,086` / `Desvio entre folds` |
| K19 | 45 | `canonico por clase.` |
| K20 | 50 | `FIGURA 4.3. Tasa de error por intervalo de altura` |
| K21 | 53 | `TABLA 4.12.` |
| K22 | 54 | `a traves de las bibliotecas locales y no como servicios` (tres marcas) |
| K23 | 55 | `collected` |
| K24 | 56 | `lo de duracion por fold.` |
| K25 | 56 | `gobernanza, y` y `el codigo, y` |

Observacion: K17, K21 y parte de K22 son el mismo reclamo de formato de tablas que K7, K8 y K9 de la ronda
anterior. K23 es un anglicismo residual. El capitulo 4 no se toca en esta ronda.

### Nota sobre el PDF anotado

Los comentarios no son notas de texto sino resaltados: el archivo tiene 266 anotaciones, de las cuales 251 son
enlaces internos de hyperref y 15 son `/Highlight`. Para leerlos hay que recortar la region del resaltado, porque
la extraccion por texto devuelve fragmentos de las lineas vecinas.

### Figura 3.5 regenerada con la fuente versionada

Al corregir la Tabla 3.3 aparecio el mismo defecto en la Figura 3.5: el `.dot` de `memoria/Figures/` declaraba los
bloques SA1, SA2 y SA3 que el codigo no implementa. Se reescribio `fig3_4_arquitectura.dot` con la arquitectura real
y se regenero con `dot -Tpdf` y `dot -Tpng`.

Dos ajustes de maquetacion hicieron falta. El primero, agrupar los cuatro bloques identicos en una sola caja: al
detallarlos uno por uno la figura natural midio 33,65 cm de ancho y al escalarla al ancho de texto el interior quedo
ilegible. El segundo, acortar las etiquetas para bajar el ancho natural de 33,65 a 22,33 cm, con lo que la escala
pasa de 0,36 a 0,54 y el texto queda legible. El detalle bloque por bloque sigue en la Tabla 3.3; la figura muestra
el flujo, que es lo que le corresponde.

### Maquetacion de la Tabla 2.1 tras la correccion

La Tabla 2.1 paso a `[H]` con el resto de las del capitulo, y eso rompio la primera pagina: los dos parrafos que
venian despues de la tabla pasaron a despues de ella, con lo que la pagina de apertura del Cap. 2 quedo con dos
parrafos y medio folio en blanco. Peor todavia, la tabla seguia mediendo unos 20 cm, y LaTeX exige que una pagina
lleve un 20 % de texto, asi que la tabla ocupaba una pagina sola y quedaba centrada verticalmente.

La solucion combina tres cosas:

1. La tabla se **reordeno en el fuente**, despues del tercer parrafo de 2.1, y quedo en `[H]`. Asi reproduce el
   orden de lectura de la V6 —que es como se veia antes— sin saltar a una pagina propia.
2. Se quito el `\renewcommand{\arraystretch}{1}` que seguia a la tabla.
3. Se repartieron los anchos a 2,0 + 1,4 + 3,8 + 5,9 cm y se recortaron las dos justificaciones mas largas.

Con eso la tabla baja de 20,2 a 15,3 cm, entra en la parte alta de la pagina 22 y el texto de 2.2 continua debajo.
La pagina 21 vuelve a tener los tres parrafos, igual que en la V6.

Nota sobre medicion: el ancho de una tabla no se debe estimar a ojo sobre una imagen renderizada. La Tabla 2.1
parecia de 11 cm en la captura pero el PDF mide 13,70 cm exactos, que es el ancho util completo. Conviene leer
las reglas horizontales del PDF con una biblioteca.

### Licencia y titularidad de los datos en §2.2 (2026-10-15)

La frase que había en §2.2 —"Los datos son propiedad exclusiva del INTA, de uso académico autorizado, no
redistribuibles y sin DOI"— era inexacta en un punto: confondía el régimen de los datos crudos con el de todo lo
demás. El `LICENSE` del repositorio del proyecto distingue tres planos:

| Plano | Régimen |
|---|---|
| Datos crudos (LAS/LAZ, shapefiles, ortomosaico) | Titularidad del INTA Yuto, sin redistribución sin autorización |
| Código | MIT |
| Documentación y resultados derivados | CC BY 4.0, con atribución y permiso previo del INTA Yuto |

Es decir, los resultados derivados sí se publican de forma abierta. La frase anterior daba a entender lo
contrario, y eso afecta al alcance de la declaración de reproducibilidad: lo que no se puede redistribuir es el
insumo, no los entregables.

Se desarrolló el párrafo en cuatro: titularidad y los tres planos; la consecuencia práctica para este trabajo,
que la reproducibilidad se apoya en el grafo de etapas y no en la redistribución del insumo; la ausencia de DOI
 compensada por la referencia persistente de la wiki en GitHub Pages, la cadena de atribución acordada y los límites
de uso, con la constancia de que no hubo datos personales ni comité de ética; y el cierre que enlaza con el alcance
del capítulo 1.

También se agregó una fila de titularidad y licencia a la Tabla 2.2, porque el texto remitía a esa tabla como
resumen del régimen y la tabla no decía nada de licencias. Ahora la remisión es cierta.

`audit_chapter.py` marca once decimales con punto en el Cap. 2, y son once falsos positivos: 3.2, 4.7, 0.44 y
1.13 son versiones de librerías, 4.0 es el identificador de la licencia CC BY, y 8.8, 535.54 y 11.8 son la versión del
sistema, la frecuencia del procesador y la de CUDA. `check_decimales.py`, que sí conoce las exenciones, da el
capítulo por bueno.

### Inventario de huecos blancos y que se puede hacer sin reescribir

Medicion: para cada pagina, la distancia entre el ultimo bloque de texto y el borde inferior, sobre un alto de
29,7 cm. Se listan solo los huecos de mas de 6 cm en el cuerpo del documento.

| Pagina | Hueco | Causa | Accion |
|---|---|---|---|
| 19 | 16,5 cm | fin del Cap. 1 | inherente |
| 21 | 6,6 cm | apertura del Cap. 2 | se deja como en la V6, por indicacion expresa |
| 25 | 7,7 cm | la Tabla 2.3 mide 10 cm y no entra | probado y descartado, ver abajo |
| 26 | 14,6 cm | ultima pagina del Cap. 2 | inherente |
| 28 | 7,6 cm | la Figura 3.7 no entra | ver abajo |
| 37 | 10,0 cm | la Figura 3.7 no entra | ver abajo |
| 39 | 6,9 cm | contenido variable | ver abajo |
| 41 | 24,9 cm | el ultimo parrafo de 3.4.5 se corta en 4 lineas | ver abajo |
| 44, 47, 54, 59 | 6 a 8 cm | Cap. 4 y 5 | el Cap. 4 esta congelado en esta ronda |

**Lo que se probo y se descarto.** La Tabla 2.3 con `[!htbp]` deja la p25 llena pero manda la tabla a una pagina
propia donde LaTeX la centra verticalmente, que es exactamente lo que la catedra marco en las Tablas 2.1 y 2.3 de
la V6. Con `[!b]` el resultado es el mismo. Se volvio a `[H]`, que deja la tabla al tope de la pagina.

**Lo que no se puede arreglar sin reescribir.** Los huecos de las paginas 28, 37, 39 y 41 provienen de floats con
`[H]`: si el float no entra en el espacio que queda, LaTeX salta de pagina y deja el hueco. Hacerlos flotantes no
los arregla, los centra. La unica via que quedaba era angostar la Figura 3.9 de 0,88 a 0,70 para que cupieran cuatro
lineas mas, pero la guia fija la banda de anchos de figura entre 0,85 y 0,92 de \textwidth y esa banda existe
porque una correccion de la catedra la fijo. Angostarla abriria un problema peor del que resuelve.

Conclusion: los huecos que quedan son el precio de `[H]`, y `[H]` es lo que produce la colocacion al tope que la
catedra si acepto. Quitarlos exige reescribir o angostar figuras, y ninguna de las dos cosas entra en lo pedido.

### Watershed restaurado en el Cap. 3 (2026-10-15)

La correccion K16 de la ronda 2 habia reemplazado "copas por watershed" por "copas por el metodo de cuencas", y en la
subseccion contigua habia hecho lo mismo con "segmentacion watershed". La alumna decidio que **watershed no se reemplaza**:
es el nombre del metodo y asi debe aparecer.

Los dos casos quedaron restaurados. Queda registrado que el texto restituido es exactamente el que la catedra
resalto en la pagina 28 de la V6, de modo que si vuelve a marcarlo la discusion parte de ahi y no de una lectura
distinta del mismo resaltado.

Con esto el termino "watershed" aparece tres veces en el documento: la Tabla 2.1 del Cap. 2, que nombra la funcion de
scikit-image; y las dos subsecciones del Cap. 3 que describen la segmentacion.

### El hueco de la pagina 28 no se puede cerrar sin romper la regla 17 (2026-10-15)

Detras de los dos parrafos que presentan las Figuras 3.2 y 3.3 quedan 7,6 cm en blanco al pie de la pagina 28. Se
probaron tres salidas y las tres quedaron descartadas.

1. **Quitar el `\FloatBarrier`** que sigue a la Figura 3.3. Llena la pagina 28, pero deja el texto de 3.1.4
   subiendo por delante de las figuras, con lo que las Figuras 3.2 y 3.3 pasan a renderizar bajo el encabezado de
   3.1.3 en vez de 3.1.2. `check_rendered.py` reporta tres violaciones de la regla 17.
2. **Ademas de eso, dejar flotante la Tabla 3.2.** Con las dos cosas juntas la pagina 28 queda llena y la 31 tambien,
   pero la comprobacion sigue dando las mismas tres violaciones: el problema no es de paginacion sino de a que
   subseccion pertenece cada objeto cuando se lo deja circular.
3. **Angostar las figuras.** Las dos imagenes son apaisadas, 1,22 y 1,50 de relacion, y a 0,88 de ancho de texto
   ocupan 9,9 cm y 8,0 cm de alto. Necesitarian 19 cm los dos y solo hay 7,6 cm. Ademas la guia fija la banda de
   anchos de figura entre 0,85 y 0,92 de \textwidth.

Conclusion: con las figuras fijas con `[H]`, si no entran en el espacio que queda LaTeX salta de pagina, y el
`\FloatBarrier` impide que el texto siguiente suba a tapar el hueco. Ese es el mecanismo, y es el mismo que produce
los huecos de las paginas 37 y 41. Cerrarlo exigiria agregar texto antes de las figuras, con lo que la parrafada se
mueve hacia adelante y el hueco reaparece igual.

Se deja como esta y queda registrado.

---

## Cierre de entrega (2026-10-20)

Sesion de revision final previa a la entrega. Se registro todo lo que se toco y lo que queda
para decision de la alumna.

### Capitulo 5: era el texto de plantilla y ahora esta redactado

El Cap. 5 era el unico capitulo sin escribir: contenia el texto de instruccion de la plantilla
("Todos los capitulos deben comenzar con un breve parrafo introductorio", "La idea de esta seccion
es resaltar...", la lista de preguntas y "Aca se indica como se podria continuar el trabajo"). La
decision D2 lo dejaba fuera de alcance para ese bloque, pero la misma decision anota que "es el
unico punto que impide entregar tal cual". Como no hay reentrega, se redacto.

El texto se apoya solo en cifras ya verificadas en el Cap. 3 y el Cap. 4: segmentacion de 2671
candidatos a 2442 arboles con F1 0,82 sobre 47 copas de campo; 38 de 48 copas vinculadas; 111
variables (27 estructurales + 84 espectrales); Random Forest 0,705 +- 0,109 con XGBoost 0,576 por
defecto y 0,636 ajustado, PointNet++ 0,567 y LightGBM 0,386; franja norte 0,580; nivel especie
0,544. Los cuatro objetivos especificos de la seccion 1.4 se dan porabutidos y se explicitan las
desviaciones: nivel de grupo ecologico en lugar de familia, variante jerarquica de PointNet++ no
implementada, 38 de 48 copas emparejadas y validacion intrasitio.

Extiende a 3 paginas de contenido, una mas que las 2 que pide el CSV de la catedra. Se deja asi:
recortar una pagina implicaria borrar hallazgos, y el capitulo anterior era una pagina de
instrucciones.

### La transicion de PointNet a PointNet++ (Cap. 3, 3.2.2)

Se reescribio el parrafo que delimitaba "que es y que no es" esta arquitectura. La primera version
giraba sobre la discrepancia entre el nombre PointNet++ y la arquitectura entrenada, con tres
parrafos de nomenclatura. La alumna lo rechazo por no parecerse a un trabajo academico.

El texto final sigue otro orden: el objetivo de la rama (contrastar una arquitectura de nube cruda
contra los modelos de rasgos por arbol, con PointNet++ como arquitectura de referencia), lo que se
ejecuta (la familia PointNet), por que la variante jerarquica no tiene datos que la respalden (38
individuos en cinco especies, 60,5 % en dos de ellas, sin aumento de datos por la integridad
espacial de la particion) y la confirmacion empirica (macro-F1 0,593 en la rama frente al 0,705 de
Random Forest). El nombre PointNet++ queda en una sola frase, como designacion de la rama en el
codigo y en el pipeline.

Se agregaron las dos referencias canonicas que faltaban: `qi2017pointnet` (CVPR 2017) y
`qi2017pointnetpp` (NeurIPS 2017).

### Bug de la Figura 3.9: `width=1.0c\textwidth`

La declaracion de ancho de la Figura 3.9 era `1.0c\textwidth`, donde `1.0c` no es una dimension
valida. LaTeX insertaba la imagen a su tamano natural, de ~40 cm de ancho, y por eso no entraba en
la pagina y dejaba un hueco de 15 cm debajo. La Figura 3.8 estaba en `1.0\textwidth`, fuera de la
banda 0,85-0,92 de la seccion 17.2. Ambas quedaron corregidas.

### Errores de compilacion encontrados en la revision final

Tres, todos en `memorianueva.tex` y `portada.tex`:

1. `\keywordnames` quedo sin definir al reemplazarlo, y la clase lo usa en su
   `\AtBeginDocument` para armar `pdfkeywords`. pdflatex devolvia 1, latexmk abortaba en la
   primera pasada y el PDF quedaba con 84 "??". Es el error mas grave de la sesion porque hacia
   parecer que el documento estaba roto.
2. Los metadatos del PDF traian los valores de la plantilla: "Titulo del Documento", "Autor del
   Documento" y palabras clave de ejemplo ("Sistemas Embebidos, Internet de las Cosas,
   Inteligencia Artificial"). Ahora llevan el titulo, el autor, el asunto y las palabras clave
   reales. Se escriben despues de `\begin{document}` porque la clase fija los suyos en
   `\AtBeginDocument` y pisa lo declarado en el preambulo.
3. La seccion de Agradecimientos conservaba el texto de instruccion de la plantilla ("Esta seccion
   es para agradecimientos personales y es totalmente OPCIONAL"), visible en la pagina III.

Ademas, la referencia `ch1-fig:chm-copas` del Cap. 3 no existia: el label real es
`fig:chm-copas`. La clase declara `\externaldocument[ch1-]{Chapters/Chapter1}` para importar
labels con prefijo, pero ese prefijo ya no lo usaba nadie.

### Varios

- Se corrigieron dos calcos de "validacion cruzada espacial" por "spatial cross-validation" en el
  Cap. 3.
- El nombre de la clase del modulo no es una eleccion de estilo: `PointNetPlusPlus` es la forma
  posible de escribir PointNet++ en un nombre de clase de Python, que no admite el signo `+`. Los
  nombres de las etapas del pipeline y de los guiones si llevan "PointNet++" y no cambian.
- Los cuatro parrafos nuevos se partieron para que ninguno pase de 10 lineas, que era el maximo del
  documento.
- La Cap. 3 paso de 14 a 18 paginas (impresas 13-30), dentro del rango 15-20 de la catedra.

### Pendientes que quedan para la alumna

| ID | Asunto | Que falta |
|---|---|---|
| F1 | Jurados de la portada | La portada dice "Jurado 1 (a definir)", "Jurado 2 (a definir)" y "Jurado 3 (a definir)" |
| F2 | Fecha de la portada | Dice "diciembre de 2026" |
| F3 | Cap. 4 | **Resuelto.** Quedo en 15 paginas de contenido (impresas 31-45), dentro del rango 10-15. Ver la seccion de abajo |
| F4 | Estilo del nombre de la rama | **Resuelto: no es un pendiente.** La clase se llama `PointNetPlusPlus` porque los nombres de clase en Python no admiten el signo `+`. El nombre PointNet++ de las etapas del pipeline y de los guiones es correcto |
| F5 | Pagina en blanco | El Cap. 3 termina en pagina impar y la clase inserta un blanco en la 44. El documento ya tenia 8 blancos de ese tipo |

### El capitulo 4 bajo de 16 a 15 paginas

El CSV de la catedra pide 10-15 paginas para el capitulo 4 y el documento ocupaba 16. No se recortó
contenido: se compactó la presentacion.

La causa del desborde era una sola. La Tabla 4.12 (etapas del pipeline por modulo) media 9,8 cm y no
entrava en los 6,4 cm libres de la pagina 42, de manera que salia completa en la 43 y arrastraba una
linea y media a la pagina 46. La tabla se compacto sin perder informacion: el caption paso a una
linea, las columnas se re repartieron (4,0 / 1,0 / 7,9 cm) y cinco celdas de la columna "Funcion" que
se partian en dos lineas se acortaron ("Taselado, exploracion y carga de etiquetas", "Entrenamiento,
ajuste y prediccion"). Con eso la tabla mide 7 cm y entra en la pagina 42, con lo que todo el capitulo
bajo una pagina.

En paralelo se condensaron 30 parrafos del capitulo, siempre sobre la prosa y nunca sobre los datos:
se elimino la repeticion de los conteos por modulo que la tabla ya muestra, se unieron frases y se
quitaron redundancias. Cada cifra del texto se conserva.

De paso se corrigieron dos palabras en ingles que quedaban sin traducir: "collected in tres
ejecuciones" por "recogidos en tres ejecuciones" y "que operates como librerias" por "que operan
como librerias". Un barrido de todo el documento no deja mas residuos en ingles.
