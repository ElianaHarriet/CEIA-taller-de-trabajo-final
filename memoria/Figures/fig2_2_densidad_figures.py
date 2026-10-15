#!/usr/bin/env python3
"""
Figura 2.2 — distribución de densidad de puntos por tile (Capítulo 2, §2.2).

Generador conforme a §17.1 de la guía: el PNG es un artefacto y se corrige acá.

Reemplaza a una versión anterior de esta figura cuyos datos eran sintéticos
(la imagen lo declaraba en su título) y que informaba una media de 5,0 puntos/m²,
tomada del umbral de la literatura y no de una medición. La media real del
predio es 270,7 puntos/m² sobre 54 tiles.

Regenerar, sin depender de ningun repositorio externo:
    python3 fig2_2_densidad_figures.py

Opcionalmente, para recalcular desde el pipeline si los datos cambiaron:
    python3 fig2_2_densidad_figures.py --pipeline <ruta>/forest_lidar_pipeline

Fuente de los datos:
    data/densidad_tiles.json  (copia versionada de las 54 densidades, en este repo)
    pipeline: data/06_reporting/eda_report.json -> tiles[].density_points_per_sqm
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

COMA = FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ","))
# Umbral de referencia de Quan et al. (2023), que la figura anterior confundia
# con la media observada. Se mantiene como referencia, ahora en la escala real.
UMBRAL_QUAN = 5.0


def densidades(pipeline: Path | None) -> list[float]:
    """Lee las densidades por tile.

    Sin argumento usa la copia versionada en data/densidad_tiles.json, de modo
    que la figura se regenera sin el repositorio del pipeline. Con --pipeline
    recalcula desde eda_report.json.
    """
    if pipeline is not None:
        rep = json.load(open(pipeline / "data" / "06_reporting" / "eda_report.json"))
        return [t["density_points_per_sqm"] for t in rep["tiles"] if "density_points_per_sqm" in t]
    local = Path(__file__).parent / "data" / "densidad_tiles.json"
    return json.load(open(local, encoding="utf-8"))["density_points_per_sqm"]


def main() -> None:
    ap = argparse.ArgumentParser(description="Figura 2.2 — densidad de puntos por tile")
    ap.add_argument("--pipeline", type=Path, default=None,
                    help="ruta a forest_lidar_pipeline (opcional; sin esto usa data/densidad_tiles.json)")
    ap.add_argument("--out", type=Path, default=Path(__file__).parent)
    args = ap.parse_args()

    dens = densidades(args.pipeline)
    n = len(dens)
    media = sum(dens) / n
    mediana = sorted(dens)[n // 2]
    print(f"  {n} tiles | media {media:.1f} | mediana {mediana:.1f} "
          f"| min {min(dens):.1f} | max {max(dens):.1f}")

    fig, ax = plt.subplots(figsize=(6.4, 4))
    ax.hist(dens, bins=12, color="#1f77b4", edgecolor="white")
    ax.axvline(UMBRAL_QUAN, color="#d62728", linestyle="--", linewidth=1.6,
               label=f"Umbral de referencia {UMBRAL_QUAN:.0f} pts/m$^2$ (Quan et al.)")
    ax.axvline(media, color="#2ca02c", linestyle="-", linewidth=1.6,
               label=f"Media del predio {media:.1f} pts/m$^2$")

    ax.set_title(f"Distribución de densidad LiDAR por tile ({n} tiles)", fontsize=11)
    ax.set_xlabel("Densidad (puntos/m$^2$) por tile")
    ax.set_ylabel("Número de tiles")
    ax.xaxis.set_major_formatter(COMA)
    ax.yaxis.set_major_formatter(COMA)
    ax.legend(fontsize=7.5, loc="upper left")
    ax.grid(axis="y", color="0.9", linewidth=0.6)
    ax.set_axisbelow(True)

    fig.tight_layout()
    args.out.mkdir(parents=True, exist_ok=True)
    dest = args.out / "fig2_2_densidad.png"
    fig.savefig(dest, dpi=180)
    plt.close(fig)
    print("  generada", dest)


if __name__ == "__main__":
    main()