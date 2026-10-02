#!/usr/bin/env python3
"""
check_figuras.py — §17 Figuras mismo subsección, cerca y no pegadas
"""
import re, sys, pathlib

def check_file(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    issues = []
    # 1. Figuras pegadas: end{figure} seguido de begin{figure} sin \ref entre medio
    for i in range(len(lines)-2):
        if "end{figure}" in lines[i]:
            # busca próximo begin{figure} en próximas 4 líneas sin ref
            window = "\n".join(lines[i:i+6])
            if "begin{figure}" in window and "\\ref{fig" not in window and "\\ref{tab" not in window:
                issues.append((i+1, "FIGURAS PEGADAS §17: end{figure} seguido de begin{figure} sin párrafo \\ref entre medio → insertar párrafo de referencia"))
    # 2. Referencia lejos: \ref{fig solo en intro lejos de figura (heurística: figura sin ref en 15 líneas previas)
    for i, line in enumerate(lines, 1):
        if "begin{figure}" in line:
            prev = "\n".join(lines[max(0,i-16):i-1])
            if "\\ref{fig" not in prev and "\\ref{tab" not in prev:
                # busca si hay ref en líneas siguientes (figura antes de ref) → también warning
                nxt = "\n".join(lines[i:i+5])
                issues.append((i, "PROXIMIDAD §26: figure sin \\ref{fig en 15 líneas previas → acercar referencia textual"))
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
            print(f"\n❌ {f} — figuras (§17/§26):")
            for ln, msg in issues:
                print(f"  {f}:{ln}: {msg}")
        else:
            print(f"✅ {f} — figuras OK (§17/§26)")
    sys.exit(ec)

if __name__ == "__main__":
    main()
