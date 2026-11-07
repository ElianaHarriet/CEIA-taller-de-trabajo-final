# Entrega 11 — correcciones de la V10 / redacción del feedback del director

**Origen:** devolución de María Carina Roldán (noviembre de 2026) sobre la V9/V10, más observaciones
del director (Martín Galarza, INTA EEA Yuto).

**Rama:** `entrega11` (desde `main` en `6cb08fa`, que incluye el PR #10 de `entrega10`).
**Documento:** 60 páginas (la V10 era 58).

## Anotaciones de la cátedra (ronda V9→V10)

| ID | Pág. | Corrección | Estado | Dónde |
|---|---|---|---|---|
| C1 | 1 | “Actualizar cuando tengas los jurados” | **abierto** | Portada: “Jurado 1/2/3 (a definir)” |
| C2 | 23 | “agrandar un poco para que no quede espacio blanco abajo ni arriba” (Fig. 3.1) | cerrado | `Chapter3.tex`: 0,60 → 0,66; pie de p23: ~110 → 35 pt |
| C3 | 26 | “agrandar un poco la figura” (Fig. 3.4) | cerrado | `Chapter3.tex`: 0,92 → `\textwidth`; PNG regenerada con `figsize=(11, 4,8)`; pie de p26: 58 → 18 pt |
| C4 | 40 | “fijate si moviendo esto a la página siguiente, podés traer la tabla acá” (Tabla 4.1) | cerrado | `Chapter4.tex`: `[H]` → `[!t]`; el párrafo se completa en p40 y la tabla arranca en p41 |
| C5 | 41 | “achicando un poco las otras columnas, seguro se puede poner esto en dos renglones y no en tres” | cerrado | `Chapter4.tex`: columnas 4,1 / 1,8 / 1,6 / 2,3 / 2,7; encabezado en 2 líneas |
| C6 | 56 | “Si leés esta oración en voz alta, es confusa. Revisar.” (§5.3) | cerrado | `Chapter5.tex`: reescrita del sesgo |
| C7 | 56 | “Esto queda raro en la oración…” (§5.1) | cerrado | `Chapter5.tex`: oración de la suite repartida |

## Comentario del director (ronda V10) y decisiones tomadas

- Anotación p41 (Tabla 4.1 corta el párrafo): **cerrado** (`Chapter4.tex`: tabla reubicada para
  no cortar el párrafo; se recortaron dos frases para que el corte coincida con un párrafo completo).
- **P1**: propuesta original vs. alcanzada / énfasis final positivo → **§5.1**.
- **P2**: sumar información (contexto del bosque) → **Cap. 1, §1.2** (Umbral al Chaco).
- **P3**: sumar claridad (A vs B de modelado) → **§5.2** (convivencia de dos estrategias).
- **P4**: ampliar validación → **no se aplica** en la memoria (entrega inminente; onboarding/handoff ahead).

## Pendientes

| ID | Pendiente | Por qué | Acción sugerida |
|---|---|---|---|
| P1 | **Nombres de los jurados** | Portada: “Jurado 1/2/3 (a definir)” | Completar cuando la cátedra designe; regenerar PDF |
| P2 | **Cambios P2/P3/P1** | Añadidos en esta ronda | Commit + regeneración de PDF (V11) |
| P3 | **Push de `entrega11`** | `0b06593`, `ec67fdf`, `62d41e7` listos | Subir y abrir PR |
| P4 | **Fecha de portada** | “diciembre de 2026” | Confirmar |

## Notas técnicas

- La última ronda (bloque B) empujó la paginación a **60 páginas** y dejó **Cap. 5 = 3 pág con contenido**
  (p55–57), por encima del rango del CSV (2 pág). Pendiente si se recorta o si el CSV se re-aplica.
