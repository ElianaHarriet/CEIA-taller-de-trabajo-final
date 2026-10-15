#!/usr/bin/env python3
"""§17: cada figura/tabla debe estar en la misma subsección donde se la menciona por primera vez."""
import re, sys, pathlib

def analizar(path):
    lineas = pathlib.Path(path).read_text().split("\n")
    sec = sub = None
    cur = lambda: f"{sec or ''} > {sub}" if sub else (sec or "(inicio)")
    refs, objs, pend = {}, {}, None
    for i, ln in enumerate(lineas, 1):
        if re.match(r"\s*\\chapter\{", ln):
            sec = sub = None; continue
        m = re.match(r"\s*\\section\{(.+?)\}", ln)
        if m:
            sec = re.sub(r"\\[a-zA-Z]+\{.*?\}", "", m.group(1)).strip(); sub = None; continue
        m = re.match(r"\s*\\subsection\{(.+?)\}", ln)
        if m:
            sub = re.sub(r"\\[a-zA-Z]+\{.*?\}", "", m.group(1)).strip(); continue
        if re.search(r"\\begin\{(figure|table)\}", ln):
            pend = ("figura" if "figure" in ln else "tabla", cur(), i)
        if "\\label{" in ln and pend:
            lab = re.search(r"\\label\{(.+?)\}", ln).group(1)
            objs[lab] = (pend[0], pend[1], pend[2]); pend = None
        for lab in re.findall(r"\\(?:ref|autoref)\{([^}]+)\}", ln):
            refs.setdefault(lab, (cur(), i))
    return refs, objs

mal = 0
for f in sys.argv[1:]:
    refs, objs = analizar(f)
    if not objs: continue
    print(f"\n=== {pathlib.Path(f).name} ===")
    for lab, (tipo, so, lo) in objs.items():
        r = refs.get(lab)
        if not r:
            print(f"  {tipo:7} {lab:34} SIN MENCIÓN (obj '{so[:30]}' L{lo})"); mal += 1; continue
        sr, lr = r
        ok = sr == so
        mal += (not ok)
        print(f"  {tipo:7} {lab:34} {'OK' if ok else '<<< VIOLA'}")
        if not ok:
            print(f"          mención L{lr} en '{sr[:46]}'  |  objeto L{lo} en '{so[:46]}'")
print(f"\n{'TODO OK' if mal==0 else str(mal)+' VIOLACIONES'}")
sys.exit(mal)
