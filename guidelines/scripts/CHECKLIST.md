# Checklist Pre-Entrega (imprimible)

Marcar antes de `git push` o `latexmk -pdf`:

- [ ] `bash guidelines/scripts/validate_all.sh` → 0 errores
- [ ] Sin `intra-sitio` (usar `intrasitio`) — `grep -r intra-sitio memoria/`
- [ ] Resumen: `En el contexto de la Carrera...` + sin `intra-sitio` + coma `profundo, y`
- [ ] Itálicas: solo aclara sigla (`Light Detection...`), resto regular
- [ ] Mono: `\texttt{}` solo literales (`batch_size`, rutas)
- [ ] Tablas: `\toprule`/`\textsc`, sin `oprule`, texto izquierda con punto
- [ ] Intro Cap2 sin `(tabla \ref`, sin `Todo lo propio...`
- [ ] Cap2 sin `tree_features`/`taxonomy.yaml`/`hold-out` (va a Cap3)
- [ ] Figs: misma subsección, `\ref` cerca, no pegadas (párrafo entre 2.1/2.2)
- [ ] Párrafos ≤8 líneas, última línea no corta (1 palabra)
- [ ] Sin `\textcolor{orange}` — `grep -r orange memoria/`
- [ ] Compila: `cd memoria && latexmk -pdf memorianueva.tex` sin Overfull >10pt
- [ ] PDF 33p aprox, sin naranja, versión en `entregas/versiones/`

Fecha: ________  Revisó: ________  Firma: ________
