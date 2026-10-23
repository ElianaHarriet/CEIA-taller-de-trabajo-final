#!/usr/bin/env python3
r"""
check_orden_ref.py — toda figura y tabla se menciona ANTES de aparecer

Regla de la cátedra (V6, p43): "la tabla debe ir después de que se la
menciona en el texto". Lo mismo para las figuras (§17 y §26).

Por qué este script existe: el chequeo sobre el PDF renderizado no
alcanza. Buscar "tabla 4.3" en el texto del PDF no encuentra la
mención "Las tablas 4.2 y 4.3", porque la forma plural y la lista
quedan a medio camino. El defecto se detectó en la Tabla 4.3 y en la
4.8, que estaban citadas después de su leyenda, y pasó inadvertido
en una auditoría completa. La única comprobación fiable es sobre el
fuente: para cada \label de figura o tabla, la posición de su
primer \ref tiene que ser anterior.

Lo que se reporta:
  - OBJETO ANTES DE SU MENCIÓN: la figura o la tabla aparece en el PDF
    antes de que se la nombre. Es la violación literal de la regla.
  - SIN MENCIÓN: la figura o la tabla no se nombra en ninguna parte.

No se controlan los \ref a secciones: una referencia cruzada a una
sección posterior es normal en un trabajo y no viola ninguna regla.

Uso:
    python3 guidelines/scripts/check_orden_ref.py memoria/Chapters/Chapter*.tex
"""
import re
import sys
import pathlib

# etiqueta -> (archivo, línea del \label)
ENV = re.compile(r"\\begin\{(figure|table)\}")
LABEL = re.compile(r"\\label\{([^}]*)\}")
REF = re.compile(r"\\(?:ref|eqref|pageref|autoref)\{([^}]*)\}")


def objetos(path):
    """Devuelve (etiqueta, línea) de las figuras y tablas del archivo."""
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    # se quitan los comentarios, pero no el % de escape (\%)
    lines = []
    for raw in text.split("\n"):
        limpia = re.sub(r"(?<!\\)%.*$", "", raw)
        lines.append(limpia)
    out = []
    out_ambos = []
    dentro = False
    prof = 0
    for i, linea in enumerate(lines, 1):
        m = ENV.search(linea)
        if m:
            dentro = True
            prof = 0
        prof += linea.count("{") - linea.count("}")
        lm = LABEL.search(linea)
        if dentro and lm:
            out.append((lm.group(1), i))
        if "\\end{figure}" in linea or "\\end{table}" in linea:
            dentro = False
            out_ambos.append((out[-1][0] if out else "?", i, prof))
            prof = 0
    return out, lines, out_ambos


def main():
    files = sys.argv[1:] or sorted(str(p) for p in pathlib.Path("memoria/Chapters").glob("Chapter*.tex"))
    ec = 0
    for f in files:
        p = pathlib.Path(f)
        if not p.exists():
            continue
        objs, lines, objs_ambos = objetos(f)
        if not objs:
            continue
        # primer \ref de cada etiqueta, en todo el documento
        refs = {}
        for i, linea in enumerate(lines, 1):
            for m in REF.finditer(linea):
                for k in m.group(1).split(","):
                    k = k.strip()
                    if k and k not in refs:
                        refs[k] = i
        issues = []
        # control de llaves: una llave de mas cierra el entorno antes de tiempo.
        # Es el bug que rompio la Tabla 4.12 (su \label quedo fuera del flotante
        # y capture el numero de la subseccion en vez de el de la tabla).
        for etiqueta, linea_lab, prof in objs_ambos:
            if prof != 0:
                issues.append((linea_lab, f"LLAVES DESBALANCEADAS: el entorno de {etiqueta} se cierra con la profundidad {prof} (una llave de mas o de menos)"))
        for etiqueta, linea_lab in objs:
            if etiqueta not in refs:
                issues.append((linea_lab, f"SIN MENCIÓN §17: no hay ningún \\ref{{{etiqueta}}} en el documento"))
            elif refs[etiqueta] > linea_lab:
                issues.append((linea_lab, f"OBJETO ANTES DE SU MENCIÓN: la primera mención (\\ref{{{etiqueta}}}) está en la línea {refs[etiqueta]}, después de la leyenda (línea {linea_lab})"))
        if issues:
            ec = 1
            print(f"\n❌ {f} — orden figura/tabla y mención:")
            for ln, msg in issues:
                print(f"  {f}:{ln}: {msg}")
        else:
            print(f"✅ {f} — figuras y tablas se mencionan antes de aparecer")
    sys.exit(ec)


if __name__ == "__main__":
    main()
