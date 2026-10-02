#!/usr/bin/env python3
"""
check_italica.py — §3 Itálica solo aclara sigla
Uso: python3 check_italica.py memoria/Chapters/Chapter2.tex [memoria/Chapters/Chapter1.tex ...]
"""
import re, sys, pathlib

# Sospechosos que NO aclaran sigla → deben ser regular o \texttt (§3.2)
# Nota: nombres científicos en itálica SÍ son correctos (Handroanthus, Schinopsis...) → no se incluyen aquí
SUSPICIOUS = re.compile(r"\\textit\{(Baseline|point cloud|point clouds|DataLoader|LayerNorm|torch-geometric|RandomForestClassifier|Random Forest|XGBoost|LightGBM|Gradient boosting|leaf-wise|StratifiedKFold|permutation importance|TreeExplainer|class weight|kriging|IDW|mean\|SHAP|transfer learning|fine-tuning|ModelNet|ShapeNet|pipeline|Mendieta|Ampere|Xeon|A30|InfiniBand|stage|stages)\}", re.IGNORECASE)

# Permitidos que SÍ aclaran sigla o son convención académica
ALLOWED = re.compile(r"\\textit\{(Light Detection and Ranging|Digital Terrain Model|Digital Surface Model|Cross-Industry|Visible Atmospherically Resistant Index|e\.g\.|i\.e\.|Handroanthus|Schinopsis|Aspidosperma|Anadenanthera|Calycophyllum|Apocynaceae|Fabaceae|Anacardiaceae|Bignoniaceae|Rubiaceae|Data Version Control|Triangulated Irregular Network|SHapley Additive exPlanations|Dominante|Subdominante|overall accuracy|multi-scale grouping|DTM|DSM|CHM|DOI|F1|PointNet\+\+|hold-out|k-fold)\}")

def check_file(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    issues = []
    for i, line in enumerate(text.splitlines(), 1):
        if "% allow-italica" in line:
            continue
        # recoge todos los \textit{}
        for m in re.finditer(r"\\textit\{[^}]+\}", line):
            snippet = m.group(0)
            if ALLOWED.search(snippet):
                continue
            if SUSPICIOUS.search(snippet):
                issues.append((i, f"SOSPECHOSO §3.2: {snippet} → debe ser regular o \\texttt{{}} (ver §3.2)"))
            else:
                # genérico: solo marca si no es nombre científico ni sigla técnica conocida
                # evitar ruido: si snippet tiene mayúscula inicial y parece nombre propio, skip
                if re.match(r"\\textit\{[A-Z][a-z]+ [a-z]", snippet):  # nombre científico binominal
                    continue
                issues.append((i, f"REVISAR §3.1: {snippet} — ¿aclara sigla en inglés? Si no, pasar a regular"))
    return issues

def do_fix(path):
    p = pathlib.Path(path)
    txt = p.read_text(encoding="utf-8")
    orig = txt
    # fixes mecánicos seguros
    fixes = {
        r"\\textit\{Baseline\}": "Baseline",
        r"\\textit\{point cloud\}": "point cloud",
        r"\\textit\{point clouds\}": "point clouds",
        r"\\textit\{Gradient boosting\}": "gradient boosting",
        r"\\textit\{leaf-wise\}": "leaf-wise",
        r"\\textit\{StratifiedKFold\}": "StratifiedKFold",
        r"\\textit\{permutation importance\}": "permutation importance",
        r"\\textit\{kriging\}": "kriging",
        r"\\textit\{IDW\}": "IDW",
    }
    for pat, repl in fixes.items():
        txt = re.sub(pat, repl, txt)
    if txt != orig:
        p.write_text(txt, encoding="utf-8")
        print(f"  FIX {path}: itálicas sospechosas → regular")
        return True
    return False

def main():
    fix = "--fix" in sys.argv
    files = [a for a in sys.argv[1:] if not a.startswith("-")] or ["memoria/Chapters/Chapter1.tex", "memoria/Chapters/Chapter2.tex"]
    if fix:
        for f in files:
            do_fix(f)
    exit_code = 0
    for f in files:
        p = pathlib.Path(f)
        if not p.exists():
            print(f"SKIP {f} (no existe)")
            continue
        issues = check_file(p)
        if issues:
            exit_code = 1
            print(f"\n❌ {f} — {len(issues)} itálicas a revisar (§3):")
            for ln, msg in issues:
                print(f"  {f}:{ln}: {msg}")
        else:
            print(f"✅ {f} — itálicas OK (§3)")
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
