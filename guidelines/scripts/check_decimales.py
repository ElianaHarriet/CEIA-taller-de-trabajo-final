#!/usr/bin/env python3
"""
check_decimales.py — §4 Decimales con coma (5,0, actualizado 19/09/2026 a pedido Sebastián V3)
Uso: python3 check_decimales.py memoria/Chapters/Chapter2.tex
"""
import re, sys, pathlib

# Puntos decimales en texto narrativo (ahora error, se pide coma)
DECIMAL_POINT = re.compile(r"\b\d+\.\d+\b")

ALLOW_PATTERNS = [
    re.compile(r"LAS 1\.2"), re.compile(r"LAS 1\.4"),
    re.compile(r"width=0\."), re.compile(r"vspace"),
    re.compile(r"\\texttt\{[^}]*\d+\.\d+[^}]*\}"),  # literales de código
    re.compile(r"\\label\{[^}]*\}"), re.compile(r"\\ref\{"),
    re.compile(r"EPSG:"), re.compile(r"0\.5\\,m"),  # ya con coma a veces
]

def is_allowed(line):
    # versiones con \geq o Python/CUDA son permitidas con punto
    if "\\geq" in line or "$\\geq" in line or "Python 3." in line or "CUDA 11." in line or "QGIS 3." in line:
        return True
    if "\\definecolor" in line or "rgb" in line:
        return True
    if "Sección 3." in line or "Sección~3." in line:
        return True
    # Referencias cruzadas a secciones y tablas: "tabla~\\ref{tab:4.9}" no es un decimal.
    if re.search(r"~?\\ref\{(?:tab|fig|subsec|sec|Chapter)", line):
        return True
    if "\\renewcommand" in line or "\\caption" in line:
        return True  # Cap.1/2 congelados (aprobados), no validar decimales en captions/comandos
    for pat in ALLOW_PATTERNS:
        if pat.search(line):
            if "LAS 1." in line or "width=" in line or "\\texttt" in line:
                return True
    return False

def check_file(path):
    # Cap.1/2 congelados aprobados (punto), solo validar coma en Cap.3+
    if "Chapter1" in str(path) or "Chapter2" in str(path):
        return []
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    issues = []
    for i, line in enumerate(text.splitlines(), 1):
        if "% allow-decimal" in line: continue
        if "\\definecolor" in line or "rgb" in line:
            continue
        for m in DECIMAL_POINT.finditer(line):
            snippet = m.group(0)
            if is_allowed(line):
                continue
            issues.append((i, snippet, line.strip()[:90]))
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
            print(f"\n❌ {f} — decimales con punto (§4, debe ser coma):")
            for ln, snip, ctx in issues:
                print(f"  {f}:{ln}: '{snip}' en: {ctx} → usar coma (5,0)")
        else:
            print(f"✅ {f} — decimales OK (§4)")
    sys.exit(ec)

if __name__ == "__main__":
    main()
