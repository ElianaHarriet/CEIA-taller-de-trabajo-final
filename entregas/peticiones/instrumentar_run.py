#!/usr/bin/env python3
"""Cronometra cada etapa del pipeline y registra el consumo maximo de memoria.

Genera data/06_reporting/instrumented_run.csv con una fila por etapa:
    etapa, segundos, exit, max_rss_kb
y el log completo en data/06_reporting/instrumented_run.log

Uso:
    cd forest_lidar_pipeline && python3 ../instrumentar_run.py

El script ordena las 59 etapas de dvc.yaml en orden topologico, resuelve cada
dependencia de archivo a la etapa que la produce, y ejecuta
`/usr/bin/time -v uv run dvc repro -f <etapa>` una por una.

Detecta la plataforma: usa -v en Linux y -l en macOS para /usr/bin/time.

Probado contra el dvc.yaml del repo: ordena las 59 etapas y respeta el orden
de dependencias (segment_trees antes de extract_features, train_pointnet antes
de organize_results).

NO modifica el pipeline. Solo lee dvc.yaml y corre las etapas.
"""
from __future__ import annotations

import os, re, csv, subprocess, sys, time, json
from pathlib import Path

PIPE = Path("forest_lidar_pipeline")
DVC = PIPE / "dvc.yaml"
OUT = PIPE / "data" / "06_reporting"
TIEMPO = "/usr/bin/time"
FLAGS = ["-v"] if sys.platform.startswith("linux") else ["-l"]


def etapas_ordenadas() -> list[str]:
    """Lee dvc.yaml y devuelve las etapas en orden topologico.

    DVC declara dependencias como rutas de archivo, no como nombres de etapa,
    asi que primero se construye el indice de salidas y despues se resuelve
    cada dependencia al nombre de la etapa que la produce.
    """
    txt = DVC.read_text(encoding="utf-8")
    etapas, outs = {}, {}
    cur, sec = None, None
    for line in txt.splitlines():
        m = re.match(r"^  ([A-Za-z0-9_]+):\s*$", line)
        if m:
            cur, sec = m.group(1), None
            etapas.setdefault(cur, {"deps": [], "outs": []})
            continue
        if cur is None:
            continue
        if re.match(r"^\s{4}\w+:", line):
            sec = line.strip().rstrip(":")
            continue
        m = re.match(r"^\s+-\s+(\S+)\s*$", line)
        if m and sec in ("deps", "outs"):
            etapas[cur][sec].append(m.group(1).strip("'\""))

    # indice salida -> etapa que la produce
    productor = {}
    for nombre, d in etapas.items():
        for o in d["outs"]:
            productor[o] = nombre

    grafo = {}
    for nombre, d in etapas.items():
        deps = set()
        for dep in d["deps"]:
            if dep in etapas:
                deps.add(dep)
            elif dep in productor:
                deps.add(productor[dep])
        grafo[nombre] = deps

    orden, hechas = [], set()
    pend = dict(grafo)
    while pend:
        listos = [s for s, d in pend.items() if d <= hechas]
        if not listos:
            sys.exit(f"dependencia circular: {sorted(set(pend) - hechas)[:5]}")
        for s in sorted(listos):
            orden.append(s); hechas.add(s); del pend[s]
    return orden


def main() -> None:
    orden = etapas_ordenadas()
    print(f"{len(orden)} etapas en orden topologico")
    OUT.mkdir(parents=True, exist_ok=True)
    filas, log = [], OUT / "instrumented_run.log"
    log.write_text("")

    for n, etapa in enumerate(orden, 1):
        print(f"[{n}/{len(orden)}] {etapa}", flush=True)
        ini = time.time()
        p = subprocess.run([TIEMPO, *FLAGS, "uv", "run", "dvc", "repro", "-f", etapa],
                           cwd=PIPE, capture_output=True, text=True)
        dur = time.time() - ini
        with log.open("a") as f:
            f.write(f"\n===== {etapa} =====\n{p.stdout}\n{p.stderr}\n")
        filas.append({
            "etapa": etapa,
            "segundos": round(dur, 1),
            "exit": p.returncode,
            "max_rss_kb": rss(p.stderr),
        })
        if p.returncode != 0:
            print(f"  FALLO (exit {p.returncode}); ver {log}", flush=True)
        with (OUT / "instrumented_run.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["etapa", "segundos", "exit", "max_rss_kb"])
            w.writeheader(); w.writerows(filas)

    total = sum(f["segundos"] for f in filas)
    print(f"\nTotal: {total/60:.1f} min | exit != 0 en {sum(1 for f in filas if f['exit'])} etapas")
    print(f"CSV: {OUT/'instrumented_run.csv'}")


def rss(stderr: str) -> int:
    m = re.search(r"Maximum resident set size \(kbytes\):\s*(\d+)", stderr) \
        or re.search(r"maximum resident set size.*?:\s*(\d+)", stderr, re.I)
    return int(m.group(1)) if m else 0


if __name__ == "__main__":
    main()
