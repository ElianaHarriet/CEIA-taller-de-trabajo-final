"""Normaliza em dash — a comas según estilo autor (sin —)."""
import pathlib
reps = [
    ("grupo ecológico —con aspiración a especie—", "grupo ecológico, con aspiración a especie,"),
    ("Datos prototipo UNJu — ilustrativo,", "Datos prototipo UNJu, ilustrativo,"),
    ("pendiente — solicitar", "pendiente, solicitar"),
    ("disponible —con cientos de hectáreas relevadas y nubes de puntos que alcanzan el orden de los gigabytes— representa", "disponible, con cientos de hectáreas relevadas y nubes de puntos que alcanzan el orden de los gigabytes, representa"),
    ("por árbol —como altura, área y volumen de copa, densidad de puntos o descriptores geométricos—, es posible", "por árbol, como altura, área y volumen de copa, densidad de puntos o descriptores geométricos, es posible"),
    ("a completar — búsqueda en curso.", "a completar, búsqueda en curso."),
    ("pendientes — se actualizará", "pendientes, se actualizará"),
]
for p in [pathlib.Path("memoria/memorianueva.tex"), pathlib.Path("memoria/Chapters/Chapter1.tex")]:
    txt = p.read_text(encoding="utf-8")
    orig = txt
    for a,b in reps:
        txt = txt.replace(a,b)
    if txt != orig:
        p.write_text(txt, encoding="utf-8")
        print(f"fix {p}")
    if "—" in txt:
        print(f"aún queda — en {p}")
