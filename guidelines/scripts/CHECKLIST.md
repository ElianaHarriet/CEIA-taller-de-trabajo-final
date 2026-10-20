# Checklist Pre-Entrega (imprimible)

Marcar antes de `git push` o `latexmk -pdf`:

## Automático (si falla, no se entrega)

- [ ] `bash guidelines/scripts/validate_all.sh` → 0 errores
- [ ] `python3 guidelines/scripts/check_rendered.py` → figuras y tablas en su subsección
- [ ] `python3 guidelines/scripts/check_subseccion.py memoria/Chapters/Chapter*.tex` → TODO OK
- [ ] `python3 guidelines/scripts/check_orden_ref.py memoria/Chapters/Chapter*.tex` → toda figura y tabla se menciona antes de aparecer, sin llaves desbalanceadas
- [ ] `python3 guidelines/scripts/check_orden_render.py memoria/memorianueva.pdf` → lo mismo, sobre el PDF renderizado (después de compilar)
- [ ] `python3 guidelines/scripts/check_caracteres.py` → sin ideogramas ni alfabetos CJK
- [ ] `python3 guidelines/scripts/parrafos_largos.py` → ningún párrafo de más de 10 líneas
- [ ] Compila: `cd memoria && latexmk -pdf memorianueva.tex` sin Overfull >10pt y sin `??`

## Estilo

- [ ] Sin `intra-sitio` (usar `intrasitio`) — `grep -r intra-sitio memoria/`
- [ ] Resumen: `En el contexto de la Carrera...` + sin `intra-sitio` + coma `profundo, y`
- [ ] Itálicas: solo aclara sigla (`Light Detection...`), resto regular
- [ ] Mono: `\texttt{}` solo literales (`batch_size`, rutas)
- [ ] Comas: **coma antes de "y" solo en enumeraciones de tres o más elementos**; sin coma entre sujeto y predicado (§30)
- [ ] Párrafos ≤10 líneas, última línea no corta (1 palabra)
- [ ] Sin `\textcolor{orange}` — `grep -r orange memoria/`

## Tablas

- [ ] `\toprule` + `\midrule` de cabecera + `\bottomrule`; **ningún `\midrule` entre filas de datos** (§22)
- [ ] Cabeceras en `\textbf{...}` en frase; **sin `\textsc{}`**; sin `oprule` ni `extbf` cortados
- [ ] Texto de las celdas alineado a la izquierda, con punto solo en las celdas de texto
- [ ] Misma fuente que el cuerpo (sin `\small`/`\footnotesize`)

## Figuras y tablas

- [ ] Figs: misma subsección, `\ref` cerca, no pegadas (párrafo entre 2.1/2.2)
- [ ] Toda figura y tabla se **menciona antes** de aparecer (no solo cerca)
- [ ] Ancho en la banda 0,85–0,92, salvo las excepciones listadas en §17.2
- [ ] **Letra legible**: la figura no se inserta tan angosta que el texto interno quede por debajo de ~7 pt (§17.2)
- [ ] Caption de figura de 2 líneas

## Capítulos

- [ ] Intro Cap2 sin `(tabla \ref`, sin `Todo lo propio...`
- [ ] Cap2 sin `tree_features`/`taxonomy.yaml`/`hold-out` (va a Cap3)
- [ ] Extensión dentro de lo pedido por la cátedra: Cap. 1 = 5, Cap. 2 = 5, Cap. 3 = 15-20, Cap. 4 = 10-15 páginas de contenido
- [ ] Sin bandas blancas al pie de página en mitad de capítulo: si un objeto alto deja hueco, usar `[!t]` (§17.2)

## Cierre

- [ ] Sin naranja, versión en `entregas/versiones/`, PDF compilado desde cero
- [ ] Tracking de pendientes actualizado en `guidelines/tracking/`

Fecha: ________  Revisó: ________  Firma: ________
