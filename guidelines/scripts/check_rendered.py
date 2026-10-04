"""Verifica en el PDF renderizado que cada figura/tabla de Chapter3.tex
permanezca visualmente a la misma subseccion donde se la menciona.

Fuente de verdad para la pertenencia: Chapter3.tex (orden del fuente, con
numeracion al estilo LaTeX). Verificacion: posicion renderizada (pagina + y)
del pie de figura / cabecera de tabla frente al ultimo titulo que la precede.
"""
import re
import sys
import pymupdf

TEX = "memoria/Chapters/Chapter3.tex"
PDF = "memoria/memorianueva.pdf"
CH = 3


def source_items(path):
    """[(kind, unit_number, unit_title)] en orden de aparicion en el fuente."""
    out = []
    sec = (f"{CH}", "(capitulo)")
    sub = None
    snum = [0, 0, 0]
    for raw in open(path, encoding="utf-8"):
        line = raw.strip()
        m = re.match(r"\\section\{(.+)\}", line)
        if m:
            snum[0] += 1
            snum[1] = snum[2] = 0
            sec = (f"{CH}.{snum[0]}", m.group(1))
            sub = None
            continue
        m = re.match(r"\\subsection\{(.+)\}", line)
        if m:
            snum[1] += 1
            snum[2] = 0
            sub = (f"{CH}.{snum[0]}.{snum[1]}", m.group(1))
            continue
        m = re.match(r"\\begin\{(figure|table)\}", line)
        if m:
            unit = sub or sec
            out.append(
                ("fig" if m.group(1) == "figure" else "tab", unit[0], unit[1])
            )
    return out


def pdf_lines(page):
    res = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            if t:
                res.append((l["bbox"][1], " ".join(t.split())))
    return sorted(res)


def collect(doc):
    heads, caps = [], []
    for pno, page in enumerate(doc, start=1):
        for y, t in pdf_lines(page):
            # El numero del titulo puede ir solo en su linea ("3.1.2.")
            # o junto al texto ("3.1. Pipeline de datos").
            m = re.match(r"^(\d+\.\d+(?:\.\d+)*)\.?(?:\s+\S.*)?$", t)
            if m and m.group(1).split(".")[0] == str(CH):
                heads.append((pno, y, m.group(1), t))
            m = re.match(r"^(FIGURA|TABLA)\s+(\d+\.\d+)\.", t)
            if m and m.group(2).startswith(f"{CH}."):
                kind = "fig" if m.group(1) == "FIGURA" else "tab"
                caps.append((kind, m.group(2), pno, y, t))
    heads.sort(key=lambda h: (h[0], h[1]))
    # Descartar encabezados de pagina (y pequeno) y paginas de indice:
    # el cuerpo del capitulo empieza en la pagina del primer titulo real.
    real = [h for h in heads if h[1] >= 70]
    body = real[0][0] if real else 1
    heads = [h for h in real if h[0] >= body]
    return heads, caps


def main():
    src = source_items(TEX)
    doc = pymupdf.open(PDF)
    heads, caps = collect(doc)

    counters = {"fig": 0, "tab": 0}
    used = set()
    bad = []
    print(f"{'':2} {'tipo':5} {'num':6} {'pag':5} {'render':9} {'fuente':9} estado")
    print("-" * 96)
    for kind, unit_num, unit_title in src:
        counters[kind] += 1
        cand = [
            (i, c)
            for i, c in enumerate(caps)
            if c[0] == kind and i not in used
        ]
        if not cand:
            print(f"!! {kind.upper():5} sin pie renderizado (fuente #{counters[kind]})")
            bad.append((kind, counters[kind], "SIN PIE", unit_num))
            continue
        i, (_, num, pno, y, flat) = cand[0]
        used.add(i)
        prev = [h for h in heads if (h[0], h[1]) <= (pno, y)]
        rendered = prev[-1][2] if prev else "(inicio)"
        ok = rendered == unit_num
        print(
            f"{'OK' if ok else 'XX':2} {kind.upper():5} {num:6} p{pno:<4} "
            f"{rendered:9} {unit_num:9} {'-' if ok else 'FUERA DE SU SUBSECCION'}"
        )
        print(f"      fuente: {unit_title[:60]}")
        print(f"      pie:    {flat[:70]}")
        if not ok:
            bad.append((kind, num, rendered, unit_num, unit_title))

    print()
    if bad:
        print(f"VIOLACIONES: {len(bad)}")
        for b in bad:
            print("  ", b)
        return 1
    print("Todas las figuras/tablas siguen a su subseccion en el PDF renderizado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
