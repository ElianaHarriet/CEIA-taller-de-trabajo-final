"""Genera las figuras del Capitulo 3 que deben corregirse en puntos redondos.

Por que existe este archivo: las figuras se incrustan en la memoria como PDF, asi
que el separador decimal y la tipografia quedan *dentro* de la imagen y no se
pueden corregir desde el .tex. Sin el codigo generador la correccion es
irreversible (ver Academic Style Guidelines.md, seccion 17).

Reglas que aplica (correccion de Maria Carina Roldan, 30/09/2026):
  - separador decimal con COMA, nunca con punto
  - fuente Palatino, que es la que carga MastersDoctoralThesis.cls:205

Como el \\includegraphics escala la figura al ancho del texto, la tipografia
dentro del archivo tiene que ser grande en puntos de lienzo para que al
escalar quede legible: la Fig. 3.1 se dibuja en un lienzo de 1127x1646 pt y
se muestra a 0,92 del ancho de texto (~359 pt), o sea una escala de 0,32.

Uso:  python3 memoria/Figures/gen_figuras_cap3.py
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({
    "font.family": "Palatino",
    "pdf.fonttype": 42,     # incrusta la fuente real, no la vectoriza
    "pdf.compression": 6,
})

AZUL_B, AZUL_F = "#dbe9f7", "#2b5f9e"
VERDE_B, VERDE_F = "#d9f2d0", "#4a7c3f"
SALIDA_B, SALIDA_F = "#f7d9cf", "#b5603f"
TEXTO = "#1a1a1a"


class Lienzo:
    """Dibuja en coordenadas del PDF: y crece hacia ABAJO, como en el original."""

    def __init__(self, ancho_pt, alto_pt):
        self.w, self.h = ancho_pt, alto_pt
        self.fig, self.ax = plt.subplots(figsize=(ancho_pt / 72, alto_pt / 72))
        self.ax.set_xlim(0, ancho_pt)
        self.ax.set_ylim(alto_pt, 0)          # eje invertido
        self.ax.axis("off")

    def caja(self, x, y, w, h, titulo, lineas, fc=AZUL_B, ec=AZUL_F, fs=25):
        self.ax.add_patch(FancyBboxPatch(
            (x + 4, y + 4), w - 8, h - 8,
            boxstyle="round,pad=0,rounding_size=10",
            linewidth=2.0, edgecolor=ec, facecolor=fc, zorder=2))
        fs_t = fs
        fs_l = fs - 3 if fs > 12 else fs
        self.ax.text(x + w / 2, y + 0.24 * h, titulo, ha="center", va="center",
                     fontsize=fs_t, color=ec, weight="bold", zorder=3)
        paso = 0.21 * h if fs > 12 else 0.19 * h
        inicio = 0.50 * h if fs > 12 else 0.44 * h
        for i, ln in enumerate(lineas):
            self.ax.text(x + w / 2, y + inicio + i * paso, ln, ha="center",
                         va="center", fontsize=fs_l, color=TEXTO, zorder=3)

    def flecha(self, x1, y1, x2, y2, etiqueta=None, dx=0, dy=-16, rad=0.0):
        self.ax.annotate(
            "", xy=(x2, y2), xytext=(x1, y1),
            arrowprops=dict(arrowstyle="-|>", color=AZUL_F, linewidth=2.0,
                            shrinkA=2, shrinkB=2,
                            connectionstyle=f"arc3,rad={rad}"), zorder=1)
        if etiqueta:
            self.ax.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, etiqueta,
                         ha="center", va="center", fontsize=19, color=AZUL_F,
                         zorder=3)

    def guardar(self, pdf, png, dpi=200):
        self.fig.savefig(pdf, format="pdf")
        self.fig.savefig(png, format="png", dpi=dpi)
        plt.close(self.fig)


# ---------------------------------------------------------------- Figura 3.1
def fig_pipeline(pdf, png):
    c = Lienzo(1127, 1646)
    W = 300

    def alto(n_lineas):
        return 125 if n_lineas <= 2 else 155

    ET = [
        (115, "Adquisición",    ["131M pts · 4,5 GB", "EPSG:5346"]),
        (300, "Teselado",      ["54 tiles 100m", "solape 15m", ".laz + CRS"]),
        (515, "Normalización", ["HAG vecinos=8", "auto-detect"]),
        (700, "Rasterización", ["DTM TIN 2,0m", "DSM max-Z 2,0m", "CHM 0,5m σ=3,0"]),
    ]
    for y, t, ls in ET:
        c.caja(20, y, W, alto(len(ls)), t, ls)

    for (y1, t1, l1), (y2, _, _) in zip(ET, ET[1:]):
        c.flecha(170, y1 + alto(len(l1)), 170, y2)

    # Rasterizacion -> Segmentacion, por el CHM
    c.caja(700, 700, W, alto(2), "Segmentación",
           ["VWF w(h) + NMS 0,8", "Watershed hmin 3,0"])
    c.flecha(320, 777, 700, 777, "CHM 0,5m σ=3,0", dx=0, dy=-26)

    c.caja(700, 940, W, alto(2), "Dedup borde", ["10m", "2442 árboles"])
    c.flecha(850, 855, 850, 940)

    c.caja(700, 1130, W, alto(3), "Extracción",
           ["27 estrut. + 84 RGB", "= 111 vars", "voxel 0,5m"])
    c.flecha(850, 1065, 850, 1130)

    c.caja(700, 1350, W, alto(3), "Empalme",
           ["7,0m", "38 etiquetados", "23 Dom / 15 Sub"], fc=VERDE_B, ec=VERDE_F)
    c.flecha(850, 1285, 850, 1350)

    c.guardar(pdf, png)


# ---------------------------------------------------------------- Figura 3.5
def fig_arquitectura(pdf, png):
    """PointNet++ por nube cruda. Lienzo chico (309x247 pt) y se muestra al
    0,88 del ancho de texto, o sea escala ~1,11: 7 pt aqui quedan ~7,8 pt.
    Por eso la disposicion es escalonada 2x2 y no una fila de cuatro."""
    W, H = 309, 247
    c = Lienzo(W, H)
    fs = 7

    # los tres bloques comparten geometria: titulo a 24% del alto, lineas debajo
    def caja2(x, y, w, h, titulo, lineas, **kw):
        c.caja(x, y, w, h, titulo, lineas, fs=fs, **kw)

    caja2(4, 6, 126, 44, "Entrada", ["B x 2048 x 6", "xyz + RGB norm"])
    caja2(136, 6, 169, 52, "Regularización",
          ["LayerNorm + Dropout 0,7", "EarlyStopping patience 10",
           "macro-F1 | weight_decay 0,001"])

    caja2(16, 76, 126, 44, "SA1", ["MLP 3-32-32-64", "LayerNorm"])
    caja2(163, 76, 142, 44, "SA3", ["128-128-256-512", "LayerNorm"])
    caja2(16, 134, 126, 44, "SA2", ["64-64-64-128", "LayerNorm"])
    caja2(163, 134, 142, 44, "Max-Pool Global", ["512"])

    caja2(40, 194, 106, 44, "Clasificador", ["512 a 2/5", "Dropout 0,7"])
    caja2(160, 194, 145, 44, "Logits",
          ["2 clases grupo", "5 clases especie"], fc=SALIDA_B, ec=SALIDA_F)

    c.flecha(79, 58, 79, 76)          # entrada -> SA1
    c.flecha(205, 58, 234, 76)        # regularizacion -> SA3
    c.flecha(79, 120, 79, 134)        # SA1 -> SA2
    c.flecha(234, 120, 234, 134)      # SA3 -> max-pool
    c.flecha(163, 156, 110, 194)      # max-pool -> clasificador
    c.flecha(146, 216, 160, 216)      # clasificador -> logits

    c.guardar(pdf, png, dpi=300)


if __name__ == "__main__":
    base = "memoria/Figures"
    print("Regenerando figuras del Cap. 3 (coma decimal + Palatino):")
    fig_pipeline(f"{base}/fig3_1_pipeline_datos.pdf", f"{base}/fig3_1_pipeline_datos.png")
    fig_arquitectura(f"{base}/fig3_4_arquitectura.pdf", f"{base}/fig3_4_arquitectura.png")
