#!/usr/bin/env python3
"""
check_tablas.py — §27 Tablas cabecera rota y no cortar párrafo
"""
import re, sys, pathlib

def check_file(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    issues = []
    for i, line in enumerate(lines, 1):
        if "oprule" in line and "\\toprule" not in line:
            issues.append((i, "CABECERA ROTA §27: 'oprule' sin \\ → debe ser \\toprule"))
        if "extbf" in line and "\\text" not in line and "\\textbf" not in line:
            issues.append((i, "CABECERA ROTA §27: 'extbf' sin \\ → debe ser \\textbf o \\textsc"))
        # Regla 30/09/2026: la negrita se admite SOLO en la fila de cabecera,
        # que es la linea entre \toprule y \midrule. Antes se prohibia.
        # Todo en indices 0-based: cur = i-1 porque enumerate va desde 1.
        if "\\textbf" in line and "tabular" in "".join(lines[max(0,i-5):i+5]):
            cur = i - 1
            arriba = [k for k in range(cur - 1, max(-1, cur - 40), -1)
                      if lines[k].strip() == "\\toprule"]
            abajo = [k for k in range(cur + 1, min(len(lines), cur + 7))
                     if lines[k].strip() == "\\midrule"]
            if not (arriba and abajo and arriba[-1] < cur < abajo[0]):
                issues.append((i, "NEGRITA EN TABLA §12: \\textbf fuera de la cabecera → solo en la fila entre \\toprule y \\midrule"))
    # heurística tabla corta párrafo: \begin{table} sin referencia cercana
    for i, line in enumerate(lines, 1):
        if "\\begin{table}" in line:
            # mira 3 líneas previas, ignora \needspace
            window = "\n".join(lines[max(0,i-4):i-1])
            if "\\needspace" in window:
                continue
            prev = lines[i-2] if i>=2 else ""
            if prev.strip() and not prev.strip().startswith("%") and "\\ref" not in prev and prev.strip() != "":
                if len(prev.strip()) > 20 and "La tabla" not in prev and "Como se" not in prev:
                    # si window contiene La tabla, no es error
                    if "La tabla" in window or "Como se" in window:
                        continue
                    issues.append((i, "TABLA CORTA PÁRRAFO §27: \\begin{table} sin párrafo de referencia previo (\"La tabla X resume...\")"))
    return issues

def do_fix(path):
    p = pathlib.Path(path)
    txt = p.read_text(encoding="utf-8")
    orig = txt
    txt = txt.replace(" oprule", " \\toprule")
    txt = txt.replace("\noprule", "\n\\toprule")
    txt = re.sub(r"\bextbf\{", r"\\textsc{", txt)
    # \textbf en tabla -> \textsc (solo en entorno tabular)
    if txt != orig:
        p.write_text(txt, encoding="utf-8")
        print(f"  FIX {path}: oprule/extbf → \\toprule/\\textsc")
        return True
    return False

def main():
    fix = "--fix" in sys.argv
    files = [a for a in sys.argv[1:] if not a.startswith("-")] or ["memoria/Chapters/Chapter1.tex", "memoria/Chapters/Chapter2.tex"]
    if fix:
        for f in files:
            do_fix(f)
    ec = 0
    for f in files:
        p = pathlib.Path(f)
        if not p.exists(): continue
        issues = check_file(p)
        if issues:
            ec = 1
            print(f"\n❌ {f} — tablas (§27):")
            for ln, msg in issues:
                print(f"  {f}:{ln}: {msg}")
        else:
            print(f"✅ {f} — tablas OK (§27)")
    sys.exit(ec)

if __name__ == "__main__":
    main()
