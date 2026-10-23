# Entrega 8 — correcciones de la V6 y la V7

**Origen:** devolución de María Carina Roldán (20/10/2026) sobre la V7 (64 pág., 11 resaltados) y
la V6 (59 pág., 15 resaltados). Correcciones pedidas para la primera fecha de entrega de TTFB
(el formulario de TTFB es otro, no el de TTFA). El taller queda aprobado.

**Rama:** `entrega8` (desde `main` en `f195108`).
**Documento:** 62 páginas (la V7 tenía 64).

| ID | Origen | Corrección | Estado | Dónde |
|---|---|---|---|---|
| E1 | V7 p27 | "no repetir pipeline tan seguido" | cerrado (20/10, 2ª ronda) | La intro del **capítulo 3** decía "del pipeline. Se detalla el pipeline de datos...": dos veces en frases seguidas. Ahora es una sola frase. También se había quitado una repetición parecida en §3.1 |
| E2 | V7 p30 | "no es necesaria la aclaración" | cerrado | §3.1.5: se quitó "(sección 3.1)" |
| E3 | V7 p31 | "esta oración no se entiende. revisar." | cerrado | §3.2.1: reescrita |
| E4 | V7 p32 | "faltan varias tildes: máximo, optimización, entropía" | cerrado | `fig3_4_arquitectura.dot` regenerada |
| E5 | V7 p33 | "65 535," | cerrado | `65\,535` |
| E6 | V7 p34 | "evitar los espacios en blanco" | cerrado | banda de 148pt eliminada con `[!t]` |
| E7 | V7 p36 | "minúscula" | cerrado | "valores explorados" |
| E8 | V7 p38 | "tilde" | cerrado | "más adelante" |
| E9 | V7 p40 | "revisar para que no quede pegado" | cerrado | Tabla 3.6: columnas 5,25/4,90/3,05 |
| E10 | V7 p40 | "punto final (aplica a toda la columna)" | cerrado | Tabla 3.6: las 8 celdas de "Propósito" |
| E11 | V7 p45 | "no olvidar las correcciones pendientes de la V6" | cerrado | los 15 de la V6, aplicados |
| E12 | V6 p22 | "no dejar espacios vacíos; traer la sección 2.2 abajo de la tabla" | ya cumplido en la V7 | — |
| E13 | V6 p26 | "poner la tabla en la parte superior de la página" | **cerrado en el fondo, no en la letra** | La Tabla 2.3 ya no queda sola en una página centrada verticalmente: ahora está en el flujo, justo después de su mención, en una página llena. Ponerla literalmente arriba la dejaría **encima del título de §2.4 y antes de su mención**, lo que contradice la regla que la cátedra marcó dos veces ("la tabla debe ir después de que se la menciona") |
| E14 | V6 p28 | "evitar espacios en blanco" | **pendiente** | banda de 126pt al pie de la pág. 28 |
| E15 | V6 p43 | "la tabla debe ir después de que se la menciona" | cerrado (20/10, auditoría) | Tabla 4.3: la mención "Las tablas 4.2 y 4.3" estaba **después** de su leyenda. **Estaba abierta y la auditoría la había dado por cerrada** |
| E16 | V6 p45 | "No poner líneas divisorias ya que la plantilla no lo contempla" | cerrado | 8 `\midrule` interiores eliminados |
| E17 | V6 p45 | "evitar espacios en blancos" | cerrado | `[!t]` en la Tabla 4.7 |
| E18 | V6 p50 | "agrandar un poco la figura o la fuente, no se alcanza a leer" | cerrado | Fig. 4.3 de 0,62 a 0,88; **se aplicó el mismo criterio a la Fig. 4.2** (0,60 → 0,88), que tenía el mismo defecto |
| E19 | V6 p53 | "la tabla tiene que aparecer después de que se la menciona" | ya cumplido en la V7 | — |
| E20 | V6 p54 | "bibliotecas" | cerrado | "librerías" → "bibliotecas" |
| E21 | V6 p54 | "corregir" | ya cumplido en la V7 | "operates" → "operan" |
| E22 | V6 p54 | "'con las bibliotecas' o 'usando las bibliotecas'" | cerrado | "a través de" → "usando las" |
| E23 | V6 p55 | "corregir" | ya cumplido en la V7 | "co-lectados" → "recogidos" |
| E24 | V6 p56 | "acá hay una fila en blanco que sobra" | cerrado | `\` suelto al final del Cap. 4, eliminado |
| E25 | V6 p56 | "sin coma" | cerrado | "el código, y" → "el código y" |
| E26 | V6 p56 | "sin coma" | ya cumplido en la V7 | "gobernanza, y" (§4.4.6 eliminada en la V7) |

## Auditoría final (20/10/2026)

Revisión completa del documento después de aplicar los 26 comentarios.

**Corregido en la auditoría:**

| ID | Hallazgo | Corrección |
|---|---|---|
| A1 | **Hueco de 331 pt a mitad del Cap. 1** (pág. 18, el mayor del cuerpo): la Tabla 1.1 no entraba y la página quedaba con la mitad inferior vacía. Preexistente en la V7 | Se rebalancean las columnas de la Tabla 1.1 (1,9 / 2,4 / 2,6 / 2,3 / 3,5 cm) para que entre en la página. La tabla queda en la pág. 18 junto a §1.4 |
| A2 | **Build que terminaba con exit 12** en todos los casos: la cabecera de la Tabla 4.7 había quedado con una llave desbalanceada, lo que rompía el entorno `table` y dejaba cinco labels del Cap. 4 apuntando al número de sección en vez del de su objeto | Caption restaurado. El build desde cero sale **exit 0** |
| A3 | **La Tabla 4.8 citada después de su leyenda** (mismo defecto que la 4.3) | La mención "La tabla~\ref{tab:errores-confusion} admite una lectura..." estaba después de la tabla. Se mueve la mención al párrafo previo y el cierre pasa a "Esa matriz admite..." |
| A4 | **El chequeo automático tenía un punto ciego** que dejó pasar las dos tablas: buscar "tabla 4.3" en el texto del PDF no encuentra la mención "Las tablas 4.2 y 4.3", porque la forma plural deja el número a medio camino de "tabla" | Se escribe `check_orden_ref.py`, que verifica sobre el fuente que el primer `\ref` de cada figura y tabla sea anterior a su `\label`. Se integra a `validate_all.sh` y al checklist. Los `\ref` a secciones no se controlan: una referencia cruzada a una sección posterior es normal |
| A5 | **Una llave de más en el caption de la Tabla 4.12** cerraba el entorno `table` antes de tiempo. El `\label` quedaba fuera del flotante y capturaba el número de la subsección: el texto decía *"la tabla 4.4.1"* cuando quería decir *"la tabla 4.12"*. Un error factual, y además dejaba el build en un ciclo de reruns | Llave eliminada. `\newlabel{tab:etapas}` vuelve a dar 4.12 y el build sale exit 0 |
| A6 | **El paso de `[H]` a `[!t]` rompió el orden mención/leyenda en el PDF** de las Tablas 3.3, 4.7 y 4.12: con un flotante diferido la leyenda queda arriba del párrafo que la menciona, que es lo que la cátedra pidió evitar. En el fuente el orden estaba bien, por eso ningún chequeo lo veía | Las tres vuelven a `[H]`, que garantiza el número correcto y la mención antes |
| A7 | **Dos puntos ciegos en los chequeos**: (a) buscar "tabla 4.3" en el texto del PDF no encuentra "Las tablas 4.2 y 4.3", por la forma plural; (b) el control sobre el fuente no alcanza, porque con un flotante diferido el PDF queda fuera de orden aunque el fuente esté bien. Y una tercera causa, la llave de más, no la detectaba ninguno | Se escriben `check_orden_ref.py` (fuente, con control de llaves) y `check_orden_render.py` (PDF renderizado). Los dos están en `validate_all.sh` y en el checklist |
| A9 | **Banda de 126pt a mitad del Cap. 3** (pág. 28): las Figs. 3.2 y 3.3 miden 350pt y 280pt, y juntas ocupan una página entera, así que ninguna entra en los 126pt que quedaban. Ninguna figura se puede encoger sin volverla ilegible | Cerrada con un párrafo en §3.1.2 sobre el criterio multirresolución (por qué el CHM va a 0,5 m y los rasters a 2,0 m), que es contenido que el documento dejaba implícito y que ocupa exactamente las 10 líneas que faltaban. La banda desapareció y el documento sigue en 62 páginas |
| A10 | **Instrumentación de depuración** (`\G@refundefinedtrue` redefinido para imprimir un `@@TRIG`) que había quedado en el preámbulo de `memorianueva.tex` de la ronda anterior | Eliminada |

**Verificado sin cambios:** numeración de figuras y tablas sin huecos (16 figuras, 25 tablas); las 41 se mencionan antes o en la misma página que su leyenda; los índices cuadran con las páginas reales; las 87 referencias internas resuelven; las 15 citas están en el `.bbl`; los datos de la Tabla 4.12 suman las 59 etapas del grafo; los parámetros de la Tabla 3.3 coinciden con `params.yaml`; las ocho herramientas de la Tabla 3.6 existen y sus rutas por defecto coinciden con el código; las rutas citadas (`herramientas/qgis/estilos/`, `make_qgis_project.py`, `inspect_tree.py`) existen; los ocho anchos de figura fuera de la banda documentados en §17.2 coinciden con el documento; texto sin dobles espacios, sin espacios antes de la puntuación y sin anglicismos en la prosa.

## Pendientes

| ID | Pendiente | Por qué | Acción sugerida |
|---|---|---|---|
| P1 | **§4.4.6 "Requisitos de despliegue en el INTA" y su Tabla 4.16** | La V7 las eliminó para bajar el Cap. 4 de 16 a 15 páginas. La cátedra no lo pidió y 3 de sus comentarios de la V6 estaban dentro de esa subsección | **cerrado (20/10)**: la subsección se recuperó como prosa, sin tabla. Sus 6 requisitos (memoria, disco, procesador, tiempo incremental, tiempo con búsqueda, GPU) ya estaban casi todos en el texto que la acompañaba, así que la tabla era redundante. Con la prosa el Cap. 4 sigue en 15 páginas y además se cierra la banda de 419 pt que quedaba al final del capítulo |
| P6 | **Aviso "There were undefined references" en el log** | No es una referencia rota: verificado que las 87 referencias internas resuelven y las 15 citas están en el `.bbl`. Es `biblatex` pidiendo un rerun de LaTeX (`\blx@rerun@latex` en `biblatex.sty:1614`), que reusa el mecanismo de aviso de LaTeX. Con `backend=bibtex` (forzado por la clase) el control file se escribe como `memorianueva-blx.bib` y la comparación con el `.bbl` no estabiliza | Es una línea cosmética: el PDF no tiene ningún `??` y el build sale exit 0. Se cierra si la clase pasa a `backend=biber` |
| P2 | **Banda blanca de 126pt al pie de la pág. 28** | Es estructural: las Figs. 3.2 y 3.3 miden 350pt y 280pt y no entran en los 126pt que quedan. La alternativa (dejar que el texto de §3.1.3 fluyera) movía las figuras de subsección, que `check_rendered.py` detecta | **cerrado (20/10)**: se agregó a §3.1.2 un párrafo sobre el criterio multirresolución (por qué el CHM va a 0,5 m y los rasters a 2,0 m), que ocupa exactamente las 10 líneas que faltaban |
| P7 | **Pág. 19 con 365pt en blanco (cierre del Cap. 1)** | Es el cierre de capítulo: la pág. siguiente es el verso en blanco y el Cap. 2 arranca en el recto. Preexistente en la V7 | Ninguna: la alternativa (dejar la Tabla 1.1 en la pág. 19) devolvía un hueco de 331pt a mitad de capítulo, que es lo que la cátedra marcó |
| P9 | **El otro `(sección 3.1)` de la pág. 34** | El documento tiene 22 punteros a secciones, un estilo deliberado y consistente, y solo uno era redundante ("en esta sección" + "(sección 3.1)" en la misma oración), que es el que marcó la cátedra y ya está corregido. El de la pág. 34 no dice "esta sección": es un puntero entre paréntesis como los otros 21 | **se deja**: no es la construcción redundante que ella señaló, y sacarlo dejaría un hueco en un estilo consistente |
| P10 | **La Tabla 2.3 en la parte superior de la página (E13)** | Ponerla literalmente arriba la deja encima del título de §2.4 y antes de su mención, contra la regla que la cátedra marcó dos veces | **se deja**: el defecto que ella señaló (la tabla sola en una página, centrada verticalmente) ya no existe; ahora está en el flujo, después de su mención, en una página llena |
| P11 | **Cap. 5 (Conclusiones): texto de plantilla** | `Chapters/Chapter5.tex` nunca se redactó (37 líneas, sin tocar desde `c2ce769`, entrega 1): conserva el instructivo de la cátedra y las preguntas guía, y así sale en la pág. 45. Lo detecté el 23/10 al medir paginación | **queda intacto por decisión de la autora (23/10)**: no hay que escribir el Cap. 5; no reabrir este punto ni "corregir" el PDF por este tema |
| P8 | **Banda de 103pt al pie de la pág. 44** | Fin de la subsección 4.2.1, antes de un párrafo largo | Ninguna: 103pt son 3,6 cm |
| P3 | **Regenerar las Figs. 4.2 y 4.3 con el lienzo angosto** | El generador `memoria/Figures/fig4_error_figures.py` usa `figsize=(6, ...)` a 180 dpi. Angostando el lienzo a 4,2 pulgadas y subiendo la fuente a 10,5, la letra final sube a ~8,4 pt **sin ocupar más página** | Requiere `data/06_reporting/error_analysis/error_report.json` del pipeline y `seaborn`, que no están en el repositorio. Con esos datos, el cambio es de dos números en el generador |
| P4 | **F1 — Nombres de los jurados** | La portada dice "Jurado 1/2/3 (a definir)" | Completar antes de la entrega |
| P5 | **F2 — Fecha de la portada** | Dice "diciembre de 2026" | Confirmar con la cátedra |

## Cambios de guidelines que salieron de esta ronda

- **§22 y §27**: regla nueva de líneas divisorias — solo las tres de la plantilla, ninguna entre filas de datos.
- **§30**: la coma antes de "y" queda acotada a enumeraciones de tres o más elementos, con los dos contraejemplos de la cátedra.
- **§17.2**: se reescribe el criterio de especificador de flotante y se documenta `[!t]`. Se listan las ocho figuras fuera de la banda de ancho con su motivo.
- **§8, §28 y §11**: el límite de párrafo queda unificado en 10 líneas (antes había cuatro números distintos). `parrafos_largos.py` pasa a usar 10.
- **§33** (nuevo): registro de los 26 comentarios y de las tres lecciones.
- **`CHECKLIST.md`**: reescrito. Estaba desactualizado en tres cosas (`\textsc{}`, "PDF 33p aprox" y el criterio de párrafos) y no tenía la regla de líneas divisorias.

## Estado de validación

```
build desde cero   exit 0 · 0 errores · 0 "??" · 0 Overfull en tablas
validate_all.sh    ✅ VALIDACIÓN OK
check_rendered.py  ✅
check_subseccion   ✅ TODO OK
check_caracteres   ✅
párrafos >10 líneas: 0
62 páginas | Cap. 1 = 5 | Cap. 2 = 5 | Cap. 3 = 16 | Cap. 4 = 15
```
