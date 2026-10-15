# Figuras de la tesis

Este directorio contiene los artefactos que LaTeX incrusta en el documento. Los PNG y PDF **son artefactos**: no se editan a mano. Para cambiar una figura se corrige su generador y se regenera.

Convención de nombres: `fig<capitulo>_<n>_<descripcion>.<ext>`

## Figuras con generador

Todas se regeneran desde este mismo directorio.

### Figuras 2.1 y 3.3 — distribución de clases

```bash
python3 fig2_figuras_distribucion.py
```

Sin dependencias externas. Los conteos están en el propio script y son verificables contra `CEIA-trabajo_final/forest_lidar_pipeline/config/taxonomy.yaml`, que define el mapeo especie a grupo ecológico.

### Figura 2.2 — densidad de puntos por tile

```bash
python3 fig2_2_densidad_figures.py
```

Sin dependencias externas. Lee `data/densidad_tiles.json`, una copia versionada de las 54 densidades por tile.

Para recalcular desde el pipeline si los datos cambiaron:

```bash
python3 fig2_2_densidad_figures.py --pipeline <ruta>/forest_lidar_pipeline
```

### Figuras 4.1, 4.2 y 4.3 — análisis de errores

```bash
python3 fig4_error_figures.py --pipeline <ruta>/forest_lidar_pipeline
```

**Requieren el repositorio del pipeline.** No es evitable: las coordenadas provienen de `trees.gpkg` (2442 copas) y las variables de copa del parquet de features. Lo que se versiona acá es la figura ya generada; para reconstruirla hace falta el pipeline.

### Figuras 3.1, 3.4, 3.5, 3.6 y 3.7 — diagramas

Generadas con Graphviz desde los `.dot` contiguos. `fig3_6_sistema.dot` es la referencia de estilo y no debe modificarse sin acuerdo.

```bash
dot -Tpdf fig3_1_pipeline_datos.dot -o fig3_1_pipeline_datos.pdf
dot -Tpng fig3_1_pipeline_datos.dot -o fig3_1_pipeline_datos.png
```

## Figuras sin generador

Cuatro artefactos que no se reconstruyen desde código en este repositorio. Se documentan aquí para que la trazabilidad sea explícita.

| Archivo | Figura | Motivo |
|---|---|---|
| `fig1_1_CHM_real.png` | 1.1, Cap. 1 §1.1 | El CHM del predio completo no se persiste como raster en el pipeline, solo los DTM por tile. No existe un archivo desde el cual regenerar la imagen |
| `fig3_2a_tile_crudo.png` | 3.2a, Cap. 3 | Vista 3D de un tile de la nube cruda. El código original no está versionado y una reimplementación no produciría una imagen idéntica |
| `fig3_2b_chm_segmentado.png` | 3.2b, Cap. 3 | CHM del tile ya segmentado, misma razón que 3.2a |
| `qgis_proyecto.png` | 3.9, Cap. 3 §3.4.3 | Captura de pantalla de QGIS, no es una figura por código |

## Nota sobre `fig1_1_CHM_copas.png`

Se eliminó: era byte a byte idéntico a `fig1_1_CHM_real.png` (mismo md5 `0f498293`) y ningún capítulo lo referenciaba. El nombre coincidía con el `\label{fig:chm-copas}` de la Figura 1.1, que es una etiqueta y no un archivo.