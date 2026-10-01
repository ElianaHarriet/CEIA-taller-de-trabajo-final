# Tracking interno — pendientes entrega 5

> Documento interno. No va al PDF entregable. Registra los comentarios de la
> corrección de María Carina Roldán (entrega 4) que **no** se pueden resolver
> sin una decisión o un insumo externo.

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

## Pendientes que requieren decisión

| ID | Ubicación | Pendiente | Por qué queda abierto |
|---|---|---|---|
| P1 | Cap.1 p15, Cap.2 p17 | Incluir referencia bibliográfica (estación INTA Yuto; herramientas del INTA) | **Falta la fuente.** No se inventa una cita: hay que consultar la fuente real o al cliente |
| P2 | Cap.1 1.1, Cap.2 2.2, Cap.3 3.1.1, 3.4.2 | `\texttt{}` en extensiones `.las`/`.laz`/`.shp` (5 marcas) | **Resuelto 30/09.** La alumna decide dar vuelta la regla del corrector anterior: se invierte §15, §19.2, §11 y `check_monoespaciado.py`. 7 cambios (5 marcados + 2 de consistencia) |
| P3 | Cap.2 2.2, Cap.3 3.2, Cap.5 | "trabajo" en lugar de "proyecto" (10 ocurrencias) | Choca con el nombre *Project Charter* y con §14. Decisión de la alumna |

## Pendientes técnicos (falta insumo)

| ID | Ubicación | Pendiente | Por qué queda abierto |
|---|---|---|---|
| P4 | Cap.3 Fig. 3.1 y Fig. 3.5 | Decimales con punto **dentro de las imágenes** (`2.0m`, `0.5m`, `0.8`, `3.0`, `7.0`, `4.5 GB`, `Dropout 0.7`, `weight_decay 0.001`) | No hay fuente regenerable de esos dos `.pdf` de figura. Hay que rehacerlos |
| P5 | Cap.3 Fig. 3.1, 3.4, 3.5, 3.6, 3.7 + Cap.1 `diagBloques` | Las 6 figuras importadas traen **Arial/Helvetica/CM** embebidos, no Palatino | Se resuelve junto con P4 al regenerarlas |

## Pendientes de maquetación

**Causa raíz común:** los huecos no son "espacios que sobra" sino **figuras más altas que el espacio restante**. En todos los casos el objeto siguiente es una figura que no entra en lo que queda de la página, así que salta y deja el hueco.

| ID | Ubicación | Pendiente | Medición | ¿Ajustable? |
|---|---|---|---|---|
| P6 | Cap.3 p27 → p28 | Hueco ~360pt | La **Fig. 3.1 mide 524pt** y solo hay 362pt libres. Faltan 162pt | No sin reducir la figura a ~0,55 de ancho (la mitad de lo que pide §17) |
| P7 | Cap.2 p16 → p17 | Hueco ~350pt | Fig. 2.2 vectorial, más alta que el hueco | No, mismo caso que P6 |
| P8 | Cap.3 p29 → p30 | Hueco 275pt | **Fig. 3.2 mide 315pt**, hay 215pt. Faltan 100pt ≈ 6 líneas | No sin reducir la figura a ~0,60 de ancho |
| P9 | Cap.3 p33 → p34 | Hueco 232pt | **Fig. 3.5 mide 276pt**, hay 172pt. Faltan 104pt ≈ 6 líneas | No sin reducir la figura a ~0,55 de ancho |

**El conflicto de fondo:** §17 exige que la figura esté **en la subsección donde se la menciona** y con ancho 0,85–0,92. Cumplir ambas cosas obliga a figuras altas que no entran en el espacio restante, y el hueco es la consecuencia. La forma de cerrarlo es elegir:aggedumplir §17 en tamaño, o aceptar el hueco.

Alternativas evaluadas y descartadas: **agrupar texto** para llenar el hueco obliga a escribir ~12 líneas de relleno; **reducir la figura** choca con el ancho que fija §17.

**Falsa alarma resuelta:** el hueco de **541pt en p40 no es un problema**: es la última página del Capítulo 3, y `\chapter` fuerza salto de página. Los huecos al final de capítulo son normales y no los marcó la corrección.

## Pregunta abierta para la cátedra

| ID | Asunto | Estado |
|---|---|---|
| P9 | Corrección: *"puede ser que sea una fuente distinta a la de la plantilla?"* | **Respondida con evidencia:** la fuente es la misma. `MastersDoctoralThesis.cls:205` carga `\RequirePackage{palatino}` en la plantilla y en la memoria, y los `.cls` son idénticos (md5 `d3db1adf`). El cuerpo renderiza `URWPalladioL-Roma` 10.9pt en ambos. Lo que la corrector vio fue que `\textsc` **finge** versalitas escalando Palatino al 80% (8.7pt), por eso las cabeceras parecían otra tipografía. **Resuelto al quitar `\textsc`** |

---

*Actualizado: 2026-09-30 — correcciones de María Carina Roldán sobre la entrega 4 (35 comentarios). Al resolver un pendiente, mover la fila a "Correcciones resueltas" con la evidencia.*