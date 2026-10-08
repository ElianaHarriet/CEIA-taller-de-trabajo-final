#!/usr/bin/env python3
"""
Figuras de la sección 4.3 "Análisis de errores" (Capítulo 4).

Generador de las tres figuras de código de la sección, conforme a §17.1 de
la guía: el artefacto (.png) no se edita a mano; se corrige acá y se regenera.
Las cifras que aparecen en el texto de §4.3 deben contrastarse contra
data/06_reporting/error_analysis/error_report.json del pipeline.

Genera las tres figuras de código del análisis de errores:
  fig4_1_error_map.png          coordenadas de los individuos de la prueba externa
  fig4_2_error_altura_area.png  altura frente a área de copa
  fig4_3_error_estratos.png     tasa de error por intervalo de altura y por tesela

Regenerar:
    python3 fig4_error_figures.py \
        --pipeline <ruta>/forest_lidar_pipeline

Los datos se leen del pipeline, no de la tesis:
  data/06_reporting/labeled_features.parquet      variables por árbol
  data/06_reporting/holdout_assignments.csv       reparto espacial y de hold-out
  data/06_reporting/holdout_grupo_111_tuned.json  predicciones de la prueba externa
  data/06_reporting/trees.gpkg                    coordenadas (capa apices)
  data/06_reporting/error_analysis/error_report.json  tasas agregadas por estrato

Las cifras de §4.3 salen de aquí y deben contrastarse contra
error_report.json, que es la salida de la etapa analyze_errors del pipeline.

Rótulos en español (§3.3 de la guía: los términos técnicos van en inglés,
los rótulos de figura van en el idioma del texto).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import seaborn as sns  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

# Paleta: la del pipeline (error_analysis.py) para que las figuras casen entre sí
PAL = {"Correcto": "#2ca02c", "Dominante a Subdominante": "#d62728"}
MARK = {"Correcto": "o", "Dominante a Subdominante": "X"}
TRAD = {"correct": "Correcto", "Dominante→Subdominante": "Dominante a Subdominante"}

BAR_BASE, BAR_WARN = "#4c72b0", "#c44e52"


def cargar_prueba_externa(pipeline: Path):
    """Reproduce la composición de la prueba externa del nivel de grupo."""
    import pandas as pd

    rd = pipeline / "data" / "06_reporting"
    feats = pd.read_parquet(rd.parent / "04_features" / "tree_features_with_rgb.parquet")
    hold = pd.read_csv(rd / "holdout_assignments.csv")
    ho = json.load(open(rd / "holdout_grupo_111_tuned.json"))

    cols = ["treeID", "split", "Grupo"]
    cols += [c for c in ["Especie", "Familia", "fold_id", "tile_i", "tile_j"] if c in hold.columns]
    merged = feats.merge(hold[cols], on="treeID", how="inner")
    merged = merged[merged["Grupo"].astype(str).str.strip() != ""]
    test = merged[merged["split"] == "test"].reset_index(drop=True)

    test["y_true"] = ho["y_test"][: len(test)]
    test["y_pred"] = ho["y_pred"][: len(test)]
    test["correct"] = test["y_true"] == test["y_pred"]
    test["error_type"] = test["y_true"] + "→" + test["y_pred"]
    test.loc[test["correct"], "error_type"] = "correct"
    test["et"] = test["error_type"].map(TRAD)
    return test


def anadir_coordenadas(test, pipeline: Path):
    """Enriquece con x/y desde trees.gpkg, igual que error_analysis.py:87-95."""
    import geopandas as gpd

    gdf = gpd.read_file(pipeline / "data" / "06_reporting" / "trees.gpkg", layer="apices")
    gdf = gdf.to_crs(5346)
    gdf["x"] = gdf.geometry.centroid.x
    gdf["y"] = gdf.geometry.centroid.y
    return test.merge(gdf[["treeID", "x", "y"]], on="treeID", how="left")


def fig_mapa(test, out: Path):
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.scatterplot(data=test, x="x", y="y", hue="et", style="et",
                    markers=MARK, palette=PAL, s=95, ax=ax)
    ax.set_title("Prueba externa (12) — ubicación de los errores, franja norte", fontsize=10)
    ax.set_xlabel("Coordenada x (EPSG:5346)")
    ax.set_ylabel("Coordenada y")
    ax.legend(title="Tipo de error", loc="best", fontsize=8)
    entero = FuncFormatter(lambda v, _: f"{v:.0f}")
    ax.xaxis.set_major_formatter(entero)
    ax.yaxis.set_major_formatter(entero)
    fig.tight_layout()
    fig.savefig(out / "fig4_1_error_map.png", dpi=180)
    plt.close(fig)


def fig_altura_area(test, out: Path):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    sns.scatterplot(data=test, x="height_m", y="area_m2", hue="et", style="et",
                    markers=MARK, palette=PAL, s=100, ax=ax)
    ax.set_title("Prueba externa — altura frente a área de copa (n=12)", fontsize=10)
    ax.set_xlabel("Altura (m)")
    ax.set_ylabel("Área de copa (m$^2$)")
    ax.legend(title="Tipo de error", loc="lower right", fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "fig4_2_error_altura_area.png", dpi=180)
    plt.close(fig)


def fig_estratos(pipeline: Path, out: Path):
    """Tasas por intervalo de altura y por tesela, con el tamaño muestral."""
    rep = json.load(open(pipeline / "data" / "06_reporting" / "error_analysis" / "error_report.json"))
    coma = FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ","))
    # Estilo solo de este panel: 4.1 y 4.2 conservan la convención del pipeline.
    with plt.rc_context({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False}):
        _fig_estratos(rep, out, coma)


def _fig_estratos(rep, out: Path, coma):

    # El JSON declara los intervalos como "(12, 15]"; la figura los muestra "12–15".
    def _bin(b):
        # "(12, 15]" -> "12–15"
        return b.replace("(", "").replace(")", "").replace("[", "").replace("]", "").replace(", ", "–")

    altura = [(_bin(b["height_bin"]), b["n"], int(round(b["err"] * b["n"])), b["err"]) for b in rep["by_height"]]
    tesela = [(f"({b['tile_i']},{b['tile_j']})", b["n"], b["errors"], b["error_rate"]) for b in rep["by_tile"]]

    fig, axes = plt.subplots(2, 1, figsize=(6, 5.2))
    for ax, datos, xt, titulo in (
        (axes[0], altura, "Intervalo de altura (m)", "a) Tasa de error por intervalo de altura"),
        (axes[1], tesela, "Tesela de segmentación", "b) Tasa de error por tesela"),
    ):
        labs = [d[0] for d in datos]
        ns = [d[1] for d in datos]
        errs = [d[2] for d in datos]
        rate = [d[3] for d in datos]
        maxr = max(rate)
        colors = [BAR_WARN if abs(r - maxr) < 1e-9 else BAR_BASE for r in rate]
        bars = ax.bar(range(len(datos)), rate, color=colors, width=0.6)
        ax.set_xticks(range(len(datos)))
        ax.set_xticklabels(labs)
        for rect, n, e, r in zip(bars, ns, errs, rate):
            txt = f"{r * 100:.1f} %".replace(".", ",")
            txt += f"\nn={n} · {e} error" + ("es" if e != 1 else "")
            ax.annotate(txt, (rect.get_x() + rect.get_width() / 2, rect.get_height()),
                        ha="center", va="bottom", fontsize=8, linespacing=1.35)
        ax.set_ylim(0, max(max(rate) * 1.45, 0.2))
        ax.set_ylabel("Tasa de error")
        ax.set_xlabel(xt)
        ax.set_title(titulo, loc="left", fontsize=9.5)
        ax.yaxis.set_major_formatter(coma)
        ax.grid(axis="y", color="0.9", linewidth=0.6)
        ax.set_axisbelow(True)

    fig.suptitle("Errores de la prueba externa por estrato (n = 12)", fontsize=10.5, y=0.995)
    fig.tight_layout(rect=[0, 0, 1, 0.975])
    fig.savefig(out / "fig4_3_error_estratos.png", dpi=180)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser(description="Figuras de la sección 4.3 (análisis de errores)")
    ap.add_argument("--pipeline", type=Path, required=True,
                    help="ruta a forest_lidar_pipeline")
    ap.add_argument("--out", type=Path, default=Path(__file__).parent,
                    help="directorio de salida (por defecto, junto a este script)")
    args = ap.parse_args()

    test = anadir_coordenadas(cargar_prueba_externa(args.pipeline), args.pipeline)
    n_err = int((~test["correct"]).sum())
    print(f"  prueba externa: {len(test)} individuos, {n_err} errores")

    args.out.mkdir(parents=True, exist_ok=True)
    fig_mapa(test, args.out)
    fig_altura_area(test, args.out)
    fig_estratos(args.pipeline, args.out)
    print("  generadas fig4_1, fig4_2 y fig4_3 en", args.out)


if __name__ == "__main__":
    main()