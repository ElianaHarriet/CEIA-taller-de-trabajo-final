#!/usr/bin/env bash
# validate_all.sh — orquesta todos los checks de guidelines/scripts
# Uso: bash guidelines/scripts/validate_all.sh [--strict]
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
TMP="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"   # autolocalizado
STRICT="${1:-}"

echo "=== Validación Academic Style Guidelines v3.2 ==="
echo "Root: $ROOT"
echo "Fecha: $(date -I)"
if [ "$STRICT" = "--fix" ]; then
  echo "Modo: --fix (auto-corrección mecánica)"
fi
echo ""

EXIT=0
run() {
  local name="$1"; shift
  echo "--- $name ---"
  if [ "$STRICT" = "--fix" ]; then
    python3 "$TMP/$name" --fix "$@" || true
  fi
  if python3 "$TMP/$name" "$@" ; then
    echo ""
  else
    EXIT=1
    echo ""
  fi
}

# Capítulos del cuerpo. Cap.3 y Cap.4 se incluyen desde 2026-10-02: hasta entonces
# la validación cubría solo Cap.1-2 y una violación en Cap.3/4 pasaba inadvertida.
CH="$ROOT/memoria/Chapters/Chapter1.tex $ROOT/memoria/Chapters/Chapter2.tex $ROOT/memoria/Chapters/Chapter3.tex $ROOT/memoria/Chapters/Chapter4.tex"

# Primer check: si hay caracteres corruptos, todo lo de abajo es ruido.
run check_caracteres.py
run check_resumen.py
run check_prefijos.py $CH "$ROOT/memoria/memorianueva.tex"
run check_italica.py $CH
run check_monoespaciado.py $CH
run check_decimales.py $CH
run check_tablas.py $CH
run check_figuras.py $CH
run check_orden_ref.py $CH
run check_intro_citas.py "$ROOT/memoria/Chapters/Chapter2.tex"
run check_cap2_cap3.py
run check_parrafos.py $CH
run check_subseccion.py $CH
# audit_chapter.py NO va aqui: es una lista de revision ("revisar si..."), no un verificador
# binario. Como gate dejaria validate_all.sh permanentemente en rojo. Uso manual:
#   python3 guidelines/scripts/audit_chapter.py memoria/Chapters/ChapterN.tex

echo "=== Extras ==="
# Orden mencion/leyenda sobre el PDF renderizado. Corre sobre el PDF que haya
# en memoria/, asi que hay que compilar antes de correrlo.
if [ -f "$ROOT/memoria/memorianueva.pdf" ]; then
  if python3 "$TMP/check_orden_render.py" "$ROOT/memoria/memorianueva.pdf"; then
    echo ""
  else
    EXIT=1
    echo ""
  fi
fi
if grep -rq "textcolor{orange}" "$ROOT/memoria/" 2>/dev/null; then
  echo "❌ Queda \\textcolor{orange} en memoria/ (debe ir a guidelines/tracking/)"
  grep -rn "textcolor{orange}" "$ROOT/memoria/"
  EXIT=1
else
  echo "✅ Sin naranja en memoria/"
fi
echo ""
if grep -rq "intra-sitio" "$ROOT/memoria/Chapters" "$ROOT/memoria/memorianueva.tex" 2>/dev/null; then
  echo "❌ Queda intra-sitio en entregable (debe intrasitio)"
  grep -rn "intra-sitio" "$ROOT/memoria/Chapters" "$ROOT/memoria/memorianueva.tex"
else
  echo "✅ Prefijos guión ya OK (doble check entregable)"
fi
# .notas/ excluido (no entregable)
echo ""

if [ "$EXIT" -eq 0 ]; then
  echo "✅ VALIDACIÓN OK — listo para compilar y entregar"
else
  echo "❌ VALIDACIÓN CON ERRORES — corregir arriba antes de entregar"
  echo "   Ver guidelines/Academic Style Guidelines.md Apéndices A-C"
fi
exit $EXIT
