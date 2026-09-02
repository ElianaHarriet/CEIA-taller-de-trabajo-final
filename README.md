# CEIA - Taller de Trabajo Final

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Repositorio para el Taller de Trabajo Final de la Carrera de Especialización en Inteligencia Artificial (CEIA) - FIUBA. Centraliza la memoria, planificación, avances y demás entregables del Trabajo Final.

## Estructura

```
CEIA-taller-de-trabajo-final/
├── CEIA-trabajo_final/  (submódulo)
│   └─ https://github.com/ElianaHarriet/CEIA-trabajo_final
├── docs/                (memoria, planificación, presentaciones)
└── README.md
```

## Submódulo

El repositorio incluye un submódulo con el contenido del Trabajo Final:

```
CEIA-trabajo_final/  (rama: main)
└─ https://github.com/ElianaHarriet/CEIA-trabajo_final
```

Para inicializar y descargar el submódulo después de clonar el repositorio:

```bash
git clone --recurse-submodules git@github.com:ElianaHarriet/CEIA-taller-de-trabajo-final.git
# o si ya clonaste sin --recurse-submodules:
git submodule update --init --recursive
```

## Licencia

Este proyecto está licenciado bajo Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.

[![CC BY-NC-SA 4.0](https://licensebuttons.net/l/by-nc-sa/4.0/88x31.png)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Para más detalles, consulta el archivo [LICENSE](LICENSE).
