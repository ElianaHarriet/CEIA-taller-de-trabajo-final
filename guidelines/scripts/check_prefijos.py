#!/usr/bin/env python3
"""
check_prefijos.py — §9 Prefijos sin guión (intrasitio)
Uso: python3 check_prefijos.py memoria/Chapters/Chapter1.tex
"""
import re, sys, pathlib

PAT = re.compile(r"\b(intra|inter|multi|sub)-[a-záéíóú]+", re.IGNORECASE)
EXCEPT = re.compile(r"multi-scale|sub-sample|leaf-wise", re.IGNORECASE)  # términos ingleses técnicos permitidos

def check_file(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    issues = []
    for i, line in enumerate(text.splitlines(), 1):
        if "% allow-prefijo" in line:
            continue
        for m in PAT.finditer(line):
            w = m.group(0)
            if EXCEPT.search(w):
                continue
            # solo marca prefijos problemáticos en español (intrasitio, intersitio...)
            if w.lower().startswith("intra-") or w.lower().startswith("inter-"):
                issues.append((i, w))
    return issues

def do_fix(path):
    p = pathlib.Path(path)
    txt = p.read_text(encoding="utf-8")
    orig = txt
    txt = re.sub(r"\bintra-sitio\b", "intrasitio", txt, flags=re.IGNORECASE)
    txt = re.sub(r"\binter-sitio\b", "intersitio", txt, flags=re.IGNORECASE)
    if txt != orig:
        p.write_text(txt, encoding="utf-8")
        print(f"  FIX {path}: intra-sitio → intrasitio")
        return True
    return False

def main():
    fix = "--fix" in sys.argv
    files = [a for a in sys.argv[1:] if not a.startswith("-")] or ["memoria/Chapters/Chapter1.tex", "memoria/Chapters/Chapter2.tex", "memoria/memorianueva.tex"]
    if fix:
        for f in files:
            do_fix(f)
        # re-check
        files_arg = files
    else:
        files_arg = files
    ec = 0
    for f in files_arg:
        p = pathlib.Path(f)
        if not p.exists(): continue
        issues = check_file(p)
        if issues:
            ec = 1
            print(f"\n❌ {f} — prefijo con guión (§9):")
            for ln, w in issues:
                print(f"  {f}:{ln}: '{w}' → sin guión (intrasitio, no intra-sitio)")
        else:
            print(f"✅ {f} — prefijos OK (§9)")
    if fix and ec==0:
        print("✅ FIX prefijos aplicado")
    sys.exit(ec)

if __name__ == "__main__":
    main()
