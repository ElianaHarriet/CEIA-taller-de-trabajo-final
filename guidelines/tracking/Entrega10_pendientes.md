# Entrega 10 — correcciones de la V9

**Origen:** devolución de María Carina Roldán (noviembre de 2026) sobre la V9 (58 pág., 7 anotaciones).
Fuente: PDF anotado en Drive (id `172zQbsm5PThJnSk0XX-Wy2_Fpbx0OV5r`).
Texto de la devolución: "Está muy bien todo. Solo te dejo un par de ajustes: espacios en blanco
que hay que evitar, revisar un par de temas de redacción en el capítulo 5. El resto está todo bien.
Cuando tengas eso resuelto, lo subís, lo reviso, y la memoria ya quedaría aprobada de mi parte."

**Rama:** `entrega10` (desde `main` en `c1d8d0a`, que ya incluye el PR #9 de `entrega9`).
**Documento:** 58 páginas (misma extensión que la V9).

| ID | Pág. V9 | Corrección | Estado | Dónde |
|---|---|---|---|---|
| C1 | 1 | "Actualizar cuando tengas los jurados" | **abierto** | Portada: "Jurado 1/2/3 (a definir)". Depende de la cátedra |
| C2 | 23 | "agrandar un poco para que no quede espacio blanco abajo ni arriba" (Fig. 3.1) | cerrado | `Chapter3.tex`: 0,60 → 0,66 de caja. El pie de p23 pasa de ~110 pt libres a 35 pt |
| C3 | 26 | "agrandar un poco la figura" (Fig. 3.4, distribución antes/después del empalme) | cerrado | `Chapter3.tex`: 0,92 → `\textwidth`, y el PNG se regenera con proporción 11 × 4,8 (`fig2_figuras_distribucion.py`, `fig_3_3`). El pie de p26 pasa de 58 pt a 18 pt |
| C4 | 40 | "fijate si moviendo esto a la página siguiente, podés traer la tabla acá, para que no queden espacios en blanco" (Tabla 4.1) | cerrado | `Chapter4.tex`: la tabla estaba en `[H]` y por eso caía completa en p41 dejando ~190 pt en blanco al pie de p40. Pasa a `[!t]`: el texto de §4.2.1 completa p40 (23 pt libres) y la tabla encabeza p41 |
| C5 | 41 | "achicando un poco las otras columnas, seguro se puede poner esto en dos renglones y no en tres" | cerrado | `Chapter4.tex`: columnas 4,1 / 1,8 / 1,6 / 2,3 / 2,7 cm. "macro-F1 en la franja norte" queda en 2 líneas y "macro-F1" ya no se corta |
| C6 | 56 | "Si leés esta oración en voz alta, es confusa. Revisar." (§5.3) | cerrado | `Chapter5.tex`: "…el sesgo hacia el grupo subdominante: en la prueba externa, los cinco dominantes mal clasificados se asignan al subdominante y ningún subdominante se clasifica como dominante" |
| C7 | 56 | "quiénes requieren los datos? quiénes corrieron con éxito? Separaría la oración en dos." (§5.1) | cerrado | `Chapter5.tex`: "…produce 83 casos. De ellos, 60 se ejecutan sin datos procesados. Los 23 restantes son opcionales: requieren los datos del pipeline y, en la ejecución completa, corrieron con éxito." |

## Notas de implementación

- C3 obligó a cambiar el generador, no el `.tex` solamente: con `figsize=(11, 4)` la figura era
  demasiado alta para su ancho y al llevarla a `\textwidth` no aprovechaba el alto de la página.
  Con `(11, 4,8)` crece el área de trazado y el pie queda casi completo.
- C4: mover el `table` **antes** de su párrafo habría dejado la tabla sin mención previa
  (`check_orden_ref.py` lo marca). Se mantuvo el orden párrafo → tabla y se resolvió con `[!t]`.
- Por confusión de nombres de archivo se agrandó también `fig3_4_arquitectura.pdf` (Fig. 3.5,
  arquitectura del clasificador): quedó en `\textwidth` (era 0,88). Decisión de la autora:
  se deja así.
- La paginación no se movió: 58 páginas; Cap. 1 = 5, Cap. 2 = 5, Cap. 3 = 16 (15-20),
  Cap. 4 = 15 (10-15), Cap. 5 = 2.

## Validación

`validate_all.sh` ✅ (caracteres, resumen, prefijos, itálicas, monoespaciado, decimales, tablas,
figuras, orden de referencias, intro/citas, subsecciones, renderizado) · 0 `??` · sin párrafos
de más de 10 líneas · Cap. 3 y 4 dentro del rango pedido.

## Pendientes

| ID | Pendiente | Por qué | Acción sugerida |
|---|---|---|---|
| P1 | **Nombres de los jurados en la portada** | La portada dice "Jurado 1/2/3 (a definir)" | Completar cuando la cátedra los designe y regenerar la V10 |
| P2 | **Push de `entrega10` y PR** | La rama está commiteada en local (`86defa1`) pero no subida | Subir cuando la autora lo indique |
