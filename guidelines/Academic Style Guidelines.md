# Lineamientos de Estilo Académico para el Trabajo Final

**Documento de referencia:** Compilación de correcciones aplicadas al charter del proyecto  
**Fecha de creación:** 10 de noviembre de 2025  
**Propósito:** Mantener consistencia en el estilo académico a lo largo de todo el documento

---

## 1. Gerundios

**Regla:** Evitar el uso de gerundios en la medida de lo posible.

### Estrategias de corrección:

#### a) Convertir a infinitivo
- ❌ "permitiendo la obtención de..."
- ✅ "que permiten la obtención de..."

#### b) Convertir a oraciones separadas
- ❌ "Los modelos generados a partir de estas técnicas representan la información mediante nubes de puntos, cuyo tamaño puede alcanzar o superar el orden de los gigabytes, debido a la alta densidad de datos."
- ✅ "Los modelos generados a partir de estas técnicas representan la información mediante nubes de puntos (archivos .las), cuyo tamaño puede alcanzar o superar el orden de los gigabytes, debido a la alta densidad de datos."

#### c) Usar construcciones alternativas
- ❌ "focalizándose en..."
- ✅ "con foco en..."
- ❌ "contribuyendo al monitoreo..."
- ✅ "contribuir al monitoreo..."

#### d) Usar cláusulas relativas
- ❌ "un pipeline integral, permitiendo generar..."
- ✅ "un pipeline integral que permite generar..."

---

## 2. Mayúsculas y minúsculas

### Después de dos puntos
**Regla:** Siempre usar minúscula después de dos puntos (excepto nombres propios).

**Ejemplos:**
- ❌ "se supone que: INTA garantizará..."
- ✅ "se supone que: INTA garantizará..." (OK porque INTA es nombre propio)
- ❌ "Propósito del proyecto: Dotar a INTA..."
- ✅ "Propósito del proyecto: dotar a INTA..."
- ❌ "Esto incluye: Filtrado de ruido..."
- ✅ "Esto incluye: filtrado de ruido..."

**Casos especiales con siglas técnicas:**
Cuando después de dos puntos sigue una sigla técnica, mantener las mayúsculas de la sigla:
- ✅ "Exportes: CSV, Parquet"
- ✅ "métricas: IoU, Dice"
- ✅ "Formato requerido: LAS 1.2 es el estándar."

**Excepción:** Solo usar minúscula inicial cuando NO es una sigla sino una palabra común:
- ❌ "Esto incluye: Filtrado de ruido..."
- ✅ "Esto incluye: filtrado de ruido..."

### Roles y títulos
**Regla:** En historias de usuario y roles descriptivos, usar minúsculas.

**Ejemplos:**
- ❌ "Como Técnico INTA Yuto..."
- ✅ "Como técnico INTA Yuto..."
- ❌ "Como Investigador INTA..."
- ✅ "Como investigador INTA..."
- ❌ "Roles considerados: Técnico INTA Yuto, Investigador INTA"
- ✅ "Roles considerados: técnico INTA Yuto, investigador INTA"

### Prioridades y estados
**Regla:** Niveles de prioridad en minúsculas.

**Ejemplos:**
- ❌ "[Prioridad: Alta]"
- ✅ "[Prioridad: alta]"
- ❌ "[Prioridad: Media]"
- ✅ "[Prioridad: media]"
- ❌ "[Prioridad: Muy Alta]"
- ✅ "[Prioridad: muy alta]"

### Siglas y acrónimos
**Regla:** IA siempre en mayúsculas (no "ia" ni "Ia"). Nombres propios de organizaciones siempre en mayúsculas (INTA, FIUBA, LSE, UNJu).

---

## 3. Uso de cursivas (itálicas)

**Regla general:** Términos en inglés, expresiones latinas y siglas técnicas van en cursiva.

**Ejemplos:**
- ✅ \textit{Light Detection and Ranging} (LiDAR)
- ✅ \textit{Cross-Industry Standard Process for Data Mining} (CRISP-DM)
- ✅ \textit{e.g.}, \textit{i.e.}
- ✅ \emph{Sprint Review}, \emph{Product Backlog}
- ✅ \textit{DTM} (\textit{Digital Terrain Model})
- ✅ \textit{DSM} (\textit{Digital Surface Model})
- ✅ \textit{nDSM} (\textit{normalized DSM})

**Siglas técnicas - primera aparición:**
Cuando una sigla técnica aparece por primera vez, debe incluirse su definición completa en itálica:
- ✅ "Se generan el \textit{DTM} (\textit{Digital Terrain Model}, modelo digital del terreno) y el \textit{DSM} (\textit{Digital Surface Model}, modelo digital de superficie)"
- Apariciones posteriores: usar solo \textit{DTM}, \textit{DSM}, \textit{nDSM} en itálica

**Excepción:** Cuando el término extranjero ya está ampliamente adoptado y no requiere énfasis (evaluar caso por caso).

### Regla especial: Items de listas

**Regla:** Los items de listas NO requieren cursiva. Usar texto plano para los labels/títulos de items.

**Ejemplos:**
- ❌ `\item \emph{Título del item:} descripción...`
- ✅ `\item Título del item: descripción...`
- ❌ `\item \emph{HU1.} Historia de usuario...`
- ✅ `\item HU1. Historia de usuario...`

**Importante:** Esta regla aplica a:
- Items principales de listas (`\item`)
- Sub-items en listas anidadas
- Títulos de historias de usuario, épicas, criterios de aceptación
- Labels descriptivos en enumeraciones

**Dónde SÍ usar cursiva en listas:**
Solo para términos técnicos en inglés o conceptos específicos dentro del texto del item:
- ✅ `\item Validación: se utilizará \textit{hold-out} por bloques o \textit{k-fold} espacial.`
- ✅ `\item El modelo incluirá \textit{feature importance} y análisis de errores.`

---

## 4. Formato de números

### Números menores a diez
**Regla:** En texto narrativo, escribir en letras los números del uno al nueve. Usar cifras para 10 en adelante.

**Ejemplos:**
- ❌ "cada 6 meses"
- ✅ "cada seis meses"
- ❌ "hasta 6 categorías"
- ✅ "hasta seis categorías"
- ❌ "1 sitio"
- ✅ "un sitio"

**Excepciones:** 
- Números en contextos técnicos: Story Points (SP: 1, 3, 5, 8, 13), versiones (LAS 1.2/1.4), medidas (0,10 m), épicas (Épica 1, 2, 3), IDs (HU1, HU2)
- Números en fórmulas matemáticas
- Números en tablas y listas técnicas

### Decimales
**Regla:** Usar coma para separador decimal en español académico.

**Ejemplos:**
- ❌ "macro-F1 ≥ 0.70"
- ✅ "macro-F1 ≥ 0,70"
- ❌ "umbral de 0.50"
- ✅ "umbral de 0,50"

**Excepciones:**
- Versiones de formato técnico: LAS 1.2/1.4 (mantener punto)
- Números de leyes y normativas: Ley 25.326 (mantener punto)
- Comandos y parámetros LaTeX: width=0.6, vspace{0.5em} (mantener punto)

### Separadores de miles
**Regla:** No usar puntos ni comas como separadores de miles en español académico. Usar espacio fino o nada.

**Ejemplos:**
- ❌ 1.000 hectáreas
- ✅ 1000 hectáreas
- ✅ 1\,000 hectáreas (con espacio fino en LaTeX, opcional)

### Rangos numéricos
**Regla:** Usar guion corto (--) en LaTeX para rangos.

**Ejemplos:**
- ✅ 200--300 ha
- ✅ 6--12 meses

---

## 5. Expresiones específicas

### "Con base en" vs "en base a"
**Regla:** Usar "con base en" (forma académica correcta).

**Ejemplos:**
- ❌ "en base a los datos disponibles"
- ✅ "con base en los datos disponibles"

### "A partir de"
**Regla:** Preferir "a partir de" para indicar origen o fundamento.

**Ejemplos:**
- ✅ "a partir de nubes de puntos LiDAR"
- ✅ "modelos generados a partir de estas técnicas"

### "El cual", "los cuales", "el mismo", "los mismos"
**Regla:** Evitar expresiones como "el cual", "la cual", "los cuales", "las cuales", "el mismo", "la misma", "los mismos", "las mismas". En la mayoría de los casos, pueden reemplazarse por el pronombre relativo "que" para lograr una construcción más simple y directa.

**Ejemplos:**
- ❌ "el diagrama de Gantt, el cual muestra..."
- ✅ "el diagrama de Gantt, que muestra..."
- ❌ "servicios ambientales de los cuales dependen..."
- ✅ "servicios ambientales de que dependen..."
- ❌ "Se aplicará el mismo criterio"
- ✅ "Se aplicará el criterio mencionado" o "Se aplicará ese criterio"

### Expresiones formales
**Regla:** Preferir construcciones formales en lugar de expresiones coloquiales.

**Ejemplos:**
- ❌ "Esto deja la puerta abierta para futuras implementaciones"
- ✅ "De este modo, se mantiene la posibilidad de incorporar la implementación en etapas posteriores"

---

## 6. Estructura de secciones en LaTeX

### Numeración automática
**Regla:** NO incluir números manualmente en los títulos de sección. LaTeX los numera automáticamente.

**Ejemplos:**
- ❌ `\section{1. Descripción técnica-conceptual del proyecto}`
- ✅ `\section{Descripción técnica-conceptual del proyecto}`

### Comando \titulo
**Regla:** El comando `\titulo` de la plantilla charter.cls solo debe usarse una vez en el preámbulo para definir el título del documento. NO usarlo dentro del contenido del documento.

**Uso correcto:**
```latex
% En el preámbulo:
\titulo{Aplicaciones de IA a la segmentación y clasificación de datos LIDAR...}

% Dentro del documento, evitar negrita en subtítulos:
\emph{Funcionalidades opcionales} (se implementarán según...)
\emph{Criterio para Story Points (SP).} Se puntúa cada historia...
```

---

## 7. Control de viudas y huérfanas

### Títulos huérfanos
**Regla:** Evitar que títulos importantes queden solos al final de una página.

**Solución aplicada:**
```latex
% En el preámbulo:
\usepackage{needspace}
\widowpenalty=10000
\clubpenalty=10000

% Antes de títulos importantes en el contenido:
\needspace{3\baselineskip}
\emph{Riesgos identificados:}
```

**Cuándo aplicar `\needspace`:**
- Antes de subtítulos importantes dentro de secciones largas
- Especialmente antes de listas que siguen a un subtítulo
- En transiciones críticas del documento
- Antes de items en listas que quedan huérfanos al final de página

**Importante:** La configuración global con `enumitem` (`\setlist{before=\needspace{...}}`) no funciona confiablemente para items internos de listas. Es mejor agregar `\needspace{4\baselineskip}` manualmente antes de cada item problemático.

---

## 8. Redacción académica general

### Objetividad y precisión
- Usar lenguaje preciso y técnico cuando corresponda
- Evitar ambigüedades
- Definir términos técnicos la primera vez que se usan

### Párrafos
- Mantener párrafos de longitud razonable (no más de 8-10 líneas)
- Un párrafo = una idea principal
- Usar conectores lógicos entre párrafos

### Voz activa vs pasiva
- Preferir voz activa cuando sea posible
- Voz pasiva aceptable en contextos técnicos específicos

---

## 9. Consistencia terminológica

### Términos clave del proyecto
Mantener consistencia en el uso de:
- **LiDAR** (no Lidar, ni LIDAR en algunos casos y LiDAR en otros)
- **INTA Yuto** (completo cuando se menciona por primera vez en una sección)
- **pipeline** (italizado o no, decidir y mantener consistencia)
- **nubes de puntos** (no "nube de punto")
- **árboles de gran porte** (término acordado con INTA)

### Unidades
- Siempre con espacio entre número y unidad: 200 ha, 120 árboles
- Usar abreviaturas estándar: ha (hectáreas), km (kilómetros)

---

## 10. Referencias y citas

### Formato de secciones internas
**Regla:** Usar referencias de LaTeX, no escribir números a mano.

**Ejemplo:**
- ✅ "como se detalla en la Sección~\ref{sec:gobernanza}"
- ❌ "como se detalla en la Sección 12"

### Captions de figuras y tablas
**Regla:** Todas las captions de figuras y tablas deben finalizar con punto.

**Ejemplos:**
- ❌ `\caption{WBS — HU1 a HU4}`
- ✅ `\caption{WBS — HU1 a HU4.}`
- ❌ `\caption{Diagrama de Gantt - Sprints 0 a 3}`
- ✅ `\caption{Diagrama de Gantt - Sprints 0 a 3.}`
- ❌ `\caption{Diagrama en bloques del sistema propuesto}`
- ✅ `\caption{Diagrama en bloques del sistema propuesto.}`

### Tareas técnicas en tablas
**Regla:** Todas las tareas técnicas en tablas (WBS, planificación de sprints) deben finalizar con punto.

**Ejemplos:**
- ❌ `HU1 & Configurar estructura de carpetas y archivo de configuración (rutas, seeds) & 2\,h & Alta`
- ✅ `HU1 & Configurar estructura de carpetas y archivo de configuración (rutas, seeds). & 2\,h & Alta`
- ❌ `2 & Script de ingesta y validación LiDAR (HU1) & 12\,h & 0\%`
- ✅ `2 & Script de ingesta y validación LiDAR (HU1). & 12\,h & 0\%`
- ❌ `14 & Diseño de presentación para defensa & 8\,h & 0\%`
- ✅ `14 & Diseño de presentación para defensa. & 8\,h & 0\%`

---

## 11. Checklist de revisión

Antes de considerar una sección terminada, verificar:

- [ ] No hay gerundios innecesarios
- [ ] Todas las siglas están correctamente capitalizadas
- [ ] Términos en inglés y siglas técnicas (DTM, DSM, nDSM) están en cursiva
- [ ] Siglas técnicas definidas en primera aparición
- [ ] Items de listas sin cursiva en labels/títulos (solo cursiva para términos técnicos dentro del texto)
- [ ] Captions de figuras y tablas finalizan con punto
- [ ] Tareas técnicas en tablas finalizan con punto
- [ ] Números sin separadores de miles incorrectos
- [ ] Números del 1-9 escritos en letras en texto narrativo (excepto contextos técnicos)
- [ ] Decimales con coma (0,70 no 0.70) excepto en comandos LaTeX y versiones técnicas
- [ ] "Con base en" en lugar de "en base a"
- [ ] Evitar "el cual", "los cuales", "el mismo", "los mismos" (reemplazar por "que")
- [ ] Minúsculas después de dos puntos (excepto nombres propios)
- [ ] Roles y prioridades en minúsculas ("Como técnico...", "Prioridad: alta")
- [ ] Expresiones formales en lugar de coloquiales
- [ ] Títulos de sección sin numeración manual
- [ ] No se usa `\titulo` dentro del contenido del documento
- [ ] Títulos importantes tienen `\needspace` si es necesario
- [ ] Terminología consistente en toda la sección
- [ ] Referencias internas usan `\ref`, no números manuales
- [ ] Fórmulas matemáticas con espaciado correcto (usar $+$ en lugar de + para operadores)
- [ ] Sigla IA expandida la primera vez (inteligencia artificial (IA)), título sin sigla
- [ ] Resumen limitado a proyecto + vínculo empresa + herramientas carrera
- [ ] Formatos .las/.laz en regular, archivo literal con \texttt{}
- [ ] "de manera" en lugar de "de forma"
- [ ] Figuras en misma subsección, caption 2 líneas, ancho 0.85-0.92\textwidth
- [ ] Sigla entre paréntesis inmediata al término (HSI)
- [ ] Itálica solo para aclarar sigla en inglés, `batch_size` con \texttt{}
- [ ] Sin conector "En conjunto," de relleno
- [ ] Sin naranja en PDF entregado; pendientes en tracking versionado
- [ ] Tablas con texto a la izquierda y punto final por oración
- [ ] Cap. 2 sin hiperparámetros (reservados para Cap. 3)
- [ ] Sin spoilers de resultados en Cap. 2 (comparaciones reservadas para Cap. 4) (usar $+$ en lugar de + para operadores)

---

## 12. Negritas (nueva regla)

**Regla:** Evitar el uso de negrita en el contenido. Solo se admite negrita en los títulos de sección/subsección definidos por LaTeX.

**Cómo reemplazar:**
- Usar `\emph{...}` para énfasis puntual.
- Si funciona como subtítulo dentro del texto y se desea más jerarquía, preferir `\subsection*{...}` o `\subsubsection*{...}` (sin numeración), o `\emph{...}` si no se quiere crear un título.
- En tablas, evitar `\textbf{...}` en celdas; usar formato regular o versalitas `\textsc{...}` si se necesita distinción leve.

**Ejemplos:**
- ❌ `\textbf{Alcance ajustado:}`
- ✅ `\emph{Alcance ajustado:}`
- ✅ `\subsubsection*{Alcance ajustado}` (si se desea como subtítulo)

---

## 13. Siglas y primera mención (IA)

**Regla:** La primera vez que aparece una sigla, escribir el nombre completo seguido de la sigla entre paréntesis. En el título y en el resumen, evitar siglas; usar el nombre completo.

**Ejemplos:**
- ❌ Título: "Aplicaciones de IA a la segmentación..."
- ✅ Título: "Aplicaciones de inteligencia artificial a la segmentación..."
- ❌ "para un lector no experto en IA, cómo una nube..."
- ✅ "para un lector no experto en inteligencia artificial (IA), cómo una nube..."

**Nota portada:** En `portada.tex` el título debe ir sin siglas, con "inteligencia artificial" completo.

---

## 14. Estructura del resumen

**Regla:** El resumen debe limitarse a: qué es el proyecto, si está ligado a una empresa/institución y qué herramientas de la carrera se utilizaron. Todos los detalles van en el cuerpo del trabajo.

**Checklist resumen:**
- [ ] Qué es el proyecto (1 párrafo)
- [ ] Vínculo con empresa/institución (1 frase, ej. INTA Yuto + LSE FIUBA)
- [ ] Herramientas de la carrera aplicadas (1 párrafo, ej. procesamiento de nubes, ML/DL, validación)
- [ ] No incluir detalles de figuras, métricas finas ni metodología extensa

---

## 15. Formatos de archivo

**Regla:** Los formatos y extensiones de archivo se escriben con tipografía normal (regular), sin `\texttt{}` ni cursiva, cuando se mencionan como formato genérico.

**Ejemplos:**
- ❌ formato \texttt{.las}/\texttt{.laz} o \textit{.las}
- ✅ formato .las/.laz (regular, punto incluido)
- ❌ archivo \texttt{IA LIDAR Data 001.las} en descripción general
- ✅ archivo \texttt{IA LIDAR Data 001.las} solo cuando es nombre literal de archivo concreto (con \texttt{}), pero formato genérico en regular

**Distinción:** Nombre literal de archivo concreto → \texttt{} (ej. \texttt{IA LIDAR Data 001.las}); mención del formato como concepto → regular (.las/.laz).

---

## 16. Expresiones "de forma" vs "de manera"

**Regla:** Preferir "de manera" a "de forma" para construcciones adverbiales.

**Ejemplos:**
- ❌ "segmentar árboles individuales de forma automatizada"
- ✅ "segmentar árboles individuales de manera automatizada"
- ❌ "procesar de forma escalable"
- ✅ "procesar de manera escalable"

---

## 17. Figuras: tamaño y ubicación

**Regla:** La figura debe ir como mínimo en la misma subsección donde se la referencia por primera vez. El caption se limita a dos líneas; los detalles van en el texto. Ajustar el ancho para no dejar blanco excesivo a los costados.

**Recomendación:**
- Usar `width=0.85\textwidth` a `0.92\textwidth` para CHM/dosel (no `0.65` angosto)
- Caption de Fig. 1.1: máximo dos líneas, sin repetir metodología extensa (ej. "CHM con copas derivado de nube preliminar Taller UNJu (4,2 GB).")
- Verificar con `\ref{}` previo y compilación que no quede huérfana

---

## 18. Paréntesis de siglas

**Regla:** La sigla entre paréntesis debe ir inmediatamente después del término que abrevia, antes de cualquier modificador.

**Ejemplos:**
- ❌ "índice Visible Atmospherically Resistant Index en borde rojo (HSI)"
- ✅ "índice Visible Atmospherically Resistant Index (HSI) en borde rojo"

---

## 19. Itálica para términos en inglés

**Regla:** La itálica se reserva para aclaraciones de siglas en inglés y términos técnicos no traducidos, no para todo término en inglés. Revisar caso por caso; `batch size`, `point cloud` solo en itálica si aclara sigla.

**Ejemplos:**
- ✅ \textit{Visible Atmospherically Resistant Index} (HSI) — aclara sigla HSI
- ❌ \texttt{batch size} o \textit{batch size} si es parámetro literal → debe ser \texttt{batch\_size} (literal de `params.yaml`)
- ✅ \texttt{batch\_size} 16 (literal de implementación, con \texttt{})
- Revisar `overall accuracy (OA)`, `enhanced down-sampling` — normal si no aclara sigla

---

## 20. Conectores y muletillas

**Regla:** Evitar conectores de relleno como "En conjunto," al inicio de párrafo si no aporta transición lógica.

**Ejemplos:**
- ❌ "En conjunto, los enfoques clásicos muestran..."
- ✅ "Los enfoques clásicos muestran..." o "En síntesis, los enfoques..."

---

## 21. Aclaraciones en naranja y tracking interno

**Regla:** Para aprobar el capítulo, borrar todas las aclaraciones en naranja del PDF entregado. Si es necesario dejar constancia de pendientes, crear un documento interno de tracking versionado en `guidelines/tracking/` y reemplazar las marcas naranjas por texto definitivo o por omisión.

**Documento de tracking:** `guidelines/tracking/Cap1_naranjas.md` (versionado) con tabla: ID | Ubicación (Cap./Sección) | Pendiente | Fuente | Estado.

**Ejemplo:**
- ❌ En PDF: `\textcolor{orange}{[A completar — HU7/HU8 en curso]}`
- ✅ En tracking versionado: `| N1 | Cap.1 1.3 Tabla 1.1 filas 3-5 | 2-3 estudios Yungas | búsqueda | pendiente |`

---

## 22. Tablas: alineación y puntuación

**Regla:** Todos los textos de las filas de la tabla se alinean a la izquierda (no justificar) para evitar espacios estirados entre palabras. Cada oración en celdas finaliza con punto.

**LaTeX:**
- Usar `p{...}` con alineación izquierda implícita (o `>{\raggedright\arraybackslash}p{...}` si hay justificación)
- Evitar `l` centrado que estira espacios

**Ejemplos:**
- ❌ `p{2.6cm}` con texto justificado y sin punto
- ✅ `p{2.6cm}` con texto alineado a la izquierda y punto final.



## 23. Progresión lógica y spoilers

**Regla:** No anticipar resultados, conclusiones ni comparaciones de desempeño en capítulos introductorios (Cap. 1 y 2). Cada capítulo debe respetar su progresión lógica: Cap. 2 presenta herramientas y datos sin adelantar hallazgos que corresponden a Cap. 4 (Ensayos y resultados) o Cap. 3 (Diseño).

**Ejemplos:**
- ❌ En Cap. 2: "La limitación muestral explica por qué Random Forest superó a PointNet++" (spoiler de Cap. 4).
- ✅ En Cap. 2: "La limitación muestral, con 38 individuos y clases con n<15, condiciona la elección de bibliotecas clásicas como referencia."
- ✅ En Cap. 4: "Random Forest superó a PointNet++ (macro-F1 0,64 vs 0,56) con validación espacial."

**Checklist:**
- [ ] Cap. 2 describe frameworks/datasets/infra sin mencionar qué modelo fue mejor
- [ ] Comparaciones de desempeño reservadas para Cap. 4
- [ ] Justificaciones basadas en características del dataset (n, desbalance), no en resultados



## 24. Nivel de detalle por capítulo (hiperparámetros y arquitectura)

**Regla:** Cap. 2 presenta frameworks, datasets e infraestructura a nivel de herramienta y versión, sin hiperparámetros ni detalles de arquitectura. Los hiperparámetros (`learning_rate`, `hidden_channels`, `dropout`, `batch_size`, `weight_decay`), la arquitectura por capas y los valores de `params.yaml` corresponden a Cap. 3 (Diseño e implementación).

**Ejemplos:**
- ❌ En Cap. 2: "PointNet++ por árbol (2048 puntos, `hidden_channels` 32 64 128 256, `LayerNorm`, `dropout` 0,7)"
- ✅ En Cap. 2: "PointNet++ por árbol (2048 puntos)"
- ✅ En Cap. 3: "PointNet++ con `hidden_channels` 32 64 128 256, `LayerNorm` y `dropout` 0,7, `learning_rate` 0,001"

**Checklist:**
- [ ] Cap. 2 menciona frameworks y versiones, no hiperparámetros
- [ ] `hidden_channels`, `learning_rate`, `dropout`, `weight_decay` solo en Cap. 3
- [ ] `params.yaml` citado en Cap. 2 como referencia, no con valores literales extensos


## Notas adicionales

- Este documento debe actualizarse si se identifican nuevos patrones o reglas durante la redacción.
- En caso de duda sobre un estilo específico, documentar la decisión tomada aquí para mantener consistencia.
- Priorizar la claridad y precisión académica sobre el estilo literario.

---

**Última actualización:** 05 de septiembre de 2026 — correcciones entrega 1 + progresión lógica e hiperparámetros Cap. 2

**Resumen de correcciones aplicadas:**
1. Gerundios → infinitivos/construcciones alternativas
2. Mayúsculas después de dos puntos → minúsculas (excepto nombres propios)
3. Roles en historias de usuario → minúsculas ("Como técnico...")
4. Prioridades → minúsculas ("Prioridad: alta")
5. Negritas en contenido → énfasis con `\emph{...}`
6. Números 1-9 en texto narrativo → escritos en letras (seis, un)
7. Decimales → formato con coma (0,70 no 0.70)
8. Siglas técnicas DTM/DSM/nDSM → en itálica con definición en primera aparición
9. Expresiones coloquiales → formales académicas
10. Fórmulas matemáticas → espaciado correcto con operadores en modo matemático
11. Control de página → `\needspace` manual antes de items problemáticos
12. Items de listas → sin cursiva en labels/títulos (solo cursiva para términos técnicos dentro del texto)
13. Captions de figuras y tablas → finalizan con punto
14. Tareas técnicas en tablas → finalizan con punto
15. Expresiones redundantes → simplificadas (evitar "el cual", "los cuales", "el mismo", "los mismos"; reemplazar por "que")
16. Siglas IA → inteligencia artificial (primera mención) y título sin sigla
17. Resumen acotado a proyecto + vínculo + herramientas
18. Formatos .las/.laz en regular, archivo literal con \texttt{}
19. "de manera" en lugar de "de forma"
20. Figuras en misma subsección, caption 2 líneas, ancho ajustado
21. Sigla (HSI) inmediata al término
22. Itálica reservada a aclarar sigla en inglés; `batch_size` literal con \texttt{}
23. Conector "En conjunto," eliminado
24. Naranja borrado para aprobar; tracking versionado en guidelines/tracking
25. Tablas a la izquierda y con punto final
26. Sin spoilers en Cap. 2
27. Hiperparámetros solo en Cap. 3, no en Cap. 2
