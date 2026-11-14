#!/usr/bin/env python3
"""
Figuras 2.1 y 3.3 — distribución de clases del inventario (Capítulos 2 y 3).

Generadores conformes a §17.1 de la guía: los PNG son artefactos y se corrigen acá.

  fig2_1_distribucion.png            especie y grupo, campo vs. empalmado
  fig3_3_distribucion_antes_despues.png   antes y después del empalme

Ambas se construyen con los conteos reales, que coinciden con los declarados en
el texto: 24 SCLO, 14 CAPA, 6 ASQU, 3 ANCO y 1 HAIM en campo (48 individuos);
22 SCLO, 9 CAPA, 5 ASQU, 1 ANCO y 1 HAIM tras el empalme de 7,0 m (38), con
23 Dominante y 15 Codominante.

Regenerar:
    python3 fig2_figuras_distribucion.py
"""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

# Conteos del inventario de campo, según Arboles.shp (48 individuos)
ESPECIES = ["SCLO", "CAPA", "ASQU", "ANCO", "HAIM"]
CAMPO = [24, 14, 6, 3, 1]
# Empalme de máximo 7,0 m: 38 de 48. Cada especie mapea a un grupo.
EMPA = [22, 9, 5, 1, 1]
# Mapeo según config/taxonomy.yaml (species_to_group) del pipeline:
# HAIM y SCLO son emergentes -> Dominante; ASQU, ANCO y CAPA -> Codominante (dosel general).
# Da 23 Dominante y 15 Codominante, que es lo que declara el texto.
GRUPO = {"HAIM": "Dominante", "SCLO": "Dominante", "ASQU": "Codominante",
         "ANCO": "Codominante", "CAPA": "Codominante"}
GRUPOS = ["Dominante", "Codominante"]

AZUL, AZUL_CLARO = "#1f77b4", "#aec7e8"
VERDE, VERDE_CLARO = "#2ca02c", "#66c2a5"


def fig_2_1(out: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

    x = np.arange(len(ESPECIES))
    ancho = 0.38
    b1 = ax1.bar(x - ancho / 2, CAMPO, ancho, label="Etiquetas campo (48)", color=AZUL)
    b2 = ax1.bar(x + ancho / 2, EMPA, ancho, label="Empalme ML (38)", color=AZUL_CLARO)
    for bars in (b1, b2):
        ax1.bar_label(bars, padding=2, fontsize=9)
    ax1.set_xticks(x)
    ax1.set_xticklabels(ESPECIES)
    ax1.set_title("Distribución por especie", fontsize=11)
    ax1.set_ylabel("Número de árboles")
    ax1.set_ylim(0, max(CAMPO) + 6)
    ax1.legend(fontsize=9)
    ax1.grid(axis="y", color="0.9", linewidth=0.6)
    ax1.set_axisbelow(True)

    dom = sum(n for e, n in zip(ESPECIES, EMPA) if GRUPO[e] == "Dominante")
    sub = sum(n for e, n in zip(ESPECIES, EMPA) if GRUPO[e] == "Codominante")
    xg = np.arange(len(GRUPOS))
    bg = ax2.bar(xg, [dom, sub], 0.5,
                 color=[VERDE, VERDE_CLARO])
    ax2.bar_label(bg, padding=2, fontsize=9)
    ax2.set_xticks(xg)
    ax2.set_xticklabels(GRUPOS)
    ax2.set_title(f"Distribución por grupo ecológico ({dom + sub})", fontsize=11)
    ax2.set_ylabel("Número de árboles")
    ax2.set_ylim(0, max(dom, sub) + 6)
    ax2.grid(axis="y", color="0.9", linewidth=0.6)
    ax2.set_axisbelow(True)

    fig.tight_layout()
    fig.savefig(out / "fig2_1_distribucion.png", dpi=180)
    plt.close(fig)


def fig_3_3(out: Path) -> None:
    # 11 x 4,8: proporción más alta que la de la figura 2.1 para que la figura
    # ocupe el ancho de caja sin dejar un blanco al pie de la página (cap. 3).
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8))
    x = np.arange(len(ESPECIES))

    b1 = ax1.bar(x, CAMPO, 0.6, color=AZUL)
    ax1.bar_label(b1, padding=2, fontsize=9)
    ax1.set_xticks(x)
    ax1.set_xticklabels(ESPECIES)
    ax1.set_title(f"Campo {sum(CAMPO)} individuos", fontsize=11)
    ax1.set_ylabel("n")
    ax1.set_ylim(0, max(CAMPO) + 4)

    b2 = ax2.bar(x, EMPA, 0.6, color="#ff7f0e")
    ax2.bar_label(b2, padding=2, fontsize=9)
    ax2.set_xticks(x)
    ax2.set_xticklabels(ESPECIES)
    ax2.set_title(f"Modelado {sum(EMPA)} (empalme 7,0 m)", fontsize=11)
    ax2.set_ylim(0, max(CAMPO) + 4)

    for ax in (ax1, ax2):
        ax.grid(axis="y", color="0.9", linewidth=0.6)
        ax.set_axisbelow(True)

    fig.suptitle("Distribución por especie — antes/después del empalme "
                 "(Dominante 23 / Codominante 15)", fontsize=11.5)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(out / "fig3_3_distribucion_antes_despues.png", dpi=180)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser(description="Figuras 2.1 y 3.3 — distribución de clases")
    ap.add_argument("--out", type=Path, default=Path(__file__).parent)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    fig_2_1(args.out)
    fig_3_3(args.out)
    print(f"  generadas fig2_1_distribucion.png y fig3_3_distribucion_antes_despues.png en {args.out}")
    print(f"  campo {sum(CAMPO)} | empalme {sum(EMPA)} | Dominante 23 / Codominante 15")


if __name__ == "__main__":
    main()