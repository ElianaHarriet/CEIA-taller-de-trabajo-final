#!/usr/bin/env python3
"""
check_resumen.py — §14 Resumen
"""
import re, sys, pathlib

def main():
    p = pathlib.Path("memoria/memorianueva.tex")
    if not p.exists():
        p = pathlib.Path("memoria/memoriasample.tex")
        if not p.exists():
            print("SKIP resumen no encontrado")
            sys.exit(0)
    text = p.read_text(encoding="utf-8", errors="ignore")
    issues = []
    if "Con base en la Carrera" in text:
        issues.append("RESUMEN §14: 'Con base en la Carrera...' → debe ser 'En el contexto de la Carrera...'")
    if "intra-sitio" in text or "intra-sitio" in text.lower():
        issues.append("RESUMEN §9: 'intra-sitio' → 'intrasitio' sin guión")
    if "intra-sitio" in text:
        pass
    # verifica que abstract no tenga >2 párrafos (heurística)
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.S)
    if m:
        abstract = m.group(1)
        paras = [pp for pp in re.split(r"\n\s*\n", abstract) if pp.strip()]
        if len(paras) > 3:
            issues.append(f"RESUMEN §14: abstract con {len(paras)} párrafos → acotar a proyecto + vínculo + herramientas (2-3 párrafos)")
        if "profundo y" in abstract and "profundo, y" not in abstract:
            issues.append("RESUMEN §30: 'profundo y' sin coma → 'profundo, y'")
    if issues:
        print(f"\n❌ {p} — resumen (§14):")
        for msg in issues:
            print(f"  {msg}")
        sys.exit(1)
    else:
        print(f"✅ {p} — resumen OK (§14)")
        sys.exit(0)

if __name__ == "__main__":
    main()
