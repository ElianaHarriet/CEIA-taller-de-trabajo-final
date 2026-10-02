#!/usr/bin/env python3
"""
check_cap2_cap3.py — §25 Cap2 solo fuentes originales, preparación en Cap3
Detecta términos que deben estar solo en Cap3 pero aparecen en Chapter2.tex
"""
import re, sys, pathlib

FORBIDDEN_IN_CAP2 = [
    (r"tree_features\.parquet", "tree_features.parquet → producto derivado, mover a Cap.3 (§25)"),
    (r"features_dictionary", "features_dictionary.yaml → mover a Cap.3 (§25)"),
    # max_distance y taxonomy solo si no es mención a Cap3 (ya filtrado arriba)
    (r"max_distance_m", "max_distance_m / empalme → preparación, mover a Cap.3 (§25)"),
    (r"hold-out.*26 individuos.*12 para prueba", "hold-out / partición detallada → mover a Cap.3 (§25)"),
    # pliegue/watershed en tabla framework no es preparación, ignorar
]

def check_file(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    issues = []
    for i, line in enumerate(text.splitlines(), 1):
        if "% allow-cap2" in line: continue
        for pat, msg in FORBIDDEN_IN_CAP2:
            if re.search(pat, line, re.IGNORECASE):
                # permite mención si es en una referencia a Cap3
                if "Chapter3" in line or "capítulo 3" in line.lower():
                    continue
                issues.append((i, msg, pat))
    return issues

def main():
    p = pathlib.Path("memoria/Chapters/Chapter2.tex")
    if not p.exists():
        print("SKIP Chapter2.tex no existe")
        sys.exit(0)
    issues = check_file(p)
    if issues:
        print(f"\n❌ {p} — Cap2 contiene preparación que va a Cap3 (§25):")
        for ln, msg, pat in issues:
            print(f"  {p}:{ln}: {msg} (patrón: {pat})")
        sys.exit(1)
    else:
        print(f"✅ {p} — Cap2/Cap3 separación OK (§25)")
        sys.exit(0)

if __name__ == "__main__":
    main()
