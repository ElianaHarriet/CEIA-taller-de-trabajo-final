# Entrega 9 — correcciones de la V8

**Origen:** devolución de María Carina Roldán (27/10/2026) sobre la V8 (62 pág., 8 anotaciones).
Fuente: `entregas/correcciones/TI_Harriet_Eliana_V8_annotada_por_catedra.pdf`.
Texto de la devolución: "La última entrega está muy bien. Te dejo algunas observaciones en los
capítulos 3 y 4 de la versión 8."

**Rama:** `entrega9` (desde `main` en `8955dd8`, que ya incluye el PR #8).
**Documento:** 58 páginas (la V8 tenía 62).

| ID | Pág. V8 | Corrección | Estado | Dónde |
|---|---|---|---|---|
| C1 | 5 (III) | "actualizar o borrar la página" (Agradecimientos) | cerrado | La página era la plantilla ("es totalmente OPCIONAL"). Se eliminó el bloque `acknowledgements` de `memorianueva.tex`. Decisión de la autora |
| C2 | 13 (XI) | "actualizar o borrar la página" (Dedicado a… [OPCIONAL]) | cerrado | Se eliminó el `\dedicatory{}` de `memorianueva.tex` |
| C3 | 3 | "itálica" sobre *Visible Atmospherically Resistant* | cerrado | `Chapter1.tex`: el nombre va en `\textit{}`. **Además la sigla estaba mal**: decía `(HSI)`, que es el hiperespectral, cuando el índice es VARI. Corregido a (VARI) |
| C4 | 10 | "qué es esto? no me queda claro" | cerrado | `Chapter2.tex`: la frase remitía a `Estructuras Memoria Tecnica.csv:12`, un archivo del instructivo de la cátedra que no existe para el lector. Quedó "Por ello el entrenamiento fue íntegramente desde cero" |
| C5 | 17 | "«así que» es muy informal. podría ser «por lo que»" | cerrado | §3.2, párrafo del nivel de familia (reescrito en la entrega 8) |
| C6 | 18 | "esta sección ocupa 3 páginas y media. es demasiado" (opciones: recortar o desglosar) | cerrado | §3.2.2 partida en **3.2.2 Arquitectura de la rama de nube cruda** (con pérdida, optimizador y la tabla 3.3) y **3.2.3 Alcance de la rama y variante jerárquica**. Además se quitó la idea repetida ("no es de implementación sino de datos" aparecía dos veces). Ahora 2 + 1 páginas |
| C7 | 38 | el texto de arriba "queda como flotando en el medio" (opciones: pegarlo a la figura o pasarlo al texto) | cerrado | La Fig. 4.3 traía el título adentro de la imagen (`suptitle` + `set_title`), duplicando la leyenda. Se quitaron del generador y se regeneró el PNG. La leyenda ahora dice "de la prueba externa" y "el rótulo de cada barra indica el tamaño muestral" |
| C8 | 40 | «"La tabla refleja" (se entiende que es la tabla 4.12)» | cerrado | `Chapter4.tex` §4.4.1: la tabla ya se había mencionado con número en la frase anterior; en la posterior quedó "La tabla refleja" |

## Consecuencias en la paginación (leer antes de tocar nada)

Quitar las dos páginas de preliminares **corrió la paridad recto/verso** del documento completo
(es `openright`: cada capítulo arranca en página impar). Por eso el Cap. 4 pasó de 15 a 16 páginas
de contenido sin que se le hubiera agregado nada. Se corrigió quitando una oración redundante al
final de §4.4.6 ("La documentación del repositorio ya establece estas condiciones…"), que era la
única línea que se derramaba a la página 42. Resultado: Cap. 4 vuelve a 15.

**Extensión final**, dentro de lo que pide la cátedra: Cap. 1 = 5, Cap. 2 = 5, Cap. 3 = 16 (15-20),
Cap. 4 = 15 (10-15).

## Pendientes

| ID | Pendiente | Por qué | Acción sugerida |
|---|---|---|---|
| P1 | **Regenerar las Figs. 4.2 y 4.3 con el lienzo angosto** | El generador usa `figsize=(6, …)` a 180 dpi. Angostando a 4,2 pulgadas y subiendo la fuente a 10,5 las figuras ganan legibilidad | Ninguna urgencia: la cátedra no lo pidió. Si se hace, regenerar las tres del script y comparar |
| P2 | **F1 — Nombres de los jurados** | La portada dice "Jurado 1/2/3 (a definir)" | Completar antes de la entrega |
| P3 | **F2 — Fecha de la portada** | Dice "diciembre de 2026" | Confirmar con la cátedra |
| P4 | **Aviso "There were undefined references" en el log** | No es una referencia rota: el PDF no tiene ningún `??` y las 87 referencias resuelven. Es `biblatex` pidiendo un rerun | Cosmético |

## Cómo se regeneran las figuras del Cap. 4

Los datos del pipeline **no están en este repositorio** (solo hay `.dvc` vacíos). Están en el
proyecto hermano:

```bash
CEIA-trabajo_final/forest_lidar_pipeline/.venv/bin/python memoria/Figures/fig4_error_figures.py \
    --pipeline /Users/elianah/fiuba/CEIA/CEIA-proyecto_final/forest_lidar_pipeline \
    --out /tmp/figs
```

Verificación hecha al regenerar: `fig4_1` y `fig4_2` salieron **pixel a pixel idénticas** a las
versionadas, lo que confirma que los datos y el código coinciden; solo cambió `fig4_3`, como se
esperaba.

## Validación contra `guidelines/` y `Estructuras Memoria Tecnica.csv`

**Reparto final (58 pág.):** Cap. 1 = 5, Cap. 2 = 5, Cap. 3 = 16, Cap. 4 = 15, Cap. 5 = 4 (plantilla, P11).

- Estructura de capítulos y secciones: coincide con el CSV (1.1-1.4, 2.1-2.4, 3.1-3.4, 4.1-4.4).
- Totales por capítulo: dentro del rango de la cátedra (5 / 5 / 15-20 / 10-15).
- Desvíos **por sección** (el CSV estima y los totales cierran): 3.4 = 5 pág. (CSV 3-4),
  4.3 = 6 (CSV 2-3), 4.4 = 5 (CSV 2-3). Se dejan: recortar 4.3/4.4 sacaría al Cap. 4 del mínimo.
- Cap. 5 no cumple el CSV (pide 5.1-5.3 en 2 pág.); queda intacto por decisión de la autora (P11).
- **Banda nueva detectada y cerrada:** al quitar Agradecimientos y Dedicatoria la paginación corrió
  y la Tabla 1.1 (`tab:estado-arte`) caía mal, dejando 370 pt en blanco al pie de la pág. 14.
  Se movió el bloque al cierre de §1.3 con `[!t]`: ahora la banda es de 114 pt, no hay párrafos
  de más de 10 líneas y la tabla sigue dentro de §1.3 (pág. 14) y después de su mención.
- Banda de 331 pt en la pág. 15: cierre del Cap. 1 (aceptada como P7 en la entrega 8).
- Única leyenda de más de 2 líneas: FIGURA 3.5 (pág. 28), preexistente.
- `check_orden_ref`, `check_orden_render`, `check_rendered` (41), `check_subseccion`,
  `check_caracteres`, `parrafos_largos` (>10: 0) y `validate_all.sh`: todos OK. 0 `??`.
- `entregas/versiones/TI_Harriet_Eliana_V9.pdf` regenerada: idéntica al documento, 58 pág.

## Cap. 5 — redacción final (sin borrador)

Estructura del CSV: `\chapter{Conclusiones}` + `\section{Logros alcanzados}` (5.1),
`\section{Conocimientos aplicados}` (5.2) y `\section{Trabajo futuro}` (5.3). Dos páginas, sin tablas ni gráficos.

- **§5.1** con cifras propias del trabajo: 2671 candidatos → 2442 árboles y F1 0,82 vs 0,48;
  27 variables estructurales + 84 espectrales con 0,12 % de faltantes; Random Forest 0,705
  (desvío 0,109, exactitud balanceada 0,774) frente a XGBoost 0,576/0,636, PointNet++ 0,567 y
  LightGBM 0,386; franja norte 0,580 y 0,400; ablación 0,724 vs 0,557 (16,63 puntos contra el color);
  comparación con Fan et al. (91,82 %) y Quan et al. (75,7 %) limitada por la métrica;
  especie sin alcanzar (0,544 con desvío 0,059, umbral 0,60, dos clases con un solo ejemplar);
  59 etapas de DVC, 20 GB y suite de 55 funciones con 83 casos.
- **§5.2** mapea asignatura → decisión: aprendizaje profundo (PyTorch, PointNet++, Adam, dropout),
  aprendizaje de máquina I (ciclo de vida, partición, hiperparámetros, métricas), análisis de datos
  y estadística (111 variables, QC, matriz de confusión), visión por computadora I (suavizado
  gaussiano, ventana variable, cuencas), operaciones de aprendizaje automático (DVC, versionado,
  inferencia en lote) y gestión de proyectos (recorte de alcance).
- **§5.3** líneas de continuidad: ampliar etiquetas por clase, corregir el sesgo hacia el subdominante,
  extender a nuevos escenarios de vuelo, y mejorar PointNet++ y la incorporación espectral.
- **Corrección:** se eliminó la afirmación de que la validación taxonómica con el INTA quedaba pendiente
  (era falsa). También se quitó la misma frase de `Chapter1.tex` §1.4, que la replicaba.
- Registro alineado con los capítulos 1 a 4: resultados en presente, sujetos concretos, sin "asimismo"
  ni frases de anuncio. Build y validaciones en verde; 0 `??`.

## Terminología

- Se reemplazó "Project Charter" por "plan de trabajo" (8 apariciones: cap. 1, 2, 3 ×2, 4 ×3 y 5),
  para no usar un término en inglés y respetar la regla del taller "trabajo" en lugar de "proyecto" (R16/P3).
- Se corrigió la lectura de las 23 pruebas omitidas: son opcionales (requieren datos del pipeline) y en la ejecución completa corrieron con éxito; no quedan "por comprobar". Ajustado en `Chapter4.tex` §4.4.2 y en §5.1.
