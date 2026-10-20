#!/usr/bin/env python3
"""
check_monoespaciado.py — §19 Monoespaciado solo para literales copiables
Uso: python3 check_monoespaciado.py memoria/Chapters/Chapter2.tex
"""
import re, sys, pathlib

# \texttt genérico sospechoso: si no contiene _ / . / /  → probablemente concepto, no literal
GENERIC_TEXTIT = re.compile(r"\\texttt\{[a-zA-Z ]+\}")  # ej \texttt{batch size} con espacio
BAD_LAS = re.compile(r"\\texttt\{\.las")

WHITELIST_SUBSTR = ["_", "/", ".parquet", ".yaml", ".shp", ".las", ".laz", "EPSG", "treeID", "params.yaml", "pyproject", "Sampler", "Interpolator", "KDTree", "Loader", "Norm", "Classifier", "Explainer", "dropout", "weight_decay", "EarlyStopping", "sbatch", "uv", "rasterio", "pyogrio", "dvc.yaml", "uv.lock", "predictions"]

def check_file(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    issues = []
    for i, line in enumerate(text.splitlines(), 1):
        if "% allow-mono" in line: continue
        if BAD_LAS.search(line):
            pass  # regla invertida 30/09/2026: las extensiones van SIEMPRE con \texttt (ver §15)
        for m in re.finditer(r"\\texttt\{([^}]+)\}", line):
            inner = m.group(1)
            # ignora comandos literales correctos
            if any(cmd in inner for cmd in ["--gres", "--checkpoint", "--freeze", "EPSG:", "sbatch", "dvc repro", "dvc status"]):
                continue
            # si tiene espacio y no tiene _ → sospechoso (ej \texttt{IA LIDAR Data} con espacios)
            if " " in inner and "_" not in inner and "/" not in inner and "EPSG" not in inner:
                # pero permite "Estructuras Memoria" si es nombre de archivo con espacios (caso especial)
                if inner.strip() == "IA LIDAR Data 001.las":
                    continue
                issues.append((i, f"SOSPECHOSO §19.2: \\texttt{{{inner}}} con espacio → ¿literal copiable? Si es concepto, usar regular"))
                continue
            # si no contiene marcador y es palabra sola, solo marca si no está en whitelist
            if not any(s in inner for s in WHITELIST_SUBSTR) and re.match(r"^[A-Za-z]+$", inner):
                if inner in ["seed", "scaler", "topology"]:
                    continue
                issues.append((i, f"REVISAR §19.1: \\texttt{{{inner}}} — ¿es literal de params.yaml/ruta? Si no, regular"))
    return issues

def main():
    files = sys.argv[1:] or ["memoria/Chapters/Chapter1.tex", "memoria/Chapters/Chapter2.tex"]
    ec = 0
    for f in files:
        p = pathlib.Path(f)
        if not p.exists(): continue
        issues = check_file(p)
        if issues:
            ec = 1
            print(f"\n❌ {f} — monoespaciado a revisar (§19):")
            for ln, msg in issues:
                print(f"  {f}:{ln}: {msg}")
        else:
            print(f"✅ {f} — monoespaciado OK (§19)")
    sys.exit(ec)

if __name__ == "__main__":
    main()
