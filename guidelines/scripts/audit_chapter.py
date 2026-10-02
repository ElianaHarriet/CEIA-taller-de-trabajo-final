"""Audita un capitulo contra las reglas mecanicas de Academic Style Guidelines.md.

Uso: python3 guidelines/scripts/audit_chapter.py memoria/Chapters/Chapter3.tex
Reporta solo hallazgos con linea y contexto, para revision manual.
"""
import re
import sys

TEX = sys.argv[1] if len(sys.argv) > 1 else "memoria/Chapters/Chapter3.tex"

# (seccion, regex, descripcion, excluir?)
REGLAS = [
    ("1 gerundios", r"\b(?!cuando\b|cuanto\b)\w+(?:ando|iendo|yendo)\b(?!\s*[.,;:]?\s*(?:\w+\s+){0,3}(?:\w+iendo|ando)\b)", "gerundio", None),
    ("2 mayuscula tras dos puntos", r":\s+[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,}", "mayuscula tras ':'", None),
    ("3.1/3.2 italica", r"\\(?:textit|emph|textit)\{([^}]*)\}", "italica: revisar si aclara sigla", None),
    ("3.3 calcos", r"\b(frenado temprano|parada temprana|particionado espacial|reparto espacial|programador de tasa|muestreador|puntos? de control|validaci[oó]n cruzada espacial|decaimiento de pesos|normalizaci[oó]n por capas|normalizaci[oó]n por lote|tama[nñ]o de lote)\b", "calo prohibido", None),
    ("4 decimales con punto", r"(?<![a-zA-Z]\{)(?<![\d.,])(?:\d+)\.(\d+)(?![\d.]*[a-zA-Z]*\s*=)", "decimal con punto", r"LAS\s*1|Ley\s*25|\\texttt|definecolor|width=|height=|tabcolsep|baselineskip|intextsep|torch|Torch|numpy|scikit|sklearn|torch-|cuid|guid"),
    ("4 miles con punto", r"\b\d{1,3}\.\d{3}\b", "separador de miles con punto", None),
    ("4 rango con guion corto", r"\d\s*-\s*\d", "rango sin --", r"\\cmidrule"),
    ("5 el cual/la cual", r"\b(el cual|la cual|los cuales|las cuales|el mismo|la misma|los mismos|las mismas)\b", "usar 'que'", None),
    ("5 en base a", r"\ben base a\b", "usar 'con base en'", None),
    ("6 titulo numerado", r"\\(?:sub)*section\*?\{\d", "numero manual en titulo", None),
    ("6 \\titulo en contenido", r"\\titulo\{", "\\titulo fuera del preambulo", None),
    ("9 prefijos con guion", r"\b(intra|inter|multi|sub|anti|post|pre)-[a-z]", "prefijo con guion (RAE: soldados)", r"intra-INTA|\\textit"),
    ("10 caption sin punto", r"\\caption\{[^}]*[^.]\s*\}", "caption sin punto final", None),
    ("12 negritas", r"\\textbf\{", "negrita en contenido (no en cabecera de tabla)", None),
    ("16 de forma", r"\bde forma\b", "usar 'de manera'", None),
    ("19 texttt generico", r"\\texttt\{([^}]*(?: size| size|lote|batch size)[^}]*)\}", "literal no copiable", None),
    ("20 en conjunto", r"^\s*En conjunto,", "conector de relleno", None),
    ("21 naranja", r"\\textcolor\{orange\}", "aclaracion en naranja", None),
    ("22 columna l/c sin raggedright", r"\\begin\{tabular\}\{\s*[lc]", "columna l/c sin raggedright (estira espacios)", None),
    ("28 punto y coma", r"\s;\s", "punto y coma revisar (comas)", None),
]

# Solo prosa: se ignoran los comentarios de LaTeX
def pros_a(linea):
    return not re.match(r"\s*%", linea)

print(f"Auditoria de {TEX}\n" + "=" * 78)
for seccion, patron, desc, excluir in REGLAS:
    rx = re.compile(patron, re.IGNORECASE if re.search(r"point clouds|stage", patron) else 0)
    hits = []
    in_tabular = False  # §12: la negrita SI se admite en la fila de cabecera de una tabla
    for n, linea in enumerate(open(TEX, encoding="utf-8"), 1):
        if not pros_a(linea):
            continue
        if r"\begin{tabular}" in linea:
            in_tabular = True
        solo_negrita = seccion.startswith("12 ")
        if solo_negrita and in_tabular:
            if r"\end{tabular}" in linea:
                in_tabular = False
            continue
        for m in rx.finditer(linea):
            frag = m.group(0)
            if excluir and re.search(excluir, linea):
                continue
            hits.append((n, frag.strip()[:60]))
        if r"\end{tabular}" in linea:
            in_tabular = False
    if hits:
        print(f"\n[{seccion}] {desc}  -> {len(hits)}")
        for n, frag in hits[:14]:
            print(f"   L{n:<4} {frag}")
        if len(hits) > 14:
            print(f"   ... y {len(hits)-14} mas")
print("\n" + "=" * 78)