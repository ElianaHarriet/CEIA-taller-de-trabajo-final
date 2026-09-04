# Scripts de ayuda — Taller TF

Scripts reproducibles usados para Entrega 1 (Cap. 1 + portada). No son parte de la memoria compilada, pero documentan cómo se generaron/copiaron figuras y se ajustó el LaTeX.

- `copy_chm_real.py` — copia CHM real derivado de `IA LIDAR Data 001.las` (Taller UNJu) a `memoria/Figures/fig1_1_CHM_real.png` y verifica.
- `fix_em_dash.py` — normaliza `—` a comas en `Chapter1.tex` y `memorianueva.tex` (estilo autor).
- `fix_tabla_estado_arte.py` — ajusta anchos de `tab:estado-arte` para evitar `Overfull`.

Uso:
```bash
python scripts/ayuda/copy_chm_real.py
python scripts/ayuda/fix_em_dash.py
```
