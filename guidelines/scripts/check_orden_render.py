#!/usr/bin/env python3
"""
check_orden_render.py — toda figura y tabla se menciona ANTES de su leyenda,
verificado sobre el PDF renderizado.

Complementa a `check_orden_ref.py`, que trabaja sobre el fuente. El fuente
no alcanza: con un flotante `[!t]` la tabla se coloca arriba de la página
donde se la declara y su leyenda queda **por encima** del párrafo que la
menciona. En el PDF eso es una tabla que aparece tres secciones antes de
que se hable de ella, y es exactamente lo que la cátedra pidió evitar
("la tabla debe ir después de que se la menciona en el texto").

Se comparan dos órdenes: el de lectura del PDF y el de las menciones. Se
exige que la primera mención del objeto vaya antes que su leyenda.

Detalle de implementación: la mención se busca con la palabra clave
("tabla", "tablas", "figura", "figuras") y los números que aparecen a
continuación. La ventana es corta a propósito, para que un número que
aparece más lejos en la frase no se Tomado como mención.

Los \ref a secciones no se controlan: una referencia cruzada a una
sección posterior es normal en un trabajo.

Uso:
    python3 guidelines/scripts/check_orden_render.py [ruta/al.pdf]
"""
import re
import sys
import pathlib

PDF = sys.argv[1] if len(sys.argv) > 1 else "memoria/memorianueva.pdf"

LEYENDA = re.compile(r"^\s*(FIGURA|TABLA)\s+(\d+\.\d+)\.")
CLAVE = re.compile(r"\b(figura|figuras|tabla|tablas)\b")
NUMERO = re.compile(r"\b(\d+\.\d+)\b")
VENTANA = 20  # caracteres tras la palabra clave


def main():
    import pymupdf

    p = pathlib.Path(PDF)
    if not p.exists():
        print(f"❌ no existe {PDF}")
        sys.exit(1)

    doc = pymupdf.open(p)
    orden = 0
    leyendas = {}   # (tipo, numero) -> (orden, pagina)
    menciones = {}  # (tipo, numero) -> (orden, pagina)
    for i in range(len(doc)):
        for b in doc[i].get_text("dict")["blocks"]:
            if b.get("type") != 0:
                continue
            # se trabaja por bloque y no por renglon: una mencion puede partirse
            # entre dos renglones ("La tabla" al final de uno, "2.3 ..." al
            # principio del siguiente) y asi se perdia
            # se unen los renglones deshaciendo la hipenacion: si no, una
            # palabra partida ("fi-gura 3.3") rompe la busqueda de la clave
            texto = re.sub(r"-\s+", "", " ".join("".join(s["text"] for s in l["spans"]) for l in b.get("lines", [])))
            orden += 1
            for l in b.get("lines", []):
                m = LEYENDA.match("".join(s["text"] for s in l["spans"]))
                if m:
                    leyendas.setdefault((m.group(1), m.group(2)), (orden, i + 1))
            for mm in CLAVE.finditer(texto):
                tipo = "FIGURA" if mm.group(1).startswith("figura") else "TABLA"
                for num in NUMERO.findall(texto[mm.end(): mm.end() + VENTANA]):
                    menciones.setdefault((tipo, num), (orden, i + 1))

    problemas = []
    for (tipo, num), (o_leg, p_leg) in sorted(leyendas.items()):
        ref = menciones.get((tipo, num))
        if ref is None:
            problemas.append(f"{tipo} {num}: no se menciona en ninguna parte (leyenda en la pág. {p_leg})")
        elif o_leg < ref[0]:
            problemas.append(
                f"{tipo} {num}: la leyenda (pág. {p_leg}) aparece ANTES de su primera mención (pág. {ref[1]})"
            )

    if problemas:
        print(f"\n❌ {PDF} — orden mención/leyenda en el PDF renderizado:")
        for x in problemas:
            print(f"  {x}")
        sys.exit(1)
    print(f"✅ {PDF} — las {len(leyendas)} figuras y tablas se mencionan antes de su leyenda")


if __name__ == "__main__":
    main()
