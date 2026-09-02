# Memoria del Proyecto — Nota de Estructura

> **Estructura oficial a seguir: `ESTRUCTURA DE MEMORIA TÉCNICA — INTELIGENCIA ARTIFICIAL`**
> Taller de Trabajo Final — CEIA (FIUBA)

Este documento deja constancia de la estructura que debe seguirse para el desarrollo de la memoria técnica.

Esta plantilla contiene la **estructura obligatoria** que debe tener la memoria del Trabajo Práctico Final.

- Incluye una estructura base común para todas las carreras.
- Contiene además estructuras específicas más detalladas según cada carrera.

**Importante:**

- La estructura definida en este documento es de **cumplimiento obligatorio**.
- Se espera que los estudiantes revisen en detalle cada sección y comprendan cómo organizar su memoria en base a este esquema.

## Fuente

Archivo de referencia: [`Estructuras Memoria Tecnica.csv`](./Estructuras%20Memoria%20Tecnica.csv) — contiene varias estructuras posibles, **solo aplica la de Inteligencia Artificial**.

## Estructura a seguir

| Cap. | Sección | Título | Pág. est. |
|------|---------|--------|-----------|
| **1** | — | **Introducción general** | 5 |
| 1.1 | Introducción general al tema | Explicación introductoria del área | 1 |
| 1.2 | Contexto y motivación | Problema, por qué IA es adecuada | 1 |
| 1.3 | Estado del arte | Tabla comparativa de enfoques (modelo, dataset, métricas) | 2 |
| 1.4 | Objetivos del trabajo | Qué se predice/clasifica/genera + métricas | 1 |
| **2** | — | **Introducción específica** | 5 |
| 2.1 | Frameworks y bibliotecas de IA/ML | TensorFlow, PyTorch, Scikit-learn, etc. + justificación | 1–2 |
| 2.2 | Datasets y datos de entrenamiento | Origen, tamaño, licencia, histogramas | 1–2 |
| 2.3 | Modelos preentrenados y transfer learning | Si aplica | 1 |
| 2.4 | Infraestructura de cómputo | Hardware, GPU, cloud | 1 |
| **3** | — | **Diseño e implementación** | 15–20 |
| 3.1 | Pipeline de datos | Recolección → preproceso → augmentation | 3–4 |
| 3.2 | Arquitectura del modelo | Capas, parámetros, función de pérdida | 3–4 |
| 3.3 | Entrenamiento y optimización | Hiperparámetros, optimizador, regularización | 2–3 |
| 3.4 | Integración e implementación del sistema | API / interfaz / embebido, flujo de inferencia | 3–4 |
| **4** | — | **Ensayos y resultados** | 10–15 |
| 4.1 | Plan de evaluación | Métricas, splits train/val/test | 1 |
| 4.2 | Evaluación del modelo | Matriz de confusión, ROC/PR, tabla de métricas | 3–4 |
| 4.3 | Análisis de errores | Casos límite, distribución por clase | 2–3 |
| 4.4 | Ensayos de integración del sistema | Sistema completo, tiempos de inferencia | 2–3 |
| **5** | — | **Conclusiones** | 2 |
| 5.1 | Logros alcanzados | Cumplimiento de objetivos vs. estado del arte | 1 |
| 5.2 | Conocimientos aplicados | ML, estadística, señales, etc. | 0.5 |
| 5.3 | Trabajo futuro | Más datos, nuevas arquitecturas, despliegue | 0.5 |

Total estimado: **~37–47 páginas** (sin anexos).

## Notas

- Esta nota se irá actualizando a medida que avance la memoria.
- Cualquier otra estructura del CSV (ej. IoT, Sistemas Embebidos) **no aplica** a este proyecto.

## Checklist de avance

- [x] Cap. 1 — Introducción general (1.1, 1.2 completos; 1.3/1.4 en naranja)
- [x] Resumen — 2p énfasis técnico
- [ ] Cap. 2 — Introducción específica
- [ ] Cap. 3 — Diseño e implementación
- [ ] Cap. 4 — Ensayos y resultados
- [ ] Cap. 5 — Conclusiones
