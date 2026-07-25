# Evaluación Multisensor de Daños Sísmicos — Venezuela 2026

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![GEE](https://img.shields.io/badge/Google%20Earth%20Engine-API-green.svg)](https://earthengine.google.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Descripción

Script reproducible para la detección y cuantificación de daños urbanos
post-sísmicos mediante análisis integrado Sentinel-1 SAR y Sentinel-2 MSI
en Google Earth Engine Python API.

Aplicado al doble terremoto Mw 7.2-7.5 del 24 de junio de 2026,
estado La Guaira, Venezuela.

## Metodología

    Sentinel-1 SAR           Sentinel-2 MSI
    (día +1, multiórbita)    (días +3, +23, +28)
            │                        │
            ▼                        ▼
    SAR Change Detection      Índices espectrales
    Índice de Daño (DI)      dNDBI, dNDVI, DBI
            │                        │
            └──────────┬─────────────┘
                       ▼
              Fusión SAR + S2
              5 niveles D0-D4

## Resultados principales

| Método                     | Área afectada | % urbano |
|----------------------------|--------------|----------|
| SAR change detection       | 521 ha       | 11.1%    |
| Análisis óptico S2 (d+28)  | 1.671 ha     | 35.6%    |
| Fusión SAR+S2 D1-D4        | 2.030 ha     | 43.3%    |
| Alta confianza D3+D4       | 220 ha       | 4.7%     |

## Instalación

```bash
pip install earthengine-api geemap folium pandas numpy matplotlib
```

## Uso

```python
# 1. Cambiar GEE_PROJECT en la línea de configuración
# 2. Ejecutar:
python earthquake_damage_detection.py

# O generar archivos del repositorio primero:
from earthquake_damage_detection import generar_archivos_repositorio
generar_archivos_repositorio()
```

## Citar este trabajo

    Martínez, D.C. & Camacho, R.A. (2026). Evaluación multisensor de daños
    urbanos tras el doble terremoto del norte de Venezuela (Mw 7.2-7.5,
    24 jun 2026). Nota Técnica de Respuesta Rápida.

## Autores

- MSc. Diego Camilo Martínez — Geólogo, Esp. Teledetección y SIG
- Mg. Raúl Alfonso Camacho — Especialista en Estadística

## Licencia

MIT License — uso libre con atribución.
