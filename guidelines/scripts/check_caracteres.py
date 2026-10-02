"""Detecta caracteres corruptos en el texto versionado.

Falla si aparece un ideograma CJK, hiragana, katakana o hangul: son el sintoma
tipico de un texto pegado desde otro idioma o de una edicion automatica que
trunco palabras. En un trabajo academico en castellanano nunca son legitimos.

Uso: python3 check_caracteres.py [archivo ...]
Si no se pasan archivos, escanea memoria/Chapters/*.tex, memoria/*.tex y la guia.
"""
import glob
import os
import sys

RANGOS = [
    (0x2E80, 0x2EFF, "CJK Radicals"),
    (0x3000, 0x303F, "CJK Symbols"),
    (0x3040, 0x309F, "Hiragana"),
    (0x30A0, 0x30FF, "Katakana"),
    (0x3100, 0x312F, "Bopomofo"),
    (0x3190, 0x319F, "CJK Compatibility"),
    (0x31C0, 0x31EF, "CJK Strokes"),
    (0x3200, 0x4DBF, "Enclosed CJK"),
    (0x4E00, 0x9FFF, "CJK Unified"),
    (0xA960, 0xA97F, "Hangul Jamo"),
    (0xAC00, 0xD7AF, "Hangul Syllables"),
    (0xF900, 0xFAFF, "CJK Compatibility Ideographs"),
    (0xFF00, 0xFFEF, "Fullwidth Forms"),
]


def suspect(c):
    cp = ord(c)
    for lo, hi, nombre in RANGOS:
        if lo <= cp <= hi:
            return nombre
    return None


def main():
    if len(sys.argv) > 1:
        archivos = sys.argv[1:]
    else:
        # Rutas relativas a la raiz del repo, para que funcione desde cualquier cwd
        root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        archivos = sorted(
            glob.glob(os.path.join(root, "memoria", "Chapters", "*.tex"))
            + glob.glob(os.path.join(root, "memoria", "*.tex"))
            + glob.glob(os.path.join(root, "guidelines", "*.md"))
        )

    hallazgos = []
    for f in archivos:
        try:
            texto = open(f, encoding="utf-8").read()
        except OSError:
            continue
        for i, c in enumerate(texto):
            nombre = suspect(c)
            if nombre:
                linea = texto.count("\n", 0, i) + 1
                ctx = " ".join(texto[max(0, i - 30):i + 30].split())
                hallazgos.append((f, linea, c, nombre, ctx))

    if not hallazgos:
        print(f"Caracteres: {len(archivos)} archivos limpios "
              f"(sin ideogramas ni alfabetos CJK)")
        return 0

    print(f"❌ {len(hallazgos)} caracter(es) corrupto(s) encontrados:\n")
    for f, linea, c, nombre, ctx in hallazgos:
        print(f"   {f}:{lineno_fmt(linea)}  {c!r}  [{nombre}]")
        print(f"      {ctx}")
    print("\n   Causa probable: texto pegado de otro idioma o edición que truncó")
    print("   una palabra. Corregir a mano y recompilar.")
    return 1


def lineno_fmt(n):
    return str(n)


if __name__ == "__main__":
    sys.exit(main())