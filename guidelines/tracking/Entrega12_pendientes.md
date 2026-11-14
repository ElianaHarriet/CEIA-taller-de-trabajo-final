# Entrega 12 — correcciones del director (ronda del 13-nov-2026)

**Origen:** comentarios de Martín Galarza (INTA EEA Yuto) sobre la V11.
**Rama:** `entrega12` (desde `main` en `514840d`, que ya incluye el PR #11 de `entrega11`).
**Documento:** 58 páginas (igual que la V11).

## Correcciones aplicadas

| ID | Observación del director | Decisión | Dónde se aplicó |
|---|---|---|---|
| D1 | “es un bosque de Umbral al Chaco, no es Yungas” | Reemplazo total: se elimina toda mención a Yungas | Cap. 1 (§1.1 título y primer párrafo, objetivo general), Cap. 2 (§2.2 y tabla 2.2), Cap. 3 (vuelo), resumen y palabras clave |
| D2 | “revisaría el concepto de grupo subdominante; las categorías forestales son dominantes, codominantes, intermedios y suprimidos” | Renombrar el segundo grupo a **codominante** y describirlo como “dosel general” | Cap. 3, Cap. 4, Cap. 5, Fig. 2.1, Fig. 3.3, Figs. 4.1–4.3 y sus scripts |
| D3 | “CAPA creería que es guayacán y no palo blanco” | **Guayacán** (*Caesalpinia paraguariensis*, Fabaceae) | Cap. 2 (§2.2), Cap. 3 (familias), Cap. 4 (§4.3) |

## Detalle de cada corrección

### D1 — Umbral al Chaco, no Yungas

- §1.1: título “LiDAR e inteligencia artificial para segmentación y clasificación arbórea en el bosque Umbral al Chaco”.
- Primer párrafo: “Los bosques nativos del noroeste argentino… El trabajo se realizó sobre el bosque Umbral al Chaco, un bosque nativo de transición hacia el Chaco semiárido.”
- Objetivo general, §2.2, tabla 2.2 (“Vuelo Umbral al Chaco”), Cap. 3 y resumen: “bosques nativos del Umbral al Chaco”.
- Palabras clave: “bosque nativo, Umbral al Chaco”.
- Verificación: 0 apariciones de “Yungas” en el PDF y en los metadatos.

### D2 — Subdominante → Codominante

- Texto: 23 reemplazos en Cap. 3, Cap. 4 y Cap. 5 (`Codominante`, `codominante`, `Codominantes`, `codominantes`).
- §3.2: “codominante (dosel general, *Aspidosperma quebracho-blanco*, *Anadenanthera colubrina* y *Caesalpinia paraguariensis*)”, antes “estrato intermedio”.
- Figuras regeneradas (mismo tamaño en píxeles, solo cambia el rótulo): `fig2_1_distribucion.png`,
  `fig3_3_distribucion_antes_despues.png`, `fig4_1_error_map.png`, `fig4_2_error_altura_area.png`
  (fig4_3 no contenía el rótulo). Scripts actualizados: `fig2_figuras_distribucion.py`, `fig4_error_figures.py`.

### D3 — CAPA = guayacán

- §2.2: “*Caesalpinia paraguariensis* (guayacán) 14 (29,2 %)”, antes “*Calycophyllum multiflorum* (palo blanco)”.
- §3.2: “mapea cinco especies a **cuatro** familias”; ANCO y CAPA comparten Fabaceae. Se reescribió el párrafo
  que justificaba descartar el nivel de familia (antes afirmaba una relación uno a uno especie–familia).
- §4.3: “un CAPA (guayacán)”.

## Verificación

- Build: 0 errores · `validate_all.sh` ✅ · párrafos > 10 líneas: 0 · `??`: 0.
- 58 páginas · Cap. 1 = 5 · Cap. 2 = 5 · Cap. 3 = 16 · Cap. 4 = 15 · Cap. 5 = 2 → todo dentro de
  `Estructuras Memoria Tecnica.csv`.
- Huecos > 120 pt: solo portada/índices/listas (p3, p6, p7, p10), últimas páginas de capítulo
  (p15, p21, p38) y fin de bibliografía (p58).
- Figuras regeneradas sin cambios de dimensiones, por lo que la paginación se mantiene.

## Pendientes

| ID | Pendiente | Por qué | Acción sugerida |
|---|---|---|---|
| P1 | **`config/taxonomy.yaml` del pipeline** | Sigue diciendo `Subdominante` y `CAPA: Rubiaceae / palo blanco`; el subrepo `CEIA-trabajo_final` es independiente | Actualizar en un commit del pipeline, con sus tests, si se quiere consistencia código–memoria |
| P2 | **Nombres de los jurados** | Portada: “Jurado 1/2/3 (a definir)” | Completar cuando la cátedra designe |
| P3 | **Fecha de portada** | “diciembre de 2026” | Confirmar |
