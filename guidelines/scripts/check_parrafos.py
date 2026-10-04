#!/usr/bin/env python3
"""
check_parrafos.py — §28 Párrafos muy largos y líneas cortas
"""
import re, sys, pathlib

def check_file(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    # divide por líneas en blanco (párrafos)
    paragraphs = re.split(r"\n\s*\n", text)
    issues = []
    line_num = 1
    for para in paragraphs:
        lines = para.splitlines()
        # ignora tablas/figuras/latex blocks
        if "\\begin{table" in para or "\\begin{figure" in para or "\\begin{tabular" in para:
            line_num += len(lines)+1
            continue
        # cuenta solo texto narrativo (sin \section, \label, %)
        # bloques de configuracion de listings (\lstset, \lstdefinestyle) y settings: no son prosa
        if re.search(r"\\(lstset|lstdefinestyle|lstnewenvironment|hypersetup|setlength|renewcommand)\b", para):
            line_num += len(lines)+1
            continue
        # excluye prosa en bloques verbatim/lstlisting: no son parrafos redactados
        in_verbatim = False
        prose_lines = []
        for l in lines:
            st = l.strip()
            if re.match(r"\\begin\{(verbatim|lstlisting|minted|verbatim\*)\}", st):
                in_verbatim = True
                continue
            if re.match(r"\\end\{(verbatim|lstlisting|minted|verbatim\*)\}", st):
                in_verbatim = False
                continue
            if in_verbatim:
                continue
            prose_lines.append(l)
        lines = prose_lines
        # descarta lineas que son solo delimitadores LaTeX (}, ], ), etc.)
        text_lines = [l for l in lines if l.strip()
                      and not l.strip().startswith("\\")
                      and not l.strip().startswith("%")
                      and not re.fullmatch(r"[{}\[\]()]+", l.strip())]
        # estima largo: si >10 líneas de texto seguidas
        if len(text_lines) > 10:
            issues.append((line_num, f"PÁRRAFO MUY LARGO §28: {len(text_lines)} líneas (>10) → separar por ideas"))
        # última línea muy corta: última línea de texto <12 chars sin contar LaTeX
        if text_lines:
            last = re.sub(r"\\[a-z]+\{[^}]*\}", "", text_lines[-1]).strip()
            last = re.sub(r"\$[^$]+\$", "", last).strip()
            if 0 < len(last) < 12 and not last.startswith("\\"):
                issues.append((line_num + len(lines)-1, f"LÍNEA CORTA §28: última línea '{last}' <12 chars → reescribir/viuda"))
        line_num += len(lines)+1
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
            print(f"\n❌ {f} — párrafos (§28):")
            for ln, msg in issues:
                print(f"  {f}:{ln}: {msg}")
        else:
            print(f"✅ {f} — párrafos OK (§28)")
    sys.exit(ec)

if __name__ == "__main__":
    main()
