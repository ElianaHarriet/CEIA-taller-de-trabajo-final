#!/usr/bin/env python3
"""
check_intro_citas.py — §10/§29 Intro sin citas a tablas/figuras
"""
import re, sys, pathlib

def check_file(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    issues = []
    # solo capítulo intro (primer párrafo tras \chapter, no secciones)
    for i, line in enumerate(lines, 1):
        if "\\chapter" in line:
            window = "\n".join(lines[i:i+10])
            for j, l in enumerate(lines[i:i+10], i+1):
                if re.search(r"\(tabla \\ref|\(figura \\ref|tabla \\ref", l):
                    issues.append((j, "INTRO CON CITA §10/§29: intro no debe citar (tabla \\ref / figura \\ref) → mover cita al cuerpo"))
                if "Todo lo propio del pipeline" in l:
                    issues.append((j, "FRASE REDUNDANTE §29: 'Todo lo propio del pipeline...' → eliminar en intro"))
    return issues

def main():
    files = sys.argv[1:] or ["memoria/Chapters/Chapter2.tex"]
    ec = 0
    for f in files:
        p = pathlib.Path(f)
        if not p.exists(): continue
        issues = check_file(p)
        if issues:
            ec = 1
            print(f"\n❌ {f} — intro con citas (§10/§29):")
            for ln, msg in issues:
                print(f"  {f}:{ln}: {msg}")
        else:
            print(f"✅ {f} — intro OK (§10/§29)")
    sys.exit(ec)

if __name__ == "__main__":
    main()
