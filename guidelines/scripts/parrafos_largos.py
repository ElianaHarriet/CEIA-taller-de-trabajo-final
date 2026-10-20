"""Mide la longitud real de los parrafos renderizados (lineas de PDF, no estimadas).

Umbral por defecto: 10 lineas, el mismo que check_parrafos.py y que §8/§28/§11.

Agrupa lineas en parrafos por salto vertical y cuenta lineas por parrafo.
Uso: python3 guidelines/scripts/parrafos_largos.py [pagina_ini] [pagina_fin] [max_lineas]
"""
import sys
import pymupdf

INI = int(sys.argv[1]) if len(sys.argv) > 1 else 1
FIN = int(sys.argv[2]) if len(sys.argv) > 2 else 10**6
MAXL = int(sys.argv[3]) if len(sys.argv) > 3 else 10

doc = pymupdf.open("memoria/memorianueva.pdf")

# lineas del cuerpo: excluye encabezado y pie de pagina
for pno in range(INI, min(FIN, len(doc)) + 1):
    page = doc[pno - 1]
    H = page.rect.y1
    lineas = []
    for b in page.get_text("dict")["blocks"]:
        if b.get("type") != 0:
            continue
        for l in b["lines"]:
            y0, y1 = l["bbox"][1], l["bbox"][3]
            if y0 < 62 or y1 > H - 55:      # encabezado / pie
                continue
            txt = "".join(s["text"] for s in l["spans"]).strip()
            if txt:
                lineas.append((round(y0, 1), round(y1, 1), l["bbox"][0], txt))
    if not lineas:
        continue
    lineas.sort()

    #AGRUPAR EN PARRAFOS: salto vertical mayor al interlineado tipico
    parrafos, actual = [], [lineas[0]]
    for prev, cur in zip(lineas, lineas[1:]):
        gap = cur[0] - prev[1]
        altura = prev[1] - prev[0]
        if gap > altura * 0.75 or cur[2] > prev[2] + 12:   # hueco o sangria
            parrafos.append(actual)
            actual = [cur]
        else:
            actual.append(cur)
    parrafos.append(actual)

    for par in parrafos:
        n = len(par)
        if n > MAXL:
            texto = " ".join(x[3] for x in par)
            ini = par[0][3]
            fin = par[-1][3]
            print(f"p{pno:<3} {n:>2} lineas | {ini[:58]} ... {fin[-32:]}")