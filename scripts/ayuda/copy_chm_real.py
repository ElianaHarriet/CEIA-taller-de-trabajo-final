"""Copia CHM real con copas desde CEIA-proyecto_final/lab a memoria/Figures.
Origen: data preliminar IA LIDAR Data 001.las (4,2 GB) -> lab/outputs/figures/17_CHM_con_copas.png
Destino: memoria/Figures/fig1_1_CHM_real.png (Figura 1.1, CSV 1.1 imagen ilustrativa).
Requiere: repo CEIA-proyecto_final clonado en ../CEIA-proyecto_final
"""
import pathlib, shutil, sys
src = pathlib.Path(__file__).resolve().parents[2].parent / "CEIA-proyecto_final/lab/outputs/figures/17_CHM_con_copas.png"
# fallback si se ejecuta desde taller repo
if not src.exists():
    src = pathlib.Path("/Users/elianah/fiuba/CEIA/CEIA-proyecto_final/lab/outputs/figures/17_CHM_con_copas.png")
dst = pathlib.Path(__file__).resolve().parents[2] / "memoria/Figures/fig1_1_CHM_real.png"
# alt when running from repo root
if not dst.parent.exists():
    dst = pathlib.Path("memoria/Figures/fig1_1_CHM_real.png")
shutil.copy(src, dst)
print(f"copiado {src} -> {dst} ({dst.stat().st_size} bytes)")
# verificación caption esperado en Chapter1.tex
ch1 = pathlib.Path("memoria/Chapters/Chapter1.tex")
if "fig1_1_CHM_real.png" in ch1.read_text(encoding="utf-8"):
    print("Chapter1.tex ya apunta a fig1_1_CHM_real.png")
else:
    print("ADVERTENCIA: Chapter1.tex aún apunta a fig1_1_CHM_copas.png", file=sys.stderr)
