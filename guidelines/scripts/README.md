# Kit de Validación — Academic Style Guidelines v3.2

**Ubicación:** `guidelines/scripts/` (versionado en git)  
**Propósito:** Validar cada § de `../Academic Style Guidelines.md` con un comando, sin revisar manualmente 32 reglas. Incluye auto-fix mecánico.

## Uso rápido

```bash
bash guidelines/scripts/validate_all.sh                 # valida (ciego)
bash guidelines/scripts/validate_all.sh --fix           # auto-fixa prefijos/oprule/itálicas seguras + re-valida
python3 guidelines/scripts/check_italica.py memoria/Chapters/Chapter2.tex --fix
# Pre-commit hook (bloquea commit si falla)
cp guidelines/scripts/hooks/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
# Checklist imprimible antes de entrega
cat guidelines/scripts/CHECKLIST.md
```

Cada script devuelve:
- **0** = OK
- **1** = violación encontrada (lista líneas)
- Prints `file:line` para ir directo con `code --goto`.

## Scripts

| Script | § | Qué valida | Falsos positivos permitidos |
|--------|---|------------|------------------------------|
| `check_italica.py` | 3 | `\textit{}` lista + marca sospechosos (`Baseline`, `point cloud*`, `DataLoader`, `LayerNorm`, `Gradient boosting`, `Random Forest` concepto) | `Light Detection and Ranging`, `DTM/DSM`, `e.g.` OK |
| `check_prefijos.py` | 9 | `intra-sitio`, `intra-`, `inter-` con guión | `intra-INTA` (mayúscula) permitido |
| `check_decimales.py` | 4 | `[0-9]\.[0-9]` en texto narrativo | `LAS 1.2/1.4`, `width=0.92`, literales `\texttt{0.001}` permitidos |
| `check_monoespaciado.py` | 19 | `\texttt{}` sin `_` ni `/` ni `.` (genérico) y `\texttt{.las}` | whitelisted: `batch_size`, `tree_features.parquet`, rutas |
| `check_figuras.py` | 17 | `end{figure}`→`begin{figure}` sin `\ref` entre medio; `\ref{fig` lejos (>15 líneas) | floats con `[htbp]` OK si hay `\needspace` |
| `check_cap2_cap3.py` | 25 | `tree_features`, `taxonomy.yaml`, `features_dictionary`, `max_distance`, `hold-out`, `pliegue`, `empalme` en `Chapter2.tex` | mención en `\ref{Chapter3}` OK |
| `check_tablas.py` | 27 | `oprule` sin `\`, `extbf` sin `\`, `textbf` en tabla, tabla que corta párrafo (tabla entre líneas de mismo párrafo) | `longtable` OK |
| `check_intro_citas.py` | 10,29 | `(tabla \ref` o `\cite` en primeras 10 líneas de cada `\chapter`/`\section` intro | referencia en cuerpo OK |
| `check_parrafos.py` | 28 | párrafos >10 líneas (cuenta `\\` o líneas sin blank), última línea <12 chars | listas/tablas OK |
| `check_resumen.py` | 14 | `Con base en la Carrera`, `intra-sitio` en `memorianueva.tex` abstract | — |
| `validate_all.sh` | — | Orquesta todos los anteriores, resumen con colores | — |

## Flujo recomendado pre-entrega

```bash
# 1. Validar todo
bash guidelines/scripts/validate_all.sh > /tmp/validate.log 2>&1
cat /tmp/validate.log

# 2. Ver PDF y buscar naranja
grep -r "textcolor{orange}" memoria/ && echo "ERROR: queda naranja"

# 3. Compilar y ver warnings
cd memoria && latexmk -pdf memorianueva.tex 2>&1 | grep -E "Overfull|Underfull|Warning"
```

## Notas

- Todos los scripts son **heurísticos**: marcan sospechosos, el humano decide. Ej. `\textit{point cloud}` siempre es warning aunque sea en una cita.
- Para desactivar un falso positivo, añadir `% allow-italica` al final de la línea o configurar `ALLOWLIST` al inicio del script.
- Añadir nueva regla: crear `check_<nombre>.py` + entrada en `validate_all.sh` + fila en tabla de `../Academic Style Guidelines.md` Apéndice B.
