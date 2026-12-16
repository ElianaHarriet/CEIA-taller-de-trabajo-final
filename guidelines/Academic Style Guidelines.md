# Lineamientos de Estilo Académico para el Trabajo Final

**Documento de referencia:** Compilación de correcciones aplicadas al charter del proyecto y a V2 (PDF 33p, 19 highlights Sebastián Roldán 13/09/2026)  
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

### 3.1 Regla general: aclara sigla en inglés

**Regla:** Itálica reservada exclusivamente para (a) aclarar siglas en inglés y (b) términos técnicos en inglés no traducidos que requieren énfasis puntual. No usar para resaltar términos genéricos, marcas de herramientas sin sigla asociada ni nombres del sistema propio.

**Ejemplos correctos (aclara sigla en inglés):**
- ✅ \textit{Light Detection and Ranging} (LiDAR)
- ✅ \textit{Cross-Industry Standard Process for Data Mining} (CRISP-DM)
- ✅ \textit{e.g.}, \textit{i.e.}
- ✅ \textit{Digital Terrain Model} (DTM)
- ✅ \textit{Visible Atmospherically Resistant Index} (VARI) — aclara sigla VARI

**Primera aparición con sigla:**
- ✅ "Se generan el \textit{DTM} (\textit{Digital Terrain Model}, modelo digital del terreno) y el \textit{DSM} (\textit{Digital Surface Model}, modelo digital de superficie)"
- Apariciones posteriores: usar solo \textit{DTM}, \textit{DSM} en itálica si aclara sigla; de lo contrario, regular.

**Excepción:** Cuando el término extranjero ya está ampliamente adoptado y no requiere énfasis (evaluar caso por caso).

**Nombres botánicos (cátedra, 30/09/2026).** Van en `	extit{}` **tanto el binomio de la especie como el nombre de la familia**:

- ✅ `\textit{Schinopsis lorentzii}`, `\textit{Apocynaceae}`
- ❌ `Schinopsis lorentzii` en redonda, o `\textit{}` solo en el género
- Los **nombres comunes** no van en cursiva: *quebracho colorado santiagueño*, *palo blanco*, *cebil colorado*
- Los **códigos de especie** (SCLO, CAPA, ASQU, ANCO, HAIM) van en redonda o monoespaciada, nunca en cursiva

En este trabajo hay 5 especies y 5 familias, todas en `Chapter2.tex` (distribución de campo) y `Chapter3.tex` (mapeo taxonómico).

### 3.2 Dónde NO usar itálica (V2 19 highlights)

**Regla:** Todo \textit{...} debe justificar "aclara sigla en inglés". Si no, pasar a regular o a \texttt{} (§19).

**Ejemplos (correcciones Sebastián Roldán):**
- ❌ \textit{Baseline} — sin sigla asociada → ✅ Baseline (regular)
- ❌ \textit{DataLoader}, \textit{LayerNorm}, \textit{torch-geometric}, \textit{RandomForestClassifier}, \textit{class weight}, \textit{TreeExplainer} → no aclaran sigla → ✅ regular (y si es nombre del sistema propio, \texttt{})
- ❌ \textit{point clouds} genérico → ✅ point clouds en regular (o "nubes de puntos" en español)
- ❌ \textit{batch size} como parámetro literal → ✅ \texttt{batch\_size} (literal de `params.yaml`, ver §19.1)
- ✅ Auditoría global: buscar `\textit{` en todo el proyecto y validar uno por uno.

### 3.3 Términos técnicos en inglés: no calcar

**Regla:** Los términos técnicos que la comunidad usa en inglés **no se traducen** (V3, 19/09/2026, observación Sebastián Roldán: "los términos que son en inglés se ponen en inglés"). Traducirlos literalmente produce calcos que nadie emplea en la literatura.

**Calcos prohibidos (traducción literal → forma correcta):**
- ❌ "programador de tasa de aprendizaje" → ✅ **scheduler** de tasa de aprendizaje
- ❌ "muestreador TPE" → ✅ **sampler** TPE
- ❌ "punto de control" (de un modelo) → ✅ **checkpoint**
- ❌ "tamaño de lote" como parámetro → ✅ **batch size** / `batch_size`
- ❌ "regularizador" → ✅ **regularizador** solo si es el concepto; si es la técnica, **regularization**
- ❌ "frenado temprano" / "parada temprana" → ✅ **early stopping**
- ❌ "particionado espacial" / "reparto espacial" → ✅ **spatial split**
- ❌ "validación cruzada espacial" → ✅ **spatial cross-validation**

**Listas de referencia:**
- **Con traducción asentada (usar español):** tasa de aprendizaje (*learning rate*), época (*epoch*), optimizador, sobreajuste (*overfitting*).
- **Sin traducción (usar inglés):** hold-out, k-fold, dropout, batch size, max-pooling, scheduler, sampler, checkpoint, weight decay, early stopping, spatial split, spatial cross-validation.

**Regla práctica:** si el término aparece en la documentación oficial de la librería (PyTorch, Optuna, scikit-learn) en inglés y la traducción literal suena ajena al campo, se deja en inglés y se explica en español la primera vez si aporta claridad.

### 3.4 Items de listas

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
Solo para términos técnicos en inglés que aclaran sigla dentro del texto del item:
- ✅ `\item Validación: se utilizará hold-out por bloques o k-fold espacial.` (hold-out/k-fold son siglas consagradas con guion en inglés)
- ❌ `\item El modelo incluirá \textit{feature importance} y análisis de errores.` → ✅ regular salvo que aclare sigla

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
**Regla:** Usar coma para separador decimal en español académico (actualizado 19/09/2026 a pedido de Sebastián Roldán V3, revierte punto del 16/09). El punto como separador decimal queda deshabilitado en texto narrativo, captions y tablas.

**Ejemplos:**
- ❌ "macro-F1 ≥ 0.70"
- ✅ "macro-F1 ≥ 0,70"
- ❌ "umbral de 0.50"
- ✅ "umbral de 0,50"
- ❌ "5.0 puntos/m2" en texto/caption → ✅ "5,0 puntos/m2"
- ❌ "Fig. 2.2: media 5.0" → ✅ "media 5,0"
- ❌ "2.0 m" → ✅ "2,0 m" ; "0.5 m" → "0,5 m" ; "60.0 %" → "60,0 %"

**Excepciones (mantienen punto, ya coincidentes con regla general):**
- Versiones de formato técnico: LAS 1.2/1.4
- Números de leyes y normativas: Ley 25.326
- Comandos y parámetros LaTeX: width=0.6, vspace{0.5em}
- Literales de código/`params.yaml`: \texttt{learning\_rate: 0.001}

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
**Regla:** Usar "con base en" (forma académica correcta). En el resumen, preferir la fórmula institucional acordada "En el contexto de la Carrera..." (V2 P3) en lugar de "Con base en la Carrera..." cuando se referencia el marco académico.

**Ejemplos:**
- ❌ "en base a los datos disponibles"
- ✅ "con base en los datos disponibles"
- ❌ "Con base en la Carrera de Especialización..." (resumen) → ✅ "En el contexto de la Carrera de Especialización en Inteligencia Artificial de la FIUBA, se desarrolló..."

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
**Regla:** Evitar que títulos importantes queden solos al final de una página. Evitar también últimas líneas muy cortas (1-2 palabras) al final de párrafo/página ("evitar últimas líneas tan cortas", V2 P25).

**Solución aplicada:**
```latex
% En el preámbulo:
\usepackage{needspace}
\widowpenalty=10000
\clubpenalty=10000
\raggedbottom % si la clase lo permite

% Antes de títulos importantes en el contenido:
\needspace{3\baselineskip}
\emph{Riesgos identificados:}

% Antes de figura/tabla que corta párrafo:
\needspace{8\baselineskip}
\begin{table}[htbp] ... \end{table}
```

**Cuándo aplicar `\needspace`:**
- Antes de subtítulos importantes dentro de secciones largas
- Especialmente antes de listas que siguen a un subtítulo
- En transiciones críticas del documento
- Antes de items en listas que quedan huérfanos al final de página
- **Antes de figuras/tablas** para que no corten un párrafo por la mitad (V2 P26 "la tabla no debe cortar un párrafo")
- Cuando un párrafo termina con una línea de 1-2 palabras → reescribir párrafo o ajustar con `\looseness`/`\enlargethispage`

**Importante:** La configuración global con `enumitem` (`\setlist{before=\needspace{...}}`) no funciona confiablemente para items internos de listas. Es mejor agregar `\needspace{4\baselineskip}` manualmente antes de cada item problemático.

---

## 8. Redacción académica general

### Objetividad y precisión
- Usar lenguaje preciso y técnico cuando corresponda
- Evitar ambigüedades
- Definir términos técnicos la primera vez que se usan

### Párrafos
- Mantener párrafos de longitud razonable: **hasta 10 líneas**; ideal 4-6. Párrafo muy largo → separar en dos con ideas distintas (V2 P23 "párrafo muy largo: separar" sobre "Las clases se definen...").
- Un párrafo = una idea principal
- Usar conectores lógicos entre párrafos
- Evitar párrafos de una sola oración aislada entre tablas/figuras

### Comas y puntuación
- Revisar comas faltantes en enumeraciones con "y" cuando la cláusula previa es larga: `profundo y` → `profundo, y` si corresponde a pausa (V2 P3 "coma" sobre "profundo y").
- Usar coma decimal (ver §4), no punto.
- Evitar oraciones de >30 palabras sin pausa.

### Voz activa vs pasiva
- Preferir voz activa cuando sea posible
- Voz pasiva aceptable en contextos técnicos específicos

---

## 9. Consistencia terminológica

### Términos clave del proyecto
Mantener consistencia en el uso de:
- **LiDAR** (no Lidar, ni LIDAR en algunos casos y LiDAR en otros)
- **INTA Yuto** (completo cuando se menciona por primera vez en una sección)
- **pipeline** (regular; decidir y mantener consistencia; no itálica salvo sigla)
- **nubes de puntos** (no "nube de punto")
- **árboles de gran porte** (término acordado con INTA)

### Prefijos sin guión (V2 P3)
**Regla:** Prefijos como `intra-`, `inter-`, `multi-`, `sub-` van soldados sin guión según RAE, salvo que la base comience con mayúscula o sea sigla/número.

**Ejemplos:**
- ❌ "validación espacial intra-sitio" → ✅ "validación espacial intrasitio"
- ❌ "intra-específico" → ✅ "intraespecífico"
- ✅ "interinstitucional", "multitemporal", "subdominante"
- Excepción: "intra-INTA" (base mayúscula, raro) → mantener guión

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

**Regla: el nombre en el texto debe coincidir con el nivel del destino.** Si el `\label` está en un `\subsection`, se escribe `subsección~\ref{...}`; `sección~\ref{...}` solo cuando el destino es un `\section`.

**Ejemplos:**
- ❌ "en la sección~\ref{subsec:infraestructura}" (3.3.5 es `\subsection`)
- ✅ "en la subsección~\ref{subsec:infraestructura}"

**Verificación (debe dar 0 resultados):**
```bash
grep -rnE '(^|[^a-záéíóú])sección~\\ref\{subsec:' memoria/Chapters/
```
Barrido del 19/11/2026: las 4 ocurrencias del documento apuntaban a un `\subsection` con "sección"; todas corregidas. Es un barrido **cerrado**: si vuelve a aparecer una, es una regresión.

### Captions de figuras y tablas
**Regla:** Todas las captions de figuras y tablas deben finalizar con punto. Captions de figuras: máximo dos líneas (ver §17).

**Ejemplos:**
- ❌ `\caption{WBS — HU1 a HU4}`
- ✅ `\caption{WBS — HU1 a HU4.}`
- ❌ `\caption{Diagrama en bloques del sistema propuesto}`
- ✅ `\caption{Diagrama en bloques del sistema propuesto.}`

### Citas en introducciones
**Regla (V2 P21):** No incluir referencias bibliográficas `(tabla 2.1), [1,2]` en la pequeña introducción del capítulo. Reservar citas para el cuerpo donde se desarrolla el concepto.

**Ejemplos:**
- ❌ En intro Cap.2: "Se presentan los frameworks (tabla 2.1), se detalla el origen (tabla 2.2 y figura 2.1)..." → ✅ "Se presentan los frameworks y bibliotecas, se detalla el origen y la composición del conjunto de datos, se aclara el uso de modelos preentrenados y se describe la infraestructura."
- ✅ En cuerpo 2.1: "La tabla 2.1 resume las versiones..."

### Tareas técnicas en tablas
**Regla:** Todas las tareas técnicas en tablas (WBS, planificación de sprints) deben finalizar con punto.

**Ejemplos:**
- ❌ `HU1 & Configurar estructura de carpetas y archivo de configuración (rutas, seeds) & 2\,h & Alta`
- ✅ `HU1 & Configurar estructura de carpetas y archivo de configuración (rutas, seeds). & 2\,h & Alta`

---

## 11. Checklist de revisión

Antes de considerar una sección terminada, verificar:

- [ ] No hay gerundios innecesarios
- [ ] Todas las siglas están correctamente capitalizadas
- [ ] Itálica solo para aclarar siglas en inglés (revisar todo el trabajo; Baseline, point clouds en regular)
- [ ] Monoespaciado solo para literales del sistema propio (\texttt{batch\_size}, \texttt{tree\_features.parquet}, rutas)
- [ ] Siglas técnicas definidas en primera aparición
- [ ] Items de listas sin cursiva en labels/títulos (solo cursiva para términos técnicos que aclaran sigla dentro del texto)
- [ ] Captions de figuras y tablas finalizan con punto y figura ≤2 líneas
- [ ] Tareas técnicas en tablas finalizan con punto
- [ ] Números sin separadores de miles incorrectos
- [ ] Números del 1-9 escritos en letras en texto narrativo (excepto contextos técnicos)
- [ ] Decimales con coma (0,70 no 0.70; 5,0 no 5.0) excepto en comandos LaTeX, versiones técnicas y literales de código
- [ ] "Con base en" en lugar de "en base a"; resumen con "En el contexto de la Carrera..."
- [ ] Evitar "el cual", "los cuales", "el mismo", "los mismos" (reemplazar por "que")
- [ ] Minúsculas después de dos puntos (excepto nombres propios)
- [ ] Roles y prioridades en minúsculas ("Como técnico...", "Prioridad: alta")
- [ ] Expresiones formales en lugar de coloquiales
- [ ] Títulos de sección sin numeración manual
- [ ] No se usa `\titulo` dentro del contenido del documento
- [ ] Títulos importantes tienen `\needspace` si es necesario; tablas/figuras no cortan párrafos
- [ ] Últimas líneas no quedan de 1-2 palabras; párrafos ≤10 líneas
- [ ] Prefijos sin guión (intrasitio, no intra-sitio)
- [ ] Comas revisadas: **coma antes de "y" solo en enumeraciones de tres o más elementos** (§30); sin coma entre sujeto y predicado
- [ ] Figuras/tablas en misma subsección que su referencia y cerca de ella; figuras no pegadas (párrafo entre medio)
- [ ] Terminología consistente en toda la sección
- [ ] Referencias internas usan `\ref`, no números manuales; intros de capítulo sin referencias a tablas/figuras
- [ ] Fórmulas matemáticas con espaciado correcto (usar $+$ en lugar de + para operadores)
- [ ] Sigla IA expandida la primera vez (inteligencia artificial (IA)), título sin sigla
- [ ] Resumen limitado a proyecto + vínculo empresa + herramientas carrera
- [ ] Formatos y extensiones (`.las`, `.laz`, `.shp`, `.gpkg`) siempre con `\texttt{}`, nunca en cursiva (§15)
- [ ] "de manera" en lugar de "de forma"
- [ ] **Cada figura, imagen y tabla está en la misma subsección donde se la menciona por primera vez** (§17)
- [ ] Figuras con caption de 2 líneas, ancho 0.85-0.92\textwidth (excepciones listadas en §17.2, todas con su motivo)
- [ ] Sigla entre paréntesis inmediata al término (HSI)
- [ ] Itálica solo para aclarar sigla en inglés, `batch_size` con \texttt{}
- [ ] Sin conector "En conjunto," de relleno
- [ ] Sin naranja en PDF entregado; pendientes en tracking versionado
- [ ] Tablas con texto a la izquierda; **punto solo en celdas de texto, no en celdas numéricas**; cabeceras en **frase sin `\textsc{}`**; sin "oprule" cortado y sin "-" suelto
- [ ] **Tablas con la fuente principal** (sin `\small`/`\footnotesize`/`\scriptsize`); log de LaTeX sin `Overfull \hbox` de tabla (§22)
- [ ] Cap. 2 solo fuentes originales; preparación de datos (segmentación, emparejamiento, etiquetado) en Cap. 3
- [ ] Cap. 2 sin hiperparámetros (reservados para Cap. 3)
- [ ] Sin baches: ningún pie de página con banda blanca grande; si lo hay, se cierra con la vía de §17.3
- [ ] "subsección~\ref{...}" cuando el destino es un `\subsection`; nunca "sección~\ref{subsec:...}" (§10)
- [ ] Sin spoilers de resultados en Cap. 2 (comparaciones reservadas para Cap. 4)

---

## 12. Negritas (nueva regla)

**Regla:** Evitar el uso de negrita en el contenido. Solo se admite negrita en los títulos de sección/subsección definidos por LaTeX.

**Cómo reemplazar:**
- Usar `\emph{...}` para énfasis puntual.
- Si funciona como subtítulo dentro del texto y se desea más jerarquía, preferir `\subsection*{...}` o `\subsubsection*{...}` (sin numeración), o `\emph{...}` si no se quiere crear un título.
- En tablas, la negrita se admite **únicamente en la fila de cabecera** (30/09/2026), no en el cuerpo de las celdas. Cabeceras: usar `booktabs` con `\toprule`/`\midrule`/`\bottomrule` y cada celda de cabecera dentro de `\textbf{...}`, en frase (mayúscula solo en la inicial). No usar `\textsc{}`: Palatino no tiene versalitas reales y LaTeX las simula escalando la fuente al 80%, con lo que las cabeceras parecían otra tipografía. No dejar `\oprule extbf-` cortado (V2 P21 "corregir" y P23/P26 "arreglar").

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

**Criterio de qué siglas expandir (30/09/2026).** La regla de "primera vez" no aplica a todas por igual. Expandir por consenso produce ruido (nadie escribe "Unidad de Procesamiento de Gráficos"), y omitir por pereza deja siglas de proyecto sin explicar. Distinguir tres casos:

| Categoría | Qué hacer | Ejemplos |
|---|---|---|
| **Herramienta o concepto propio del proyecto** | Expandir siempre en la primera mención | DVC (*Data Version Control*), DTM/DSM (*Digital Terrain Model*/*Digital Surface Model*), TIN (*Triangulated Irregular Network*), NMS (supresión de no máximos), SHAP (*SHapley Additive exPlanations*), macro-F1 |
| **Sigla consagrada en el campo, de uso diario** | **No** expandir; se reconoce por la disciplina | GPU, CPU, EPSG, LAS, POSGAR, SIG, RGB |
| **Sigla de Peak/estado (*status*) o título de figura** | No expandir | `EN CURSO`, `COMPLETO` |

**Dónde expandir cuando la primera mención cae en una tabla.** Si una sigla aparece primero dentro de una tabla (por ejemplo, los parámetros de una etapa), el `caption` no alcanza: hay que expandir **en la celda** de esa tabla, porque el lector la ve antes que la prosa. En el Cap. 3, DTM, DSM, TIN y NMS se expandieron dentro de la Tabla 3.1 por esa razón.

**Formato de la expansión:** el nombre en inglés va en `\textit{}` (§3.1), no en versalitas ni en negrita, porque lo que se aclara es el término en inglés del que viene la sigla.

---

## 14. Estructura del resumen

**Regla:** El resumen debe limitarse a: qué es el proyecto, si está ligado a una empresa/institución y qué herramientas de la carrera se utilizaron. Todos los detalles van en el cuerpo del trabajo.

**Checklist resumen:**
- [ ] Qué es el proyecto (1 párrafo)
- [ ] Vínculo con empresa/institución (1 frase, ej. INTA Yuto + LSE FIUBA)
- [ ] Herramientas de la carrera aplicadas (1 párrafo, ej. procesamiento de nubes, ML/DL, validación)
- [ ] No incluir detalles de figuras, métricas finas ni metodología extensa
- [ ] Fórmula acordada: "En el contexto de la Carrera de Especialización en Inteligencia Artificial de la FIUBA, se desarrolló..." (no "Con base en la Carrera...") — V2 P3
- [ ] Prefijos sin guión: "validación espacial intrasitio" (no "intra-sitio") — V2 P3

---

## 15. Formatos de archivo

**Regla (corregida, María Carina Roldán 30/09/2026):** las extensiones de archivo van **siempre con `\texttt{}`**, se mencionen como formato genérico o como nombre literal. La cursiva queda reservada para aclarar sigla (§3.1).

**Ejemplos:**
- ✅ formato \texttt{.las}/\texttt{.laz} (LAS/LAZ)
- ✅ formato \texttt{.shp}, \texttt{.gpkg}, \texttt{.csv}, \texttt{.parquet}
- ✅ 2442 archivos \texttt{.laz} en formato punto 7 versión 1.4
- ❌ "formato .las" en regular
- ❌ \textit{.las} (cursiva sobre un formato)

**Qué cambió y por qué.** La versión anterior de esta regla, heredada de la corrección anterior, decía lo contrario: "los formatos se escriben con tipografía normal, sin `\texttt{}`... mención del formato como concepto → regular". La nueva correctora marcó **cinco menciones** de `.las`, `.laz` y `.shp` con la indicación uniforme "aplicar `\texttt{}`", sin excepciones ni distinciones. Cinco marcas concordantes y sin una sola excepción es criterio, no descuido, así que la regla se invierte.

**Alcance de la inversión:** aplica a la extensión con punto (`.las`, `.laz`, `.shp`, `.gpkg`, `.csv`, `.parquet`). No aplica a las versiones de esos formatos dentro de la prosa ni a nombres de archivo concretos, que ya usaban `\texttt{}` antes.

---

## 16. Expresiones "de forma" vs "de manera"

**Regla:** Preferir "de manera" a "de forma" para construcciones adverbiales.

**Ejemplos:**
- ❌ "segmentar árboles individuales de forma automatizada"
- ✅ "segmentar árboles individuales de manera automatizada"
- ❌ "procesar de forma escalable"
- ✅ "procesar de manera escalable"

---

## 17. Figuras: tamaño, ubicación y proximidad

**Regla (crítica):** Toda figura, imagen y tabla debe estar **en la misma subsección donde se la menciona por primera vez**. Aplica igual a figuras, tablas e imágenes. Una mención anticipada en otra subsección es una violación, aunque la referencia "correcta" exista después (V2 P17 + regla de Sebastián "ya pedido", 19/09/2026).

**Verificación automática:** `python3 guidelines/scripts/check_subseccion.py memoria/Chapters/Chapter*.tex` (incluido en `validate_all.sh`). Compara, para cada `\label`, la subsección de su primer `\ref` con la subsección donde está el objeto, y reporta las diferencias.

**Verificación en el PDF renderizado (obligatoria):** la comprobación anterior mira el **fuente**, y el fuente miente. Un flotante `[htbp]` puede estar en la subsección correcta en el `.tex` y renderizarse en la siguiente. Hay que verificar además sobre el PDF: `python3 guidelines/scripts/check_rendered.py`, que compara la posición real (página + coordenada *y*) de cada pie de figura y cabecera de tabla contra el último título que la precede. Esta verificación detectó dos escapes que el chequeo de fuente daba por buenos (Fig. 3.1 y Fig. 3.8 en el Cap. 3).

Al medir sobre el PDF hay que descartar dos fuentes de falso positivo: los **encabezados de página** (el título de sección se repite arriba de cada hoja) y las **páginas de índice** (el índice también lista los títulos).

**Solución estructural: `\FloatBarrier` (no pinning manual).** Fijar un flotante con `[H]` es un juego perdido: cada vez que cambia la paginación —y cambia con cada corrección de tamaño de tabla, de caption o de párrafo— los flotantes libres vuelven a escapar. La solución es impedir que crucen el límite de subsección:

```latex
% En el preámbulo:
\usepackage{placeins}

% Antes de cada \subsection:
\FloatBarrier
\subsection{...}
```

Con `\FloatBarrier` antes de las 17 subsecciones del Cap. 3, las 14 figuras y tablas del capítulo (9 figuras y 5 tablas) quedaron en su subsección y se mantuvo el número de páginas. `check_subseccion.py` sigue siendo útil como primera pasada barata, pero no sustituye a `check_rendered.py`.

### 17.2 Corrección 2026-10-01: el hueco de página era el flotante, no la figura

La afirmación de arriba —que pinning manual es "un juego perdido"— **no se sostiene al medirlo**. El diagnóstico anterior atribuyó los huecos a figuras "más altas que el espacio restante", y de ahí la conclusión de que había que encogirlas. Eso estaba equivocado.

**Un flotante `[htbp]` no se coloca en línea.** LaTeX difiere la decisión de ubicación hasta el cierre de página, así que el objeto se va a la página siguiente **aunque quede espacio suficiente en la actual**. Medido: la Fig. 3.5 ocupa 283pt y la página tenía 326pt libres después de su párrafo de referencia; nunca se le ofreció ese espacio.

**Qué se hizo (Cap. 3):** `Fig. 3.5` (`fig:arquitectura`) y `Tabla 3.5` (`tab:ejemplo_predicciones`) de `[htbp]` a `[H]`, **conservando el `\FloatBarrier`** de las 17 subsecciones. Resultado medido:

| | antes | después |
|---|---|---|
| Páginas | 45 | **43** |
| Huecos >90pt en Cap. 3 | 4 (888pt) | **2 (513pt)** |

Los dos huecos que quedan son p28 (102pt, Fig. 3.2) y p39 (411pt), que es el cierre normal del capítulo. **No se cortó ningún párrafo** y los 21 objetos siguen en su subsección (`check_rendered.py` OK).

**Regla: antes de encoger una figura para tapar un hueco, comprobar el especificador de flotación.** Convertir en `[H]` todo sin medir es contraproducente: hacerlo a los 7 flotantes del Cap. 3 subió el total de huecos de 888pt a 991pt. La conversión es quirúrgica, objeto por objeto y midiendo.

**Corregido 2026-10-20: `[H]` tampoco es la respuesta general.** La frase "fijar un flotante con `[H]` es un juego perdido" que encabezaba este apartado era una generalización excesiva. `[H]` garantiza el orden, pero no llena la página: si el objeto no entra en el espacio restante, LaTeX corta la página y **el hueco queda igual**. Peor: si el objeto es grande y el texto posterior se agota antes de la página siguiente, `[H]` produce una **página de flotante sola**, con la tabla centrada entre dos bandas blancas — el peor de los dos mundos y exactamente lo que la cátedra marcó en la V6 ("poner la tabla en la parte superior de la página").

**La técnica que sí funciona: `[!t]`.** Un flotante con `[!t]` se coloca **arriba de una página** y el texto que lo sigue en el fuente fluye **debajo** en esa misma página. Es la receta que la propia cátedra pidió en la V6 para la Tabla 2.1: *"subir esta tabla y, de la página siguiente, traer la sección 2.2 acá, abajo de la tabla"*. Convierte una banda blanca al pie en una página llena.

Medido en esta ronda (V7 → V8):

| | `[H]` | `[!t]` |
|---|---|---|
| Tabla 3.3 (`tab:pointnet`) | hueco de 148pt al pie de la pág. 20 | hueco eliminado, el texto fluye |
| Tabla 4.7 (`tab:especie-confusion`) | hueco de 125pt al pie de la pág. 35 | hueco eliminado |
| Tabla 4.12 (`tab:etapas`) | hueco de 191pt al pie de la pág. 42 | hueco eliminado |
| Páginas del Cap. 3 | 17 | 17 |

**Cuándo usar cada uno:**

| Necesidad | Especificador |
|---|---|
| El objeto tiene que quedar pegado a su párrafo de referencia | `[H]` |
| El objeto es alto y deja una banda blanca al pie | `[!t]` (el texto posterior llena la página) |
| El objeto debe ir al principio de una página y el texto anterior llena la anterior | `[!t]` |

**Y el riesgo que hay que medir:** con `[!t]` el objeto puede desplazarse de subsección. `check_rendered.py` y `check_subseccion.py` lo detectan (la Tabla 3.6 se salió de §3.4.3 a §3.4.2 con `[!t]` y hubo que volver a `[H]`). **Por eso `[!t]` no es un reemplazo de `[H]`: es una herramienta para el caso concreto "objeto alto + banda blanca al pie", y se aplica objeto por objeto, midiendo.**

**Excepción a la banda de ancho 0,85–0,92.** Hay figuras fuera de la banda a propósito. Todas están listadas acá con su motivo, para que la banda no se lea como una regla universal que el propio documento incumple:

| Figura | Ancho | Motivo |
|---|---|---|
| `fig1_1_CHM_real` (Cap. 1) | 0,60 | figura alta; a 0,70 empujaba la Fig. 1.2 fuera de la página (ronda del commit `3493515`) |
| `diagBloques` (Cap. 1) | 0,66 | se subió de 0,62 para que la Fig. 1.2 entrara en la página sin cortar párrafos |
| `fig2_2_densidad` (Cap. 2) | 0,75 | el histograma se lee por las barras; el ancho mayor empuja la figura fuera del ancho de página junto al texto |
| `fig3_1_pipeline_datos` (Cap. 3) | 0,66 | diagrama de dos columnas: llevarlo a la banda ensancha el lienzo y achica la letra de todas las cajas |
| `fig3_3_distribucion_antes_despues` (Cap. 3) | 1,00 | lienzo de 11 × 4,8 in con dos paneles; ya a ancho completo los rótulos de 9 pt quedan en ~4,4 pt, y a 0,88 bajarían a ~3,9 pt |
| `fig3_4_arquitectura` (Cap. 3) | 1,00 | regenerada con proporción 11 × 4,8; a 0,92 dejaba blancos al pie |
| `fig3_5_entrenamiento` (Cap. 3) | 0,72 | es vector (Graphviz) y su jerarquía se lee con el tamaño actual; ensancharla la descentra respecto de la 3.7 |
| `fig3_6_sistema` (Cap. 3) | 0,65 | figura de referencia de estilo: no se modifica sin acuerdo |

**Esta tabla se verificó contra los `\includegraphics` vigentes al 14/11/2026 (V12).** Las cifras anteriores (0,62 / 0,60 / 0,70) quedaron desactualizadas al reajustar `diagBloques`, `fig3_1_pipeline_datos` y `fig1_1_CHM_real`, y faltaban las dos figuras insertadas a ancho completo. Si se cambia un ancho, actualizar esta tabla en el mismo commit: una lista de excepciones que no coincide con el PDF es peor que no tenerla.

**El criterio es el que la cátedra aplicó el 15/10/2026:** *"agrandar un poco la figura o la fuente, porque no se alcanza a leer"*, sobre la Fig. 4.3. La causa no era el ancho sino el **lienzo**: las figuras de matplotlib se generaban con `figsize=(6, ...)` a 180 dpi y se insertaban al 0,62 del ancho de texto, con lo que la letra final quedaba en ~5 pt. Las Figs. 4.2 y 4.3 tienen el mismo defecto y el mismo origen.

**Lo que se hizo:** se subió el ancho de inserción de la Fig. 4.3 (0,62 → 0,88) y de la Fig. 4.2 (0,60 → 0,88), sin tocar el `.png`. La letra final pasó de ~5,0 pt a ~7,3 pt. **El artefacto y su generador siguen en sincronía**: el `.png` no se editó, y `fig4_error_figures.py` conserva el mismo `figsize` y los mismos tamaños de fuente, así que una regeneración produce la misma figura.

> **Por qué no se regeneró la figura.** El generador lee `data/06_reporting/error_analysis/error_report.json` del pipeline, que no está en el repositorio. Reconstruir el gráfico desde el texto de la tesis sería repetir exactamente el error que la guía registra en §32: un artefacto armado desde la descripción en lugar del dato de origen. Con los datos a mano, la corrección mayor —angostar el lienzo de 6 pulgadas a 4,2 y subir la fuente a 10,5, con la misma letra final pero sin ocupar más página— es la vía correcta; queda registrada como pendiente en el tracking.

**No "normalizar" estos anchos sin releer este apartado.** Subirlos a la banda reabre los huecos de ~350pt.

**Cómo se corrige:** mover el objeto a la subsección de su mención, o quitar la mención anticipada (no las dos). Las introducciones de capítulo o sección **no** referencian figuras ni tablas (§29): la referencia va en la subsección donde el objeto reside.

**La figura debe ir además** cerca de su referencia (mismo párrafo o el inmediatamente anterior). La referencia textual (\ref) debe estar **cerca** de la figura (mismo párrafo o párrafo inmediatamente anterior), no a páginas de distancia (V2 P23/P24 "acercar más", "traer la referencia un poco más cerca"). No dejar dos figuras pegadas sin texto entre medio; incluir un párrafo de referencia entre ellas (V2 P24).

**Recomendación:**
- Usar `width=0.85\textwidth` a `0.92\textwidth` para CHM/dosel (no `0.65` angosto)
- Caption de figuras: máximo dos líneas, sin repetir metodología extensa (ej. "CHM con copas derivado de nube preliminar Taller UNJu (4,2 GB).") — V2 P24 "achicar a dos líneas"
- Colocar figura inmediatamente después de su párrafo de referencia: texto → \ref → figura, no figura → texto
- Si hay dos figuras (2.1 y 2.2): estructura obligatoria → párrafo intro 2.2 → referencia a Fig 2.1 → Fig 2.1 → párrafo que separa → referencia a Fig 2.2 → Fig 2.2 (no Fig 2.1 + Fig 2.2 contiguas)
- Verificar con `\ref{}` previo y compilación que no quede huérfana ni en subsección distinta (1.1 vs 1.2)

**Ejemplo correcto (V2 P24):**
```latex
Como se observa en la figura~\ref{fig:distribucion}, el desbalance motiva la agrupación en grupo ecológico.

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.88\textwidth]{Figures/fig2_1_distribucion.png}
  \caption{Distribución por especie y por grupo ecológico (38 individuos).}
  \label{fig:distribucion}
\end{figure}

La figura~\ref{fig:densidad} muestra la distribución de densidad por tile (media 5,0 puntos/m2).

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.88\textwidth]{Figures/fig2_2_densidad.png}
  \caption{Distribución de densidad de puntos por tile (54 tiles, media 5,0 puntos/m2).}
  \label{fig:densidad}
\end{figure}
```

---

### 17.3 Baches: política de cero espacios muertos (ronda del 19/11/2026)

**Regla (crítica):** **No pueden quedar baches en el documento.** Un bache es una banda blanca entre el final del contenido y el margen inferior de la página. Se corrige siempre, sin excepción. Medición sobre el PDF: el margen inferior mediano del documento es 94 pt; cualquier banda claramente mayor es un bache (las anotaciones de esa ronda llegaron a 126, 166 y 353 pt).

**Cómo se cierra un bache, en este orden:**

1. **Adelantar la referencia en el texto** (opción 2 de `guidelines/Guía para evitar espacios muertos.pdf`): reescribir para introducir el objeto antes de forma natural y que el contenido siguiente fluya por debajo. Es la única vía que cierra el bache sin chocar con la regla "la tabla se menciona antes de presentarla" (§5) ni con la de mención en la misma subsección (§17).
2. Si no se puede reescribir, **cambiar el especificador objeto por objeto y midiendo** (§17.2): `[!t]` cuando el objeto es alto y deja banda al pie; `[H]` solo si tiene que quedar pegado a su párrafo de referencia.

**Prohibido a ciegas:** convertir en bloque `[!t]`/`[H]` todas las tablas de una zona para "tapar" los huecos, o colocar una tabla **por encima** del párrafo que la menciona. El commit `366ebdd` (20/10/2026) revirtió a `[H]` tres tablas justamente porque con flotante diferido se perdía la leyenda antes del párrafo y el número de tabla correcto; ese requisito de la cátedra sigue vigente y tiene prioridad sobre el atajo de paginación.

**Cada corrección desplaza todo lo que viene después** (§10 de la guía de espacios muertos): tras *cada* cambio que pueda mover la paginación —no al final de la ronda— recompilar y recorrer el PDF completo página por página. Checklist en `guidelines/scripts/pdftotext/guia_espacios_muertos.txt` (derivado de la guía en PDF, no versionado; regenerarlo con `pdftotext`).

**Páginas en blanco aceptadas:** las páginas sin contenido que separan capítulos salen de `\cleardoublepage` (`MastersDoctoralThesis.cls:257`, convención "capítulo en página impar") y **no** se corrigen. No confundirlas con un bache.

---

## 18. Paréntesis de siglas

**Regla:** La sigla entre paréntesis debe ir inmediatamente después del término que abrevia, antes de cualquier modificador.

**Ejemplos:**
- ❌ "índice Visible Atmospherically Resistant Index en borde rojo (HSI)"
- ✅ "índice Visible Atmospherically Resistant Index (HSI) en borde rojo"

---

## 19. Monoespaciado y literales del sistema propio

### 19.1 Cuándo usar \texttt{} (literales copiables)

**Regla:** `\texttt{}` reservado **exclusivamente** para literales del sistema propio: nombres de funciones, clases, rutas, archivos concretos y parámetros de `params.yaml`/`pyproject.toml`. Debe ser un literal copiable y ejecutable.

**Ejemplos:**
- ✅ \texttt{batch\_size}, \texttt{hidden\_channels}, \texttt{learning\_rate}, \texttt{dropout}, \texttt{random\_state} — parámetros de `params.yaml`
- ✅ \texttt{tree\_features.parquet}, \texttt{steps/09\_pointnet/train.py}, \texttt{config/taxonomy.yaml} — rutas/archivos concretos
- ✅ \texttt{RandomForestClassifier} solo si se referencia como clase literal del código; no como mención genérica de la librería (ver §19.2)

### 19.2 Cuándo NO usar \texttt{} (conceptos genéricos)

**Regla:** Palabras genéricas en inglés, formatos genéricos y menciones de librerías como concepto van en regular (no \texttt{} ni \textit{}), salvo que aclaren sigla (§3.1).

**Ejemplos:**
- ❌ \texttt{batch size} o \textit{batch size} genérico → ✅ \texttt{batch\_size} si es el parámetro literal, o "tamaño de lote" / batch size en regular si es concepto
- ✅ `.las`/`.laz`/`.shp` con `\texttt{}` **también** cuando se mencionan como formato genérico (regla revisada, ver §15); nunca en cursiva
- ❌ \textit{.las} (cursiva sobre una extensión)
- ❌ \textit{DataLoader}, \textit{LayerNorm}, \textit{torch-geometric}, \textit{RandomForestClassifier} en itálica → ✅ regular; usar \texttt{} solo si es literal de código invocado, no como mención genérica de librería
- ❌ \textit{point clouds} genérico → ✅ point clouds en regular

### 19.3 Auditoría

- Revisar todo el trabajo: cada \texttt{} debe corresponder a un literal copiable del repo; cada \textit{} debe aclarar sigla en inglés (§3.1). V2 P22: Sebastián marcó todo el párrafo de frameworks para revisar ambos.

---

## 20. Conectores y muletillas

**Regla:** Evitar conectores de relleno como "En conjunto," al inicio de párrafo si no aporta transición lógica. Evitar frases redundantes tipo "Todo lo propio del pipeline se detalla en el capítulo 3." en introducciones (V2 P21 "no es necesario") — si la estructura de capítulos ya se anunció en el párrafo previo, no repetir.

**Ejemplos:**
- ❌ "En conjunto, los enfoques clásicos muestran..."
- ✅ "Los enfoques clásicos muestran..." o "En síntesis, los enfoques..."
- ❌ Intro Cap.2: "Se presentan... (tabla 2.1)... Todo lo propio del pipeline se detalla en el capítulo 3." → ✅ "Se presentan los frameworks y bibliotecas, se detalla el origen del conjunto de datos, se aclara el uso de modelos preentrenados y se describe la infraestructura." (sin referencias a tablas ni frase redundante)

---

## 21. Aclaraciones en naranja y tracking interno

**Regla:** Para aprobar el capítulo, borrar todas las aclaraciones en naranja del PDF entregado. Si es necesario dejar constancia de pendientes, crear un documento interno de tracking versionado en `guidelines/tracking/` y reemplazar las marcas naranjas por texto definitivo o por omisión.

**Documento de tracking:** `guidelines/tracking/Cap1_naranjas.md` (versionado) con tabla: ID | Ubicación (Cap./Sección) | Pendiente | Fuente | Estado.

**Ejemplo:**
- ❌ En PDF: `\textcolor{orange}{[A completar — HU7/HU8 en curso]}`
- ✅ En tracking versionado: `| N1 | Cap.1 1.3 Tabla 1.1 filas 3-5 | 2-3 estudios Yungas | búsqueda | pendiente |`

---

## 22. Tablas: alineación, tamaño de fuente y puntuación

**Regla:** Todos los textos de las filas de la tabla se alinean a la izquierda (no justificar) para evitar espacios estirados entre palabras.

**Regla de punto final (corrección María Carina Roldán, 30/09/2026):** el punto final va en las celdas cuyo contenido es **texto** (una oración o una frase). **No** va en las celdas cuyo contenido es un **valor numérico**.

- ✅ celda de texto: `54 tiles, balance entre memoria y solape para deduplicación.`
- ❌ celda numérica: `0,86.` → ✅ `0,86`
- ❌ celda numérica: `n_estimators 100, max_depth 10, class_weight balanced.` → quitar el punto: no es una oración completa

La redacción anterior ("cada oración en celdas finaliza con punto") era demasiado absoluta y llevaba a poner punto en celdas que solo contienen un número, que es exactamente lo que la corrector marcó en la Tabla 3.5 (columna `Prob. Subdominante`: `0,86.`, `0,50.`, `0,77.`). Criterio: si al leer la celda sola no hay una oración, no lleva punto.

**Regla de cabeceras (corrección de María Carina Roldán, 30/09/2026):** las cabeceras van **en negrita y en frase**, con mayúscula solo en la inicial, en la misma fuente y tamaño del cuerpo. **No usar `\textsc{}`.**

**Regla de líneas divisorias (corrección de María Carina Roldán, 15/10/2026, sobre la V6):** las tablas llevan **solo las tres reglas de la plantilla**: `\toprule` arriba, `\midrule` debajo de la cabecera y `\bottomrule` abajo. **Sin `\midrule` entre filas de datos.** La cátedra lo dijo sin ambigüedad: *"No poner líneas divisorias ya que la plantilla no lo contempla. Revisar el resto de las tablas."*

> **Por qué el límite es la plantilla y no la guía.** La plantilla (`Plantilla-para-memoria/Chapters/Chapter2.tex`) lo dice en su propio texto de ejemplo: *"Observar que sólo algunas filas van con líneas visibles"*, y su tabla de referencia tiene exactamente `\toprule` + `\midrule` de cabecera + `\bottomrule`, sin ninguna regla interior. La versión anterior de esta guía decía "usar `\toprule`/`\midrule`/`\bottomrule`" sin distinguir reglas estructurales de reglas que separan grupos de filas; de esa ambigüedad salieron 8 `\midrule` interiores en el Cap. 4, uno por tabla con totales o sub-bloques. La regla corregida es: **estructurales sí, interiores no.**
>
> **Consecuencia práctica:** una fila de total ("Total", "Errores") o un sub-bloque (Altura / Densidad) se distinguen por su contenido, no por una línea. Las celdas de continuación con la primera vacía ya agrupan visualmente.

- ✅ `\textbf{Modelo} & \textbf{Librería} & \textbf{Hiperparámetros base}`
- ❌ `\textsc{Modelo}` (versalitas)
- ❌ `MODELO` en caja alta manual

**Por qué (esto no es PURISMO):** el `.cls` de la tesis carga `\RequirePackage{palatino}` (`MastersDoctoralThesis.cls:205`), y Palatino **no tiene versalitas reales**. LaTeX las simula escalando la misma fuente al 80%, de modo que las cabeceras en `\textsc` se embeben como `URWPalladioL-Roma` a **8.7pt** mientras el cuerpo va a **10.9pt**. Misma familia tipográfica, distinto tamaño: el resultado se lee como una tipografía diferente y descuadró el formato de tabla respecto del resto del documento, que fue la observación de la corrector ("puede ser que sea una fuente distinta a la de la plantilla?"). Verificable con `page.get_fonts()` sobre el PDF.

**Regla de encabezado de un solo nivel (corrección de María Carina Roldán, 04/10/2026, sobre la V5).** La plantilla admite **un solo nivel de títulos** en el encabezado de una tabla. No usar `\multicolumn` ni `\cmidrule` para agrupar columnas en dos o tres niveles.

- ❌ Cabecera de dos niveles: `& \multicolumn{2}{c}{\textbf{Clase asignada}} \\` seguido de `\cmidrule(lr){2-3}`
- ✅ Cabecera de una fila: `\textbf{Clase verdadera} & \textbf{Clase asignada: Dominante} & \textbf{Clase asignada: Subdominante} \\`

Cuando el grupo tiene nombre propio y el nombre es necesario, hay dos salidas, ambas aceptadas por la catedra: **ensanchar la tabla** para que los encabezados quepan en una línea, o **dividirla en dos tablas**. La segunda es la indicada cuando cada bloque tiene encabezado repetido: una tabla para el agregado y otra para cada corte.

*Por qué importa:* el Cap. 4 tenía 14 tablas y solo 5 usaban encabezado multinivel. Grouping columnas con `\multicolumn` se hizo por comodidad al escribir, no porque la plantilla lo pidiera, y nadie lo detectó hasta la devolución.

**Nota sobre figuras:** las figuras importadas como PDF desde herramientas externas traen **Arial, Helvetica o Computer Modern** embebidos, no Palatino. Se regeneran en Palatino.

### 17.1 Regla obligatoria: versionar el código que genera las figuras

**Regla:** toda figura que se genere por código (script, `.dot` de Graphviz, notebook) debe tener **su archivo generador versionado junto a la figura**, en `memoria/Figures/`. El `.pdf` o `.png` que se incrusta es un *artefacto*: no se edita a mano.

**Por qué es obligatoria:** la corrección de María Carina Roldán (30/09/2026) pidió cambiar el separador decimal dentro de la Fig. 3.1 (`2.0m`, `0.5m`, `0.8`, `3.0`, `7.0`, `4.5 GB`) y de la Fig. 3.5 (`Dropout 0.7`, `weight_decay 0.001`). Esos valores **no están en el `.tex`**: quedan congelados dentro del PDF de la imagen, que LaTeX no puede editar. Sin el código generador la corrección era imposible y había que redibujar la figura entera a ciegas, leyendo el contenido de la imagen para reconstruirlo. Con el código, se corrigen y se regeneran.

**Protocolo del repo: Graphviz.** Las figuras del Capítulo 3 se generan con **Graphviz desde un `.dot`**, no con Python ni con matplotlib. Ya existían `fig3_5_entrenamiento.dot`, `fig3_6_sistema.dot` y `fig3_7_inferencia.dot`; se agregaron `fig3_1_pipeline_datos.dot` y `fig3_4_arquitectura.dot`.

```bash
cd memoria/Figures
dot -Tpdf fig3_1_pipeline_datos.dot -o fig3_1_pipeline_datos.pdf
dot -Tpng fig3_1_pipeline_datos.dot -o fig3_1_pipeline_datos.png
```

**`fig3_6_sistema.dot` es la figura de referencia de estilo** (no modificarla sin acuerdo): de ahí salen `fontname="Helvetica"`, `margin="0.25,0.15"`, `nodesep=0.45`, `ranksep=0.5`, `arrowsize=1.3`, `penwidth=2` y la paleta `#e6f0fb` / `#cfe3fa` / `#a9cdf5` / `#f5e6a3` / `#7fb3ef`. Las figuras nuevas copian esos parámetros. **Helvetica en las figuras es lo correcto**: el cuerpo del texto va en Palatino (`\RequirePackage{palatino}` en el `.cls`), pero las figuras tienen su propia convención y mezclar Palatino adentro las hace ver distintas.

**El tamaño del texto en el documento lo fija el ancho del lienzo, no el `fontsize`.** Como `\includegraphics` escala la figura al ancho del texto y el lienzo crece en la misma proporción que la fuente, aumentar el `fontsize` del `.dot` no agranda la letra final. La fórmula es:

```
letra_final ≈ fontsize × (fracción × textwidth) / ancho_del_lienzo
```

Para agrandar la letra hay que **angostar el lienzo**, y eso se logra partiendo etiquetas largas en más líneas o reduciendo `margin` y `nodesep`. Ejemplo real: la Fig. 3.5 pasó de 746 pt a 538 pt de lienzo partiendo `weight_decay 0,001` en dos líneas, y la letra pasó de 7,3 pt a 10,2 pt.

**Graphviz no hace boustrophedon.** Con `rank=same`, cada fila se reacomoda para minimizar cruces y el grafo se convierte en una escalera que se corre a la derecha. Medido en la Fig. 3.1:

| Disposición | Lienzo | Letra a 0,92 |
|---|---|---|
| Cadena vertical de 8 | 530×791 | 9,3 pt |
| Serpentina de 3 por fila | 1241×387 | 4,6 pt (ilegible) |
| Serpentina de 2 por fila | 970×498 | 5,9 pt (ilegible) |
| **Dos columnas de 4, filas emparejadas** | **464×498** | **12,3 pt** ← la que sirve |

La que funciona es emparejar las filas dos a dos con `rank=same`, que además elimina el triángulo de espacio muerto que dejaba la cadena vertical.

**Cómo se cumple:**
1. El `.dot` va junto a la figura, en `memoria/Figures/`, con el comando de regeneración en las primeras líneas.
2. Se versionan **el `.dot` y el `.pdf`**: el `.pdf` para que el documento compile sin depender de Graphviz, el `.dot` para que la figura se pueda corregir.
3. Al regenerar, comprobar el resultado.

**Verificación de una figura regenerada:**
```python
import pymupdf, re
d = pymupdf.open('memoria/Figures/fig3_1_pipeline_datos.pdf')
t = ' '.join(' '.join(p.get_text().split()) for p in d)
print(sorted(set(re.findall(r'(?<![\d.])\d+\.\d+(?![\d])', t))))   # debe ser []
print(d[0].rect.width, d[0].rect.height)   # para calcular la letra final
```

**Regla de tamaño de fuente en tablas (cátedra, 30/09/2026):** la fuente de la tabla debe ser **del mismo tamaño que la fuente principal** del documento. No usar `\small`, `\footnotesize`, `\scriptsize` ni `\tiny` dentro de `table`.

- ❌ `\begin{table}...\small\begin{tabular}...` → fuente menor que la del texto
- ✅ sin declaración de tamaño: la tabla hereda la fuente principal

**Cómo hacer entrar una tabla sin reducir la fuente:** agrandar la fuente aumenta el ancho necesario, así que la corrección es ajustar la *caja*, no la tipografía, en este orden:
1. **Reducir `\tabcolsep`** (padding horizontal). El default es `6pt`, que con 4 columnas suma casi 1,7 cm. `2pt`–`2.5pt` es lo que ya usan los capítulos 1 y 2. Definirlo una vez por capítulo, antes de la primera tabla: `\setlength{\tabcolsep}{2.5pt}`.
2. **Redistribuir anchos `p{...}`** que ocupen el ancho disponible sin pasarse de `\textwidth` (con la geometría de esta tesis, ~13,7 cm útiles).
3. **Recortar/redactar el texto de las celdas** como último recurso, no la fuente.

**Verificación:** el log de LaTeX debe quedar sin `Overfull \hbox` asociado a una tabla:
```bash
grep 'Overfull \hbox' memoria/memorianueva.log
```

**LaTeX:**
- Usar `p{...}` con `>{\raggedright\arraybackslash}p{...}` para alineación izquierda
- Evitar `l` centrado que estira espacios
- Cabeceras: usar `\toprule`, `\midrule`, `\bottomrule` de `booktabs`; cada celda de cabecera en `\textbf{...}`, en frase (mayúscula solo en la inicial) y con la fuente del cuerpo; **nunca `\textsc{}`**. Sin guión suelto `-` ni `oprule` cortado. Ej: `\toprule Framework & Versión & ... \\ \midrule` (V2 P21/P26 "corregir"/"arreglar" por `oprule extbf-` cortado)

**Ejemplos:**
- ❌ `p{2.6cm}` con texto justificado y sin punto
- ✅ `p{2.6cm}` con texto alineado a la izquierda y punto final.

---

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

---

## 24. Nivel de detalle por capítulo (hiperparámetros y arquitectura)

**Regla:** Cap. 2 presenta frameworks, datasets e infraestructura a nivel de herramienta y versión, sin hiperparámetros ni detalles de arquitectura. Los hiperparámetros (`learning_rate`, `hidden_channels`, `dropout`, `batch_size`, `weight_decay`), la arquitectura por capas y los valores de `params.yaml` corresponden a Cap. 3 (Diseño e implementación).

**Ejemplos:**
- ❌ En Cap. 2: "PointNet++ por árbol (2048 puntos, `hidden_channels` 32 64 128 256, `LayerNorm`, `dropout` 0.7)"
- ✅ En Cap. 2: "PointNet++ por árbol (2048 puntos)"
- ✅ En Cap. 3: "PointNet++ con `hidden_channels` por bloque SA (32, 64, 128 y 256, Tabla 3.3), `LayerNorm` y `dropout` 0.7, `learning_rate` 0.001"

**Checklist:**
- [ ] Cap. 2 menciona frameworks y versiones, no hiperparámetros
- [ ] `hidden_channels`, `learning_rate`, `dropout`, `weight_decay` solo en Cap. 3
- [ ] `params.yaml` citado en Cap. 2 como referencia, no con valores literales extensos

---

## 25. Separación por capítulos: fuente vs preparación (V2 P22 — regla crítica)

**Nota (30/09/2026):** no llamar "datos de terceros" a este conjunto. Los datos los provee el INTA Yuto en el marco de la vinculación con el LSE de la FIUBA, o sea que son datos del INTA, no propios del trabajo. La corrección de María Carina Roldán márcó esta ambigüedad: la guía decía "datos de terceros" y el documento llegó a afirmar que eran de terceros y propios en la misma oración.

**Regla:** Cap. 2 describe **únicamente** la fuente de los datos y sus características originales (origen, formato, tamaño, n, distribución por clase). **Toda operación de preparación sobre esos datos** (segmentación de árboles individuales, emparejamiento con etiquetas de campo, etiquetado, construcción de `tree_features.parquet`, agrupación en grupo ecológico, partición espacial) corresponde a **Cap. 3 (Diseño e implementación)**.

**Por qué:** Cap. 2 responde "¿qué datoshay y de dónde vienen?", Cap. 3 responde "¿qué hice con esos datos para construir el conjunto de trabajo?".

**Ejemplos:**
- ❌ En 2.2: "La distribución tras el empalme con 38 individuos es 22, nueve..." y "La partición espacial es contigua en y con tres pliegues..." → ✅ Mover a Cap. 3: "3.2 Preparación de datos: emparejamiento, etiquetado y partición"
- ✅ En 2.2: "Los datos provienen de la Estación Experimental de Cultivos Tropicales del INTA Yuto. El vuelo capturó 4,5 GB (131 M puntos) en 54 tiles, formato .las (EPSG:5346). Las etiquetas de campo comprenden 48 individuos en cinco especies (24 SCLO...)."
- ❌ En 2.2: "29 variables estructurales en tree_features.parquet y 113..." (producto derivado) → ✅ En 3.x: "A partir de la nube cruda se derivaron 29 variables..."

**Checklist:**
- [ ] 2.2 sin `tree_features.parquet`, sin `features_dictionary.yaml`, sin `config/taxonomy.yaml`, sin pliegues ni hold-out
- [ ] 2.2 sin mención a segmentación/emparejamiento/etiquetado
- [ ] Cap. 3 incluye subsección "Preparación de datos" con todo lo movido, citando los mismos productos como salidas del pipeline

---

## 26. Proximidad de la referencia textual (V2 P23-P24)

**Regla:** Cada figura o tabla debe referenciarse textualmente **cerca**: en el párrafo inmediatamente anterior (o el mismo párrafo si es corto), no a páginas de distancia. Acercar la referencia lo más posible a la tabla/figura.

**Ejemplos:**
- ❌ Texto en p.8 introduce tabla 2.2, pero tabla aparece en p.9 sin referencia cercana → ✅ Insertar párrafo de 1-2 líneas justo antes: "La tabla 2.2 resume la composición por nivel (nube cruda, etiquetas de campo)."
- ❌ "La figura 2.1 muestra..." a 15 líneas de la figura → ✅ Mover la frase a 1-2 líneas antes del `\begin{figure}`
- ✅ Técnica: si la figura se va a otra página por flujo, usar `\needspace{8\baselineskip}` antes del párrafo de referencia para mantenerlos juntos

---

## 27. Tablas: formato de cabecera y no interrupción (V2 P21/P23/P26)

**Regla integrada de tablas:**

1. **Cabecera sin cortar:** No dejar `\toprule` cortado (`oprule`), `extbf-` suelto ni celdas a medio partir entre páginas. Usar `longtable` o `supertabular` si la tabla ocupa >0,6 páginas; de lo contrario, ajustar `p{...}` y `\tabcolsep` sin romper filas. **Nunca reducir el tamaño de la fuente** (ver §22, regla de cátedra 30/09/2026).
2. **Solo las tres reglas de la plantilla:** `\toprule` arriba, `\midrule` debajo de la cabecera, `\bottomrule` abajo. **Ninguna línea divisoria entre filas de datos** (ver §22, regla de cátedra 15/10/2026).
3. **No cortar párrafo:** La tabla no debe insertarse en el medio de un párrafo. Estructura obligatoria: párrafo completo → referencia → tabla → párrafo siguiente (nuevo). No: mitad de párrafo → tabla → resto del párrafo (V2 P26 "la tabla no debe cortar un párrafo").
4. **Ajuste de altura:** Si la tabla roza el margen inferior, moverla completa a la página siguiente con `[htbp]` + `\needspace`.

**Ejemplo de corrección:**
```latex
% ❌ Mal: párrafo cortado + cabecera rota
Las clases se definen... \begin{table}[h] \begin{tabular}{l ... oprule extbf- ...}
% ✅ Bien: párrafo cerrado, referencia, tabla en página siguiente si hace falta
Las clases se definen con base en la taxonomía institucional.

La tabla 2.2 resume la composición por nivel.

\begin{table}[htbp]
  \centering
  \small
  \begin{tabular}{>{\raggedright\arraybackslash}p{2cm} ...}
    \toprule
    Nivel & Origen / formato & Tamaño & n & Clases y distribución \\
    \midrule
    ...
    \bottomrule
  \end{tabular}
  \caption{Composición del dataset por nivel.}
  \label{tab:datasets}
\end{table}
```

---

## 28. Párrafos: longitud, separación y líneas cortas (V2 P23/P25)

**Regla:**
- **Párrafo muy largo → separar** (V2 P23 sobre "Las clases se definen con base en la taxonomía..."): si un párrafo supera **10 líneas** o contiene dos ideas (definición taxonómica + distribución + justificación), dividir en dos párrafos por idea (definición vs distribución).
- **Evitar últimas líneas muy cortas / viudas** (V2 P25 "evitar últimas líneas tan cortas"): no dejar una línea final con 1-3 palabras ("3.", "etc."). Reescribir la última oración para alargarla o usar `\looseness=-1` / `\enlargethispage{1\baselineskip}` puntual sin abusar.

**Ejemplos:**
- ❌ Párrafo de 18 líneas "Las clases se definen con base en la taxonomía del archivo config/taxonomy.yaml, que mapea... La distribución de campo con 48 individuos es... lo que resulta en... como se observa en la figura 2.1. El desbalance es severo..." → ✅ Dividir:
  - P1: "Las clases se definen con base en la taxonomía del archivo \texttt{config/taxonomy.yaml}, que mapea cinco especies a dos grupos ecológicos: Dominante y Subdominante."
  - P2: "La distribución de campo es 48 individuos (24 SCLO, 14 CAPA...) y tras el empalme 38 (22, nueve...). Como se observa en la figura~\ref{fig:distribucion}, el desbalance motiva la agrupación."
- ❌ Página termina con "3." solo en última línea → ✅ Reescribir párrafo previo para que la última línea tenga ≥15 caracteres o mover figura

---

## 29. Economía textual y redundancias (V2 P21)

**Regla:** Eliminar frases innecesarias y referencias redundantes en introducciones de capítulo. Si la estructura ya se anunció en el párrafo de apertura, no repetir.

**Ejemplos:**
- ❌ Intro Cap.2: "Se presentan los frameworks y bibliotecas ... (tabla 2.1), se detalla el origen y la composición del conjunto de datos (tabla 2.2 y figura 2.1), se aclara el uso de modelos preentrenados y se describe la infraestructura ... (tabla 2.3). Todo lo propio del pipeline se detalla en el capítulo 3." → ✅ "Se presentan los frameworks y bibliotecas, se detalla el origen y la composición del conjunto de datos, se aclara el uso de modelos preentrenados y se describe la infraestructura de cómputo empleada para el desarrollo." (sin tablas citadas ni frase redundante)
- ❌ Cierre intro: "Todo lo propio del pipeline se detalla en el capítulo 3." aislado → ✅ Integrar al párrafo de apertura o eliminar si ya se explicitó

---

## 30. Puntuación fina (V2 P3)

**Regla:** Revisar comas en enumeraciones complejas y antes de "y" **cuando la cláusula enumerada tiene tres o más elementos**.

**Por qué el límite de tres:** la versión anterior de esta regla no ponía el límite y pedía coma "antes de y cuando las cláusulas son largas". Generalizada así, se dispara en construcciones que no son enumeraciones —sujeto y predicado— y la cátedra las corrigió en contra: *"sin coma"* sobre "el código, y conviene enunciarlos con precisión" y sobre "gobernanza, y esta sección las ratifica". Dos correcciones del mismo tipo, en el mismo documento.

**Ejemplos:**
- ❌ "el procesamiento de nubes de puntos, el aprendizaje automático y profundo y las técnicas de validación..." → ✅ "el procesamiento de nubes de puntos, el aprendizaje automático y profundo, y las técnicas de validación..." (tres elementos enumerados)
- ❌ "Ninguno de los dos que queda determinado por el código, y conviene enunciarlos con precisión" → ✅ "Ninguno de los dos que queda determinado por el código y conviene enunciarlos con precisión" (sujeto y predicado: **sin** coma)
- ❌ "La documentación ya establece estas condiciones en su sección de gobernanza, y esta sección las ratifica" → ✅ "...en su sección de gobernanza y esta sección las ratifica" (sujeto y predicado: **sin** coma)
- Revisar con corrector ortográfico externo (LanguageTool) cada sección antes de entregar

**Criterio para decidir:** leé la cláusula en voz alta. Si los dos elementos que unen la "y" son **pares del mismo tipo** (tres o más elementos de una enumeración), coma. Si son **sujeto y predicado** o una relación que no es una enumeración, sin coma.

---

## 31. Kit de validación automática (nuevo)

**Propósito:** Minimizar correcciones en la próxima entrega. Cada regla tiene un script en `guidelines/scripts/` que falla en CI local si hay violación.

**Uso:**
```bash
# Validar todo antes de commit
bash guidelines/scripts/validate_all.sh
# o regla por regla
python3 guidelines/scripts/check_italica.py memoria/Chapters/Chapter2.tex
```

**Mapa rápido (§ → script):**
| § | Regla | Script | Qué detecta |
|---|-------|--------|-------------|
| 3 | Itálica solo aclara sigla | `check_italica.py` | lista todo `\textit{...}` y marca sospechosos (`Baseline`, `point cloud`, `DataLoader`) |
| 9 | Prefijos sin guión | `check_prefijos.py` | `intra-sitio`, `intra-`, `inter-` con guión |
| 4 | Decimales con coma | `check_decimales.py` | `5.0` en texto (permite `LAS 1.2`, literales `0.001`) |
| 19 | Monoespaciado | `check_monoespaciado.py` | `\texttt{...}` sin `_` ni ruta, y genéricos con `\texttt{.las}` |
| 17 | Figuras pegadas/proximidad | `check_figuras.py` | `end{figure}` seguido de `begin{figure}` sin `\ref` entre medio, `\ref` lejos |
| 17, 26 | Figura o tabla citada después de aparecer | `check_orden_ref.py` | `\label` de figura o tabla cuya primera mención (`\ref`) está en una línea posterior. **También detecta las llaves desbalanceadas** de un entorno `table`/`figure`: una llave de más lo cierra antes de tiempo y el `\label` queda fuera del flotante, con lo que captura el número de la sección en vez del de la tabla |
| 17, 26 | Lo mismo, sobre el PDF renderizado | `check_orden_render.py` | leyenda que aparece antes de su primera mención. Necesita el PDF compilado |
| 25 | Cap2 vs Cap3 | `check_cap2_cap3.py` | `tree_features`, `taxonomy.yaml`, `max_distance`, `hold-out`, `pliegue` en `Chapter2.tex` |
| 27 | Tablas cabecera rota | `check_tablas.py` | `oprule`, `extbf` sin `\`, tabla que corta párrafo |
| 10/29 | Intro sin citas | `check_intro_citas.py` | `(tabla \ref` en primeros 8 líneas de cada `\chapter` |
| 7/28 | Viudas/párrafo largo | `check_parrafos.py` | párrafos >10 líneas, última línea <10 chars |
| 17 | Figura en su subsección (fuente) | `check_subseccion.py` | objeto en subsección distinta de su primer `\ref` |
| 17 | Figura en su subsección (**PDF renderizado**) | `check_rendered.py` | posición real (página + *y*) del pie de figura contra el último título que la precede; detecta escapes de `[htbp]` que el fuente no muestra |
| Todas | Auditoría genérica de reglas | `audit_chapter.py` | aplica ~20 reglas mecánicas (§1, §2, §3, §4, §5, §6, §9, §10, §12, §15, §16, §19, §20, §21, §22) y lista hallazgos con línea |
| 28 | Longitud de párrafos (líneas reales) | `parrafos_largos.py` | mide líneas renderizadas en el PDF, agrupando por salto vertical; descarta las estimaciones por caracteres, que no son confiables |
| Todas | Caracteres corruptos | `check_caracteres.py` | ideogramas CJK, hiragana, katakana o hangul en el texto versionado. **Es el primer check del flujo**: si hay caracteres corruptos, todo lo demás es ruido. Un trabajo en castellano nunca los lleva; aparecen al pegar texto de otro idioma o al truncar una palabra en una edición automática, y son fáciles de no ver en un diff porque se leen como si fueran parte de la palabra |

**Estos scripts están versionados** en `guidelines/scripts/`. Hasta el 02/10/2026 vivían en `guidelines/.tmp/`, que el patrón `.*/` del `.gitignore` excluía: un clon del repositorio no los contenía y las reglas de §31 y el flujo de §32 dependían de archivos que solo existían en la máquina donde se redactó. `validate_all.sh` se autolocaliza con `${BASH_SOURCE[0]}`, de modo que funciona desde cualquier directorio de trabajo.

**Por qué el orden de la mención se controla sobre el fuente y no sobre el PDF (20/10/2026).** La regla de la cátedra —"la tabla debe ir después de que se la menciona en el texto"— no se puede verificar buscando el número en el texto extraído del PDF. La mención de la Tabla 4.3 era *"Las tablas 4.2 y 4.3 recogen..."*: la forma plural y la lista dejan el 4.3 a medio camino de "tabla", así que ningún patrón del PDF la encuentra. Con ese punto ciego, la Tabla 4.3 y la Tabla 4.8 quedaron citadas **después** de su leyenda y pasaron inadvertidas en una auditoría completa. La única comprobación fiable es sobre el fuente: para cada `\label` de figura o tabla, la posición de su primer `\ref` tiene que ser anterior. Eso es lo que hace `check_orden_ref.py`.

**Alcance de la validación (02/10/2026).** `validate_all.sh` pasó a cubrir los cuatro capítulos del cuerpo. Antes, `check_italica`, `check_monoespaciado`, `check_decimales`, `check_tablas`, `check_figuras` y `check_parrafos` solo recibían `Chapter1.tex` y `Chapter2.tex`, y `check_subseccion` solo llegaba a `Chapter3.tex`: una violación en el Cap. 3 o en el Cap. 4 pasaba inadvertida.

`audit_chapter.py` queda **fuera del gate**: es una lista de revisión (`revisar si aclara sigla`), no un verificador binario, y varias de sus reglas están pensadas para inspección manual. Como gate dejaría el validador permanentemente en rojo, que es peor que no tenerlo. Uso por capítulo: `python3 guidelines/scripts/audit_chapter.py memoria/Chapters/ChapterN.tex`.

**Hallazgo resuelto por la catedra (04/10/2026).** Este bloque declaraba una excepción aceptada y ya no aplica. La correctora sugirió en la V5 mover las Fig. 3.7 y 3.8 a las secciones 3.4.1 y 3.4.2, sugerencia que además **elimina** el problema: cada figura queda dentro de la subsección que la discute, con su párrafo de referencia intermedio. `check_figuras.py` pasa en `Chapter3.tex` y el validador completo queda en `VALIDACIÓN OK`.

La lección es que la excepción se sostenía por una medición —insertar el párrafo costaba 2 páginas y un hueco de 218--232 pt— que era correcta pero no era el único remedio posible. Mover las figuras a subsecciones propias resuelve lo mismo sin costo de paginación, y además mejora la estructura: cada figura queda donde se discute. **Ante un hallazgo "aceptado", conviene reevaluar si la estructura del documento ofrece una salida que la medición inicial no contempló.**

**Nota sobre Overfull en tablas.** Un `Overfull \hbox` de pocos puntos dentro de una celda no se corrige partiendo el literal que la desborda. Si el literal es un parámetro real del pipeline —`hag_neighbors`, `learning_rate`— partirlo falsea el contenido. La vía correcta es `tabcolsep`: es layout puro y no altera el dato. Las tablas del Cap. 3 que no fijaban `tabcolsep` usaban el default de 6 pt; bajarlo a 2 pt resolvió los excedentes.

Ver `guidelines/scripts/README.md` para detalles de cada script y falsos positivos permitidos.

---

## Apéndice A — Mapa de 19 highlights V2 → § guideline

| # | Página | Highlight Sebastián | Ubicación tex | § guideline | Fix aplicado en guía |
|---|--------|---------------------|---------------|-------------|----------------------|
| 1 | P3 | `sin guión` → `intra-sitio` | `memorianueva.tex:82`, `Chapter1.tex:60,82,87` | §9 | Prefijos sin guión |
| 2 | P3 | `no es necesario / En el contexto de la Carrera...` | `memorianueva.tex:80` | §5, §14 | `En el contexto...` no `Con base en...` |
| 3 | P3 | `coma` → `profundo y` | `memorianueva.tex:82` | §8, §30 | `profundo, y` |
| 4 | P17 | `figura en misma subsección (1.1)` | `Chapter1.tex:22-36` float Fig 1.2 | §17 | `needspace` + `[htbp]` |
| 5 | P18 | `regular / monoespaciado reservado` → `batch_size` | `Chapter1.tex:58` | §19.1 | `\texttt{batch\_size}` literal |
| 6 | P21 | `corregir` → cabecera `oprule extbf-` | `Chapter2.tex:24` | §27 | `\toprule` + `\textsc{}` |
| 7 | P21 | `itálica reservada` → `Baseline` | `Chapter2.tex:28` | §3.2 | `Baseline` regular |
| 8 | P21 | `no incluir referencias en intro` | `Chapter2.tex:8` `(tabla 2.1)` | §10, §29 | Intro sin `(tabla \ref` |
| 9 | P21 | `no es necesario` → `Todo lo propio...` | `Chapter2.tex:8` | §29 | Eliminar frase redundante |
| 10 | P22 | `mezclan dataset terceros + preparación → Cap.3` | `Chapter2.tex:46-55,67-71` | §25 | Mover a Cap.3 |
| 11 | P22 | `itálica solo sigla / mono solo sistema` → párrafo PyTorch | `Chapter2.tex:27-43` | §3.2, §19 | Auditoría global |
| 12 | P23 | `acercar más a su referencia` | `Chapter2.tex:49` vs `57` | §26 | Ref a 1-2 líneas de tabla |
| 13 | P23 | `arreglar` → cabecera | `Chapter2.tex:64` | §27 | Cabecera sin cortar |
| 14 | P23 | `párrafo muy largo: separar` | `Chapter2.tex:55` `Las clases...` | §28 | Dividir en 2 párrafos |
| 15 | P24 | `incluir párrafo antes de fig + coma decimales` | `Chapter2.tex:76-88` figs pegadas, `5.0` | §17, §4 | Párrafo entre figs + `5,0` |
| 16 | P24 | `achicar a dos líneas / traer ref más cerca` | `Chapter2.tex:86` caption | §17 | Caption ≤2 líneas |
| 17 | P25 | `evitar últimas líneas tan cortas` | pág. 25 `3.` | §7, §28 | `\looseness` o reescribir |
| 18 | P26 | `arreglar` → cabecera | `Chapter2.tex:121` | §27 | `\toprule` |
| 19 | P26 | `la tabla no debe cortar un párrafo` | `Chapter2.tex:112-129` | §27 | Párrafo completo → ref → tabla |

---

## Apéndice B — Árbol de decisión itálica vs monoespaciado vs regular

```
¿Es literal copiable del repo (función, clase, ruta, param params.yaml)?
  ├─ Sí → \texttt{...}  (ej. \texttt{batch\_size}, \texttt{tree\_features.parquet})  §19.1
  └─ No → ¿Aclaras sigla en inglés (ej. Light Detection and Ranging (LiDAR))?
           ├─ Sí → \textit{...}  (ej. \textit{Visible Atmospherically Resistant Index} (HSI))  §3.1
           └─ No → regular (ej. Baseline, point clouds, Random Forest concepto, .las formato)  §3.2 / §15
```

Regla de oro (figuras y tablas): si dudas si va en otra subsección, **va en la subsección donde se la menciona**. Regla de oro (itálica y mono): si dudas, **regular**. Solo `\textit` si puedes nombrar la sigla; solo `\texttt` si puedes copiarlo a terminal y funciona.

---

## Apéndice C — Comandos de auditoría rápida (copiar/pegar)

```bash
# 1. Prefijos con guión (debe dar 0)
grep -rn "intra-sitio\|intra-\|inter-sitio" memoria/ || echo "OK prefijos"

# 2. Itálica sospechosa (revisar manualmente)
grep -n "\\textit" memoria/Chapters/*.tex

# 3. Monoespaciado genérico
grep -n "texttt{.las" memoria/Chapters/*.tex  # debe dar 0

# 4. Decimales con punto en texto (excluir LAS 1.2 y literales)
grep -n -E "[0-9]\.[0-9]" memoria/Chapters/Chapter2.tex | grep -v "LAS 1\." | grep -v "texttt"

# 5. Cabeceras rotas
grep -n "oprule\|extbf" memoria/Chapters/*.tex  # debe dar 0

# 6. Intro con citas
head -n 10 memoria/Chapters/Chapter2.tex | grep -n "tabla \\\\ref"

# 7. Figuras pegadas
grep -n -A1 "end{figure}" memoria/Chapters/Chapter2.tex | grep "begin{figure}"
```

Para validación completa: `bash guidelines/scripts/validate_all.sh` (ver `guidelines/scripts/README.md`).

---

## 32. Flujo pre-entrega obligatorio (para 0 correcciones)

**Objetivo:** El testeo ciego 16/19 no-corregidos demuestra que la guía sola no alcanza — hace falta flujo mecánico previo a cada commit.

**Flujo 3 pasos (5 min):**
```bash
# 1. Validar (falla si hay violación)
bash guidelines/scripts/validate_all.sh
# 2. Auto-fix mecánico donde es seguro (prefijos, decimales texto, oprule)
bash guidelines/scripts/validate_all.sh --fix   # o python3 guidelines/scripts/check_prefijos.py --fix
# 3. Re-validar + compilar
bash guidelines/scripts/validate_all.sh && cd memoria && latexmk -pdf memorianueva.tex
```

**Quick Fix Table — los 16 no-corregidos del testeo → comando:**

| # | Error | Fix manual (antes → después) | Auto-fix | Script |
|---|-------|-------------------------------|----------|--------|
| 1 | `intra-sitio` | `intra-sitio` → `intrasitio` | `sed -i 's/intra-sitio/intrasitio/g'` | `check_prefijos.py --fix` |
| 2 | `Con base en la Carrera...` | → `En el contexto de la Carrera...` | manual (1 línea abstract) | `check_resumen.py` |
| 3 | `profundo y` sin coma | `profundo y` → `profundo, y` | manual | — |
| 4-6 | `oprule`/`extbf` | `oprule` → `\toprule`, `extbf` → `\textsc` | `sed` | `check_tablas.py --fix` |
| 7 | `\textit{Baseline}` | → `Baseline` | `sed` | `check_italica.py --fix` |
| 8-9 | Intro con `(tabla \ref` + `Todo lo propio...` | borrar citas en intro, borrar frase | manual | `check_intro_citas.py` |
| 10 | `tree_features` en Cap2 | mover bloque a `Chapter3.tex:xx` (preparación) | manual (mover 8 líneas) | `check_cap2_cap3.py` |
| 11 | 37 `\textit{}` | auditoría 1:1 con árbol §3 vs §19 | `check_italica.py --fix` lista | — |
| 12 | Ref lejos | acercar `La tabla X resume...` a 2 líneas antes | manual | `check_figuras.py` |
| 13-15 | Figs pegadas | insertar párrafo `\ref` entre Fig 2.1/2.2 | manual | `check_figuras.py` |
| 16 | `5.0` texto | `5,0` (mantener `LAS 1.2`, literales `0.001`) | `sed` | `check_decimales.py --fix` |

**Estado actual tras las correcciones de la V5 (04/10/2026).** La tabla anterior documenta el testeo ciego del 16/19 y se conserva como histórico. El estado vigente del repositorio:

| Ítem | Estado |
|---|---|
| Filas 1 a 16 | Cerradas o resueltas en rondas anteriores |
| Figuras pegadas (filas 13-15) | **Resueltas sin costo**: §3.4.1 y §3.4.2 separan las Fig. 3.7 y 3.8 |
| Validación completa | `VALIDACIÓN OK`, 35 checks, cero rojos |
| Páginas | 59, 0 errores, 0 `??` |
| Overfull | 3: uno preexistente del Cap. 1 y dos de 0,6 y 4,6 pt |

**Dos hallazgos de esta ronda que conviene recordar:**

*Los Overfull de tablas no se corrigen partiendo el literal.* Ver la nota añadida en §31.

*Un artefacto con datos sintéticos puede pasar inadvertido mucho tiempo.* La Fig. 2.2 declaraba en su propio título interno que los datos eran sintéticos, mientras el caption y el texto informaban la cifra como si fuera una medición. La cifra coincidía con un umbral de la literatura, no con el predio, y difiere en un factor 54 de la real. **Al regenerar una figura o al heredar una, hay que contrastar sus cifras contra el dato de origen, no contra el texto que ya la describe** — el texto y el caption se copiaron del mismo error y por eso se validaban mutuamente.

**Idea adicional propuesta (no solo más reglas):** 
- **Pre-commit hook** `guidelines/scripts/hooks/pre-commit` que bloquea `git commit` si `validate_all.sh` falla (ver `guidelines/scripts/hooks/`).
- **Checklist imprimible** `guidelines/scripts/CHECKLIST.md` para marcar a mano antes de `git push`.
- **Modo `--fix` en 4 scripts mecánicos** para que el agente corrija solo sin tocar contenido intelectual.

---

## 33. Correcciones de la V6 y la V7 (octubre 2026)

La cátedra devolvió dos annotaciones: la V7 (64 pág., 11 resaltados) y la V6 (59 pág., 15 resaltados). Sobre la V7Hay 26 comentarios. La V7 cerraba el Cap. 3 en extensión ("El capítulo 3 quedó bien en extensión") y pedía las correcciones para el fin de semana.

**Los 26 comentarios y su estado:**

| # | Origen | Corrección | Estado |
|---|---|---|---|
| E1 | V7 p27 | "no repetir pipeline tan seguido" | la intro del cap. 3 decía "del pipeline. Se detalla el pipeline de datos...": dos veces en frases seguidas. Ahora es una sola frase |
| E2 | V7 p30 | "no es necesaria la aclaración" | se quitó "(sección~\ref{sec:pipeline})" |
| E3 | V7 p31 | "esta oración no se entiende. revisar." | reescrita: "con acuerdo con" → "de acuerdo con"; "familia es uno a uno con especie" → "cada familia corresponde a una especie" |
| E4 | V7 p32 | "faltan varias tildes: máximo, optimización, entropía" | corregidas en `fig3_4_arquitectura.dot` y regenerada (§17.1) |
| E5 | V7 p33 | "65 535," | `65535` → `65\,535` |
| E6 | V7 p34 | "evitar los espacios en blanco" | la banda al pie de la pág. 20 se eliminó con `[!t]` (§17.2) |
| E7 | V7 p36 | "minúscula" | "valores Explorados" → "valores explorados" |
| E8 | V7 p38 | "tilde" | "detalle mas adelante" → "más adelante" |
| E9 | V7 p40 | "revisar para que no quede pegado" | `\texttt{field\_disagreements.py}` desbordaba la columna y pisaba "Cruce": la 1.ª columna pasó de 4,9 a 5,2 cm |
| E10 | V7 p40 | "punto final (aplica a toda la columna)" | punto final en las 8 celdas de la columna "Propósito" de la Tabla 3.6 |
| E11 | V7 p45 | "no olvidar que hay correcciones pendientes de la versión V6" | se aplicaron los 15 comentarios de la V6 |
| E12 | V6 p22 | "no dejar espacios vacíos. subir esta tabla y traer la sección 2.2 acá" | ya cumplido en la V7: la Tabla 2.1 abre la pág. 8 y §2.2 sigue abajo |
| E13 | V6 p26 | "poner la tabla en la parte superior de la página" | la Tabla 2.3 ya no queda sola en una página centrada |
| E14 | V6 p28 | "evitar espacios en blanco" | **pendiente**: banda de 126pt al pie de la pág. 14, estructural (dos figuras de 350 y 280pt que no entran) |
| E15 | V6 p43 | "la tabla debe ir después de que se la menciona" | **estaba abierta**: la Tabla 4.3 se citaba después de su leyenda. Corregida el 20/10 |
| E16 | V6 p45 | "No poner líneas divisorias ya que la plantilla no lo contempla" | 8 `\midrule` interiores eliminados; regla nueva en §22 |
| E17 | V6 p45 | "evitar espacios en blancos" | cerrado con `[!t]` en la Tabla 4.7 |
| E18 | V6 p50 | "agrandar un poco la figura o la fuente, porque no se alcanza a leer" | Fig. 4.3 de 0,62 a 0,88; se aplicó el mismo criterio a la 4.2 (§17.2) |
| E19 | V6 p53 | "la tabla tiene que aparecer después de que se la menciona" | cerrado (20/10, auditoría) | Tabla 4.12: la mención estaba antes de la leyenda, pero el `\label` capturaba mal por una llave de más en el caption. Corregido |
| E20 | V6 p54 | "bibliotecas" | "librerías" → "bibliotecas" |
| E21 | V6 p54 | "corregir" | "operates" → "operan" (ya hecho en la V7) |
| E22 | V6 p54 | "'con las bibliotecas' o 'usando las bibliotecas'" | "a través de las bibliotecas" → "usando las bibliotecas" |
| E23 | V6 p55 | "corregir" | "co-lectados" → "recogidos" (ya hecho en la V7) |
| E24 | V6 p56 | "acá hay una fila en blanco que sobra" | era un `\` suelto al final del Cap. 4: eliminado |
| E25 | V6 p56 | "sin coma" | "el código, y" → "el código y" (§30) |
| E26 | V6 p56 | "sin coma" | "gobernanza, y" → "gobernanza y" (§30) |

**Dos comentarios de la V6 quedaron sin objeto** porque la V7 eliminó la subsección §4.4.6 "Requisitos de despliegue en el INTA" y su Tabla 4.16, que se llevaron por delante para bajar el Cap. 4 de 16 a 15 páginas. Los tres comentarios de la pág. 56 de la V6 estaban dentro de esa subsección. **La eliminación no fue pedida por la cátedra** y está planteada para decisión.

**Las tres lecciones que quedaron:**

1. **La plantilla manda.** La regla de las líneas divisorias estaba escrita de forma ambigua en la guía y salió mal; el texto de la plantilla ("sólo algunas filas van con líneas visibles") zanjaba el caso. Cuando la guía y la plantilla discrepan, gana la plantilla.
2. **La especificador de flotación es la variable de layout, no el tamaño de la figura.** Cuatro de los cinco comentarios de "espacios en blanco" se resolvieron cambiando `[H]` por `[!t]`, sin tocar ni una palabra del texto. La guía lo tenía al revés (§17.2, "[H] es un juego perdido").
3. **Una regla que la cátedra corrigió en contra se generalizó mal.** §30 pedía coma antes de "y" sin distinguir enumeración de relación, y produjo dos errores que la cátedra marcó con "sin coma". La regla ahora tiene el límite explícito y los contraejemplos.

---

## Notas adicionales

- Este documento debe actualizarse si se identifican nuevos patrones o reglas durante la redacción.
- En caso de duda sobre un estilo específico, documentar la decisión tomada aquí para mantener consistencia.
- Priorizar la claridad y precisión académica sobre el estilo literario.

---

**Última actualización:** 20 de octubre de 2026 — v3.4: se incorporate las 26 correcciones de la V6 y la V7; §22 y §27 fijan la regla de líneas divisorias (solo las tres de la plantilla); §30 acota la coma antes de "y" a las enumeraciones de tres o más elementos; §17.2 reescribe el criterio de especificador de flotante y documenta `[!t]`; §17.2 lista las ocho figuras fuera de la banda con su motivo; §8, §28 y §11 unifican el límite de párrafo en 10 líneas; §33 registra los 26 comentarios y su estado.

v3.3: 4 de octubre de 2026 — se cierra la excepción de C3 (figuras pegadas del Cap. 3, resueltas moviendo las Fig. 3.7 y 3.8 a §3.4.1 y §3.4.2); §22 incorpora la regla de encabezado de tabla de un solo nivel; nota sobre Overfull en tablas y sobre artefactos con datos sintéticos; estado de validación tras las correcciones de la V5.

v3.2: §32 flujo pre-entrega + Quick Fix 16 errores + --fix en 4 scripts + pre-commit hook; testeo ciego 16/19 → 0 con flujo

**Resumen de correcciones aplicadas:**
1. Gerundios → infinitivos/construcciones alternativas
2. Mayúsculas después de dos puntos → minúsculas (excepto nombres propios)
3. Roles en historias de usuario → minúsculas ("Como técnico...")
4. Prioridades → minúsculas ("Prioridad: alta")
5. Negritas en contenido → énfasis con `\emph{...}`
6. Números 1-9 en texto narrativo → escritos en letras (seis, un)
7. Decimales → formato con coma (0,70 no 0.70; 5,0 no 5.0)
8. Siglas técnicas DTM/DSM/nDSM → en itálica con definición en primera aparición; itálica solo si aclara sigla en inglés (Baseline en regular)
9. Expresiones coloquiales → formales académicas
10. Fórmulas matemáticas → espaciado correcto con operadores en modo matemático
11. Control de página → `\needspace` manual antes de items problemáticos; tablas/figuras no cortan párrafos
12. Items de listas → sin cursiva en labels/títulos (solo cursiva para términos que aclaran sigla dentro del texto)
13. Captions de figuras y tablas → finalizan con punto; figura ≤2 líneas
14. Tareas técnicas en tablas → finalizan con punto
15. Expresiones redundantes → simplificadas (evitar "el cual", "los cuales", "el mismo", "los mismos"; reemplazar por "que")
16. Siglas IA → inteligencia artificial (primera mención) y título sin sigla; resumen con "En el contexto de la Carrera..."
17. Resumen acotado a proyecto + vínculo + herramientas
18. Formatos .las/.laz en regular, archivo literal con \texttt{}
19. "de manera" en lugar de "de forma"
20. Figuras en misma subsección que su referencia, cerca y sin pegar (párrafo entre medio), ancho 0.85-0.92\textwidth (excepción en §17.2: `diagBloques` 0,62 y `fig3_1_pipeline_datos` 0,60, para cerrar comentarios de la correctora)
21. Sigla (HSI) inmediata al término
22. Monoespaciado reservado a literales del sistema propio (\texttt{batch\_size}); genéricos en regular
23. Conector "En conjunto," eliminado; frases redundantes ("Todo lo propio...") eliminadas
24. Naranja borrado para aprobar; tracking versionado en guidelines/tracking
25. Tablas a la izquierda, con punto final, cabeceras sin "oprule" cortado y sin "-" suelto
26. Sin spoilers en Cap. 2; Cap. 2 sin hiperparámetros (reservados para Cap. 3)
27. Progresión lógica: Cap. 2 solo fuentes originales; preparación (segmentación, emparejamiento, etiquetado, partición) en Cap. 3
28. Referencia textual cercana a tabla/figura (no a páginas de distancia)
29. Párrafos ≤8 líneas; dividir párrafos muy largos; evitar últimas líneas de 1-3 palabras
30. Prefijos sin guión (intrasitio, no intra-sitio); comas revisadas (profundo, y); decimales con coma
