# CEIA - Taller de Trabajo Final

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

> **Estructura obligatoria:** la Memoria Técnica debe seguir **obligatoriamente** la estructura de `Estructuras Memoria Tecnica.csv` (5 capítulos, subsecciones, páginas y figuras/tablas sugeridas) y la `Plantilla-para-memoria` (Overleaf `MastersDoctoralThesis.cls` + `Chapters/` + `Figures/`). No desviarse sin consulta previa con la cátedra.

Repositorio para el Taller de Trabajo Final de la Carrera de Especialización en Inteligencia Artificial (CEIA) - FIUBA. Centraliza la memoria, planificación, avances y demás entregables del Trabajo Final.

## Trabajo Final

- **Planificación:** [CEIA-gestion_de_proyectos](https://github.com/ElianaHarriet/CEIA-gestion_de_proyectos)
- **Proyecto (pipeline LiDAR):** [CEIA-lidar-tree-detection](https://github.com/ElianaHarriet/CEIA-lidar-tree-detection)
- **Memoria y presentación final:** este repositorio

## Estructura

```
CEIA-taller-de-trabajo-final/
├── CEIA-trabajo_final/  (submódulo)
│   └─ https://github.com/ElianaHarriet/CEIA-lidar-tree-detection
├── docs/                (memoria, planificación, presentaciones)
└── README.md
```

## Submódulo

El repositorio incluye un submódulo con el contenido del Trabajo Final:

```
CEIA-trabajo_final/  (rama: main → CEIA-lidar-tree-detection)
└─ https://github.com/ElianaHarriet/CEIA-lidar-tree-detection
```

Para inicializar y descargar el submódulo después de clonar el repositorio:

```bash
git clone --recurse-submodules git@github.com:ElianaHarriet/CEIA-taller-de-trabajo-final.git
# o si ya clonaste sin --recurse-submodules:
git submodule update --init --recursive
```

## Versión final

- **PDF final (versión 13):** [entregas/versiones/TI_Harriet_Eliana_V13.pdf](entregas/versiones/TI_Harriet_Eliana_V13.pdf)
- **Presentación:** https://canva.link/zzqq9tq5lny5t5a

## Licencia

Este proyecto está licenciado bajo Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.

[![CC BY-NC-SA 4.0](https://licensebuttons.net/l/by-nc-sa/4.0/88x31.png)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Para más detalles, consulta el archivo [LICENSE](LICENSE).
