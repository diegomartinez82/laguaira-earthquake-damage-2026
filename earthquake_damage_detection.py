"""
================================================================================
EVALUACIÓN MULTISENSOR DE DAÑOS SÍSMICOS — VENEZUELA 2026
================================================================================

Autores:
    MSc. Diego Camilo Martínez
    Mg. Raúl Alfonso Camacho

Para usar este repositorio en GitHub, guarda este archivo como:
    earthquake_damage_detection.py

Los archivos README.md, requirements.txt y LICENSE están embebidos
al final de este script como comentarios. Puedes copiarlos manualmente
o ejecutar la función `generar_archivos_repositorio()` para crearlos
automáticamente en el directorio actual.

================================================================================
README.md
================================================================================

# # Evaluación Multisensor de Daños Sísmicos — Venezuela 2026
# 
# [![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
# [![GEE](https://img.shields.io/badge/Google%20Earth%20Engine-API-green.svg)](https://earthengine.google.com)
# [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
# [![DOI](https://img.shields.io/badge/DOI-pending-orange.svg)]()
# 
# ## Descripción
# 
# Script reproducible para la **detección y cuantificación de daños urbanos post-sísmicos** mediante análisis integrado Sentinel-1 SAR y Sentinel-2 MSI en Google Earth Engine Python API.
# 
# Aplicado al doble terremoto Mw 7.2-7.5 del 24 de junio de 2026 en el norte de Venezuela, zona costera del estado La Guaira.
# 
# ## Metodología
# 
# ```
# Sentinel-1 SAR           Sentinel-2 MSI
# (día +1, multiórbita)    (días +3, +23, +28)
#         │                        │
#         ▼                        ▼
# SAR Change Detection      Índices espectrales
# Índice de Daño (DI)      (NDBI, NDVI, DBI, NBR)
# 3 clases (p90/p95)        dNDBI clasificado
#         │                        │
#         └──────────┬─────────────┘
#                    ▼
#           Fusión SAR + S2
#           5 niveles D0-D4
#                    │
#                    ▼
#           Estadísticas por ciudad
#           + Exportación GeoTIFF
# ```
# 
# ## Resultados principales
# 
# | Método | Área afectada | % área urbana |
# |--------|--------------|---------------|
# | SAR change detection (día +1) | 521 ha | 11.1% |
# | Análisis óptico S2 (día +28) | 1.671 ha | 35.6% |
# | Fusión SAR+S2 D1-D4 | 2.030 ha | 43.3% |
# | **Alta confianza D3+D4** | **220 ha** | **4.7%** |
# 
# **Hallazgo clave:** El ratio S2/SAR de 3.2× cuantifica la subestimación sistemática del SAR en contexto urbano tropical post-sísmico. La aceleración del deterioro espectral entre los días 23 y 28 (tasas 3×-9× superiores al período 3-23) constituye la firma espectral de operaciones masivas de remoción de escombros.
# 
# ## Instalación
# 
# ```bash
# git clone https://github.com/tu-usuario/laguaira-earthquake-damage-2026.git
# cd laguaira-earthquake-damage-2026
# pip install -r requirements.txt
# ```
# 
# ## Uso
# 
# ```python
# # 1. Configurar tu Project ID de GEE en el script
# GEE_PROJECT = 'your-gee-project-id'  # línea 54
# 
# # 2. Ejecutar el análisis completo
# python earthquake_damage_detection.py
# 
# # O usar como módulo en Jupyter/Colab:
# from earthquake_damage_detection import ejecutar_analisis_completo
# productos = ejecutar_analisis_completo(exportar=False, generar_mapa=True)
# 
# # Acceder a resultados
# print(productos['resultados'])    # estadísticas por ciudad
# mapa = productos['mapa']          # mapa interactivo folium
# ```
# 
# ## Estructura del repositorio
# 
# ```
# laguaira-earthquake-damage-2026/
# ├── earthquake_damage_detection.py  # Script principal
# ├── requirements.txt                # Dependencias
# ├── README.md                       # Este archivo
# ├── LICENSE                         # MIT License
# ├── notebooks/
# │   └── analisis_completo.ipynb     # Notebook de Google Colab
# └── outputs/
#     ├── fig1_comparacion_metodologica.png
#     └── fig2_fusion_D0D4.png
# ```
# 
# ## Datos de entrada
# 
# | Dataset | Fuente | Período |
# |---------|--------|---------|
# | Sentinel-1 GRD (22 imgs pre + 2 post) | ESA/Copernicus | May-Jun 2026 |
# | Sentinel-2 SR Harmonized (4 imgs) | ESA/Copernicus | Jun-Jul 2026 |
# | GHSL P2023A built_surface | JRC/Comisión Europea | Época 2020 |
# 
# Todos los datos son de acceso libre a través de Google Earth Engine.
# 
# ## Productos de salida (Google Drive)
# 
# | Archivo | Descripción |
# |---------|-------------|
# | `laguaira_01_SAR_damage_index.tif` | Índice de Daño SAR continuo (dB) |
# | `laguaira_02_SAR_classified_3class.tif` | Clasificación SAR: 1=sin daño, 2=mod, 3=dest |
# | `laguaira_03_S2_dNDBI_classified.tif` | Clasificación óptica dNDBI: 0-3 |
# | `laguaira_04_fusion_SAR_S2_5levels.tif` | Fusión combinada D0-D4 |
# 
# Resolución: 10 m/píxel | Proyección: WGS84 / EPSG:4326
# 
# ## Citar este trabajo
# 
# ```bibtex
# @techreport{martinez_camacho_2026,
#   author    = {Martínez, Diego Camilo and Camacho, Raúl Alfonso},
#   title     = {Evaluación multisensor de daños urbanos tras el doble terremoto
#                del norte de Venezuela (Mw 7.2-7.5, 24 jun 2026): análisis
#                integrado Sentinel-1 SAR y Sentinel-2 en La Guaira,
#                Catia La Mar y Maiquetía},
#   year      = {2026},
#   type      = {Nota Técnica de Respuesta Rápida},
#   institution = {Independiente},
#   note      = {Código disponible en GitHub}
# }
# ```
# 
# ## Autores
# 
# - **MSc. Diego Camilo Martínez** — Geólogo, Especialista en Teledetección y SIG
# - **Mg. Raúl Alfonso Camacho** — Especialista en Estadística
# 
# ## Referencias metodológicas
# 
# - Plank, S. (2014). Rapid damage assessment by means of multi-temporal SAR. *Remote Sensing*, 6(6), 4870-4906.
# - Brunner, D. et al. (2010). Earthquake damage assessment of buildings using VHR optical and SAR. *IEEE TGRS*, 48(5), 2403-2420.
# - Wang, X. et al. (2023). Evaluating Urban Building Damage of 2023 Kahramanmaras Earthquake Using SAR. *Sensors*, 23(14), 6342.
# - UN-SPIDER (2023). Recommended Practice: Earthquake Urban Damage Detection Using Sentinel-1.
# 
# ## Licencia
# 
# MIT License — uso libre con atribución. Ver [LICENSE](LICENSE).

================================================================================
requirements.txt
================================================================================

# earthengine-api>=0.1.370
# geemap>=0.28.0
# folium>=0.14.0
# pandas>=1.5.0
# numpy>=1.23.0
# matplotlib>=3.6.0

================================================================================
LICENSE (MIT)
================================================================================

# MIT License
# 
# Copyright (c) 2026 MSc. Diego Camilo Martínez & Mg. Raúl Alfonso Camacho
# 
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
# 
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
# 
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

================================================================================
"""


# ─────────────────────────────────────────────────────────────────────────────
# UTILIDAD: GENERAR ARCHIVOS DEL REPOSITORIO
# ─────────────────────────────────────────────────────────────────────────────

def generar_archivos_repositorio(directorio='.'):
    """
    Genera README.md, requirements.txt y LICENSE en el directorio indicado.
    Ejecutar una sola vez antes de subir a GitHub.

    Args:
        directorio: Ruta donde crear los archivos (por defecto: directorio actual).
    """
    import os

    readme_content = """# Evaluación Multisensor de Daños Sísmicos — Venezuela 2026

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
"""

    requirements_content = """earthengine-api>=0.1.370
geemap>=0.28.0
folium>=0.14.0
pandas>=1.5.0
numpy>=1.23.0
matplotlib>=3.6.0
"""

    license_content = """MIT License

Copyright (c) 2026 MSc. Diego Camilo Martínez & Mg. Raúl Alfonso Camacho

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
"""

    archivos = {
        'README.md':       readme_content,
        'requirements.txt': requirements_content,
        'LICENSE':         license_content,
    }

    for nombre, contenido in archivos.items():
        ruta = os.path.join(directorio, nombre)
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido)
        print(f"✅ Creado: {ruta}")

    print("\n✅ Archivos del repositorio generados.")
    print("   Ahora puedes subir toda la carpeta a GitHub.")



import ee
import folium
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import datetime
import os

# ─────────────────────────────────────────────────────────────────────────────
# 0. CONFIGURACIÓN
# ─────────────────────────────────────────────────────────────────────────────

# Reemplazar con tu Project ID de Google Earth Engine
GEE_PROJECT = 'your-gee-project-id'

# Directorio de salida para gráficas
OUTPUT_DIR = './outputs'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Fecha del evento sísmico
FECHA_SISMO = '2026-06-24'

# Períodos de análisis
FECHA_PRE_INICIO  = '2026-05-01'
FECHA_PRE_FIN     = '2026-06-23'
FECHA_POST_INICIO = '2026-06-24'
FECHA_POST_FIN    = '2026-06-30'

# Órbitas Sentinel-1
ORBITA_ASC  = 33   # ASCENDING
ORBITA_DESC = 25   # DESCENDING

# Tile Sentinel-2
TILE_S2_MAIQUETIA    = '19PGP'  # cubre Maiquetía
TILE_S2_TODAS        = '19PGM'  # cubre las 3 ciudades

# Fechas Sentinel-2 post-evento
FECHAS_S2_POST = {
    'dia_3':  ('2026-06-27', '2026-06-28'),
    'dia_23': ('2026-07-17', '2026-07-18'),
    'dia_28': ('2026-07-22', '2026-07-23'),
}

# Umbrales SAR (percentiles del DI sobre área urbana)
U_SAR_MODERADO  = 1.3696   # p90
U_SAR_DESTRUIDO = 2.1186   # p95

# Umbrales ópticos (delta NDBI, literatura Plank 2014)
U_OPT_LEVE      = -0.05
U_OPT_MODERADO  = -0.10
U_OPT_SEVERO    = -0.15

# Densidad edilicia por ciudad (m² / edificación)
AREA_MEDIA_EDIF = {
    'Maiquetía':    150,
    'Catia La Mar': 120,
    'La Guaira':     85,
}

# Paleta de colores para visualización
COLORES = {
    'sin_danio':   '#2ecc71',
    'leve':        '#f1c40f',
    'moderado':    '#e67e22',
    'severo':      '#e74c3c',
    'destruccion': '#8e44ad',
    'maiquetia':   '#00BFFF',
    'catia':       '#FFD700',
    'laguaira':    '#FF4500',
}


# ─────────────────────────────────────────────────────────────────────────────
# 1. INICIALIZACIÓN GEE
# ─────────────────────────────────────────────────────────────────────────────

def inicializar_gee(project_id=GEE_PROJECT):
    """Autenticar e inicializar Google Earth Engine."""
    ee.Authenticate()
    ee.Initialize(project=project_id)
    print(f"✅ GEE inicializado: {project_id}")


# ─────────────────────────────────────────────────────────────────────────────
# 2. DEFINICIÓN DE ÁREAS DE ESTUDIO
# ─────────────────────────────────────────────────────────────────────────────

def definir_rois():
    """
    Definir ROIs de las tres ciudades y el ROI total.

    Returns:
        dict: Diccionario con geometrías EE para cada ciudad y el ROI total.
    """
    roi_total = ee.Geometry.Polygon([[
        [-67.070, 10.540], [-66.820, 10.540],
        [-66.820, 10.660], [-67.070, 10.660],
        [-67.070, 10.540]
    ]])

    roi_maiquetia = ee.Geometry.Polygon([[
        [-67.070, 10.540], [-66.980, 10.540],
        [-66.980, 10.620], [-67.070, 10.620],
        [-67.070, 10.540]
    ]])

    roi_catia = ee.Geometry.Polygon([[
        [-66.980, 10.540], [-66.920, 10.540],
        [-66.920, 10.620], [-66.980, 10.620],
        [-66.980, 10.540]
    ]])

    roi_laguaira = ee.Geometry.Polygon([[
        [-66.920, 10.540], [-66.820, 10.540],
        [-66.820, 10.660], [-66.920, 10.660],
        [-66.920, 10.540]
    ]])

    rois = {
        'total':        roi_total,
        'Maiquetía':    roi_maiquetia,
        'Catia La Mar': roi_catia,
        'La Guaira':    roi_laguaira,
    }

    print("✅ ROIs definidos:")
    for nombre in rois:
        print(f"   • {nombre}")

    return rois


# ─────────────────────────────────────────────────────────────────────────────
# 3. MÁSCARA URBANA (GHSL P2023A)
# ─────────────────────────────────────────────────────────────────────────────

def crear_mascara_urbana(roi):
    """
    Crear máscara de área construida usando GHSL P2023A.

    Args:
        roi: Geometría EE del área de estudio.

    Returns:
        ee.Image: Máscara binaria (1=construido, 0=no construido).
    """
    ghsl = ee.ImageCollection('JRC/GHSL/P2023A/GHS_BUILT_S') \
        .filterBounds(roi) \
        .sort('system:time_start', False) \
        .first()

    banda = ghsl.bandNames().getInfo()[0]
    mascara = ghsl.select(banda).gt(0).clip(roi)

    area_m2 = mascara.multiply(ee.Image.pixelArea()) \
        .reduceRegion(ee.Reducer.sum(), roi, 10, maxPixels=1e10).getInfo()
    area_ha = list(area_m2.values())[0] / 10000

    print(f"✅ Máscara urbana GHSL P2023A — banda: {banda}")
    print(f"   Área construida total: {area_ha:.1f} ha")

    return mascara


# ─────────────────────────────────────────────────────────────────────────────
# 4. ANÁLISIS SAR — SENTINEL-1
# ─────────────────────────────────────────────────────────────────────────────

def cargar_sentinel1(roi):
    """
    Cargar y filtrar colección Sentinel-1 SAR.

    Args:
        roi: Geometría EE del área de estudio.

    Returns:
        tuple: (s1_pre_asc, s1_pre_desc, s1_post_asc, s1_post_desc)
    """
    s1_base = ee.ImageCollection('COPERNICUS/S1_GRD') \
        .filterBounds(roi) \
        .filter(ee.Filter.eq('instrumentMode', 'IW')) \
        .filter(ee.Filter.listContains('transmitterReceiverPolarisation', 'VV')) \
        .filter(ee.Filter.listContains('transmitterReceiverPolarisation', 'VH')) \
        .select(['VV', 'VH'])

    s1_pre  = s1_base.filterDate(FECHA_PRE_INICIO,  FECHA_PRE_FIN)
    s1_post = s1_base.filterDate(FECHA_POST_INICIO, FECHA_POST_FIN)

    # Separar por órbita
    s1_pre_asc  = s1_pre.filter(ee.Filter.eq('orbitProperties_pass', 'ASCENDING')) \
                        .filter(ee.Filter.eq('relativeOrbitNumber_start', ORBITA_ASC))
    s1_pre_desc = s1_pre.filter(ee.Filter.eq('orbitProperties_pass', 'DESCENDING')) \
                        .filter(ee.Filter.eq('relativeOrbitNumber_start', ORBITA_DESC))
    s1_post_asc  = s1_post.filter(ee.Filter.eq('orbitProperties_pass', 'ASCENDING')) \
                          .filter(ee.Filter.eq('relativeOrbitNumber_start', ORBITA_ASC)).first()
    s1_post_desc = s1_post.filter(ee.Filter.eq('orbitProperties_pass', 'DESCENDING')) \
                          .filter(ee.Filter.eq('relativeOrbitNumber_start', ORBITA_DESC)).first()

    n_pre_asc  = s1_pre_asc.size().getInfo()
    n_pre_desc = s1_pre_desc.size().getInfo()

    print(f"✅ Sentinel-1 cargado:")
    print(f"   PRE  ASC  N°{ORBITA_ASC}: {n_pre_asc} imágenes")
    print(f"   PRE  DESC N°{ORBITA_DESC}: {n_pre_desc} imágenes")
    print(f"   POST ASC+DESC: 1 imagen cada una")

    return s1_pre_asc, s1_pre_desc, s1_post_asc, s1_post_desc


def calcular_indice_danio(s1_pre_asc, s1_pre_desc,
                          s1_post_asc, s1_post_desc,
                          roi, mascara_urbana):
    """
    Calcular Índice de Daño SAR (DI) por diferencia de amplitud.

    Método: DI = mean(diff_ASC_VV, diff_ASC_VH, diff_DESC_VV, diff_DESC_VH)
    Valores positivos = caída de backscatter = posible colapso estructural.

    Args:
        s1_pre_asc, s1_pre_desc: Colecciones SAR pre-evento por órbita.
        s1_post_asc, s1_post_desc: Imágenes SAR post-evento por órbita.
        roi: Geometría EE total.
        mascara_urbana: Máscara GHSL.

    Returns:
        tuple: (damage_index, mapa_clasificado, estadisticas_DI)
    """
    # Medianas pre-evento por órbita y polarización
    pre_asc_VV  = s1_pre_asc.select('VV').median().clip(roi)
    pre_asc_VH  = s1_pre_asc.select('VH').median().clip(roi)
    pre_desc_VV = s1_pre_desc.select('VV').median().clip(roi)
    pre_desc_VH = s1_pre_desc.select('VH').median().clip(roi)

    # Imágenes post-evento
    post_asc_VV  = s1_post_asc.select('VV').clip(roi)
    post_asc_VH  = s1_post_asc.select('VH').clip(roi)
    post_desc_VV = s1_post_desc.select('VV').clip(roi)
    post_desc_VH = s1_post_desc.select('VH').clip(roi)

    # Diferencias (pre - post): positivo = bajó el backscatter
    diff_asc_VV  = pre_asc_VV.subtract(post_asc_VV).rename('diff_asc_VV')
    diff_asc_VH  = pre_asc_VH.subtract(post_asc_VH).rename('diff_asc_VH')
    diff_desc_VV = pre_desc_VV.subtract(post_desc_VV).rename('diff_desc_VV')
    diff_desc_VH = pre_desc_VH.subtract(post_desc_VH).rename('diff_desc_VH')

    # Índice de Daño combinado (promedio de 4 bandas)
    stack = diff_asc_VV.addBands(diff_asc_VH) \
                       .addBands(diff_desc_VV) \
                       .addBands(diff_desc_VH)
    damage_index = stack.reduce(ee.Reducer.mean()) \
                        .rename('DI') \
                        .updateMask(mascara_urbana)

    # Clasificación SAR (3 clases con umbrales p90/p95)
    sin_danio = damage_index.lt(U_SAR_MODERADO)
    moderado  = damage_index.gte(U_SAR_MODERADO).And(
                damage_index.lt(U_SAR_DESTRUIDO))
    destruido = damage_index.gte(U_SAR_DESTRUIDO)

    mapa_sar = sin_danio.multiply(1) \
        .add(moderado.multiply(2)) \
        .add(destruido.multiply(3)) \
        .updateMask(mascara_urbana) \
        .rename('clasificacion_SAR')

    # Estadísticas del DI
    stats = damage_index.reduceRegion(
        reducer=ee.Reducer.mean()
                  .combine(ee.Reducer.stdDev(), '', True)
                  .combine(ee.Reducer.min(),    '', True)
                  .combine(ee.Reducer.max(),    '', True)
                  .combine(ee.Reducer.percentile([90, 95, 99]), '', True),
        geometry=roi,
        scale=10,
        maxPixels=1e10
    ).getInfo()

    print(f"✅ Índice de Daño SAR calculado")
    print(f"   Media: {stats.get('DI_mean', 0):.3f} dB")
    print(f"   Máx:   {stats.get('DI_max',  0):.3f} dB")
    print(f"   p90:   {stats.get('DI_p90',  0):.4f} dB (umbral moderado)")
    print(f"   p95:   {stats.get('DI_p95',  0):.4f} dB (umbral destruido)")

    # Guardar diferencias para uso posterior
    diffs = {
        'asc_VV':  diff_asc_VV,
        'asc_VH':  diff_asc_VH,
        'desc_VV': diff_desc_VV,
        'desc_VH': diff_desc_VH,
    }

    return damage_index, mapa_sar, stats, diffs


# ─────────────────────────────────────────────────────────────────────────────
# 5. ANÁLISIS ÓPTICO — SENTINEL-2
# ─────────────────────────────────────────────────────────────────────────────

def cargar_sentinel2(roi):
    """
    Cargar imágenes Sentinel-2 pre y post-evento del tile 19PGM.

    Args:
        roi: Geometría EE del área de estudio.

    Returns:
        dict: Imágenes S2 para cada fecha clave.
    """
    s2_col = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED') \
        .filter(ee.Filter.eq('MGRS_TILE', TILE_S2_TODAS))

    # Pre-evento: 22 junio 2026
    img_pre = s2_col.filterDate('2026-06-22', '2026-06-23').first()

    # Post-evento: 3 fechas
    imgs_post = {}
    for nombre, (f_ini, f_fin) in FECHAS_S2_POST.items():
        imgs_post[nombre] = s2_col.filterDate(f_ini, f_fin).first()

    fechas_confirmadas = {
        'pre':     img_pre.date().format('YYYY-MM-dd').getInfo(),
        'dia_3':   imgs_post['dia_3'].date().format('YYYY-MM-dd').getInfo(),
        'dia_23':  imgs_post['dia_23'].date().format('YYYY-MM-dd').getInfo(),
        'dia_28':  imgs_post['dia_28'].date().format('YYYY-MM-dd').getInfo(),
    }

    print("✅ Sentinel-2 cargado (tile 19PGM):")
    for label, fecha in fechas_confirmadas.items():
        print(f"   {label}: {fecha}")

    return img_pre, imgs_post


def calcular_indices_espectrales(img):
    """
    Calcular índices espectrales para análisis de daño óptico.

    Args:
        img: Imagen Sentinel-2 SR.

    Returns:
        ee.Image: Stack de índices [NDBI, NDVI, DBI, NBR, NDWI].
    """
    ndbi = img.normalizedDifference(['B11', 'B8']).rename('NDBI')
    ndvi = img.normalizedDifference(['B8',  'B4']).rename('NDVI')
    dbi  = img.normalizedDifference(['B12', 'B8']).rename('DBI')
    nbr  = img.normalizedDifference(['B8',  'B12']).rename('NBR')
    ndwi = img.normalizedDifference(['B3',  'B8']).rename('NDWI')

    return ee.Image([ndbi, ndvi, dbi, nbr, ndwi])


def calcular_deltas_s2(img_pre, imgs_post, roi, mascara_urbana):
    """
    Calcular deltas espectrales (post - pre) y clasificar daño óptico.

    Args:
        img_pre: Imagen S2 pre-evento.
        imgs_post: Dict de imágenes S2 post-evento.
        roi: Geometría EE total.
        mascara_urbana: Máscara GHSL.

    Returns:
        tuple: (delta_post3, danio_optico, resultados_indices, deltas_stats)
    """
    idx_pre = calcular_indices_espectrales(img_pre).clip(roi)

    deltas    = {}
    idx_posts = {}
    for nombre, img in imgs_post.items():
        idx_post = calcular_indices_espectrales(img).clip(roi)
        idx_posts[nombre] = idx_post
        deltas[nombre]    = idx_post.subtract(idx_pre)

    # Delta día 28 para clasificación óptica
    delta_post3 = deltas['dia_28']

    # Clasificación óptica basada en dNDBI (Plank 2014)
    dndbi_img = delta_post3.select('NDBI')
    danio_optico = ee.Image(0) \
        .where(dndbi_img.lt(U_OPT_LEVE).And(dndbi_img.gte(U_OPT_MODERADO)), 1) \
        .where(dndbi_img.lt(U_OPT_MODERADO).And(dndbi_img.gte(U_OPT_SEVERO)), 2) \
        .where(dndbi_img.lte(U_OPT_SEVERO), 3) \
        .updateMask(mascara_urbana) \
        .rename('danio_optico_S2')

    # Estadísticas por ciudad y fecha
    keys_indice = ['NDBI', 'NDVI', 'DBI']
    keys_fecha  = {
        'PRE':   idx_pre,
        'POST1': idx_posts['dia_3'],
        'POST2': idx_posts['dia_23'],
        'POST3': idx_posts['dia_28'],
    }
    keys_delta = {
        'dia_3':  deltas['dia_3'],
        'dia_23': deltas['dia_23'],
        'dia_28': deltas['dia_28'],
    }

    print("✅ Índices S2 y deltas calculados")
    print(f"   Clasificación óptica basada en dNDBI día 28")
    print(f"   Umbrales: leve>{U_OPT_LEVE} | mod>{U_OPT_MODERADO} | sev>{U_OPT_SEVERO}")

    return delta_post3, danio_optico, idx_posts, deltas


# ─────────────────────────────────────────────────────────────────────────────
# 6. FUSIÓN SAR + S2 — CLASIFICACIÓN 5 NIVELES
# ─────────────────────────────────────────────────────────────────────────────

def fusionar_sar_s2(mapa_sar, danio_optico, mascara_urbana):
    """
    Combinar clasificaciones SAR y S2 en esquema de 5 niveles D0-D4.

    Lógica de fusión:
        D0: SAR sin daño + S2 sin daño
        D1: SAR sin daño + S2 leve       (solo S2 detecta)
        D2: SAR moderado + S2 leve/sin   O  SAR sin daño + S2 mod/sev
        D3: SAR moderado + S2 mod/sev    (convergencia)
        D4: SAR destruido + S2 cualquiera (SAR confirma colapso)

    Args:
        mapa_sar:     Clasificación SAR (1=sin, 2=mod, 3=dest).
        danio_optico: Clasificación S2  (0=sin, 1=leve, 2=mod, 3=sev).
        mascara_urbana: Máscara GHSL.

    Returns:
        ee.Image: Mapa de fusión D0-D4.
    """
    sar = mapa_sar.rename('SAR')
    s2  = danio_optico.rename('S2')

    D4 = sar.eq(3)
    D3 = sar.eq(2).And(s2.gte(2))
    D2 = sar.eq(2).And(s2.lt(2)).Or(sar.eq(1).And(s2.gte(2)))
    D1 = sar.eq(1).And(s2.eq(1))
    D0 = sar.eq(1).And(s2.eq(0))

    fusion = ee.Image(0) \
        .where(D0, 0).where(D1, 1).where(D2, 2) \
        .where(D3, 3).where(D4, 4) \
        .updateMask(mascara_urbana) \
        .rename('damage_level')

    print("✅ Fusión SAR + S2 calculada (5 niveles D0-D4)")

    return fusion


# ─────────────────────────────────────────────────────────────────────────────
# 7. ESTADÍSTICAS POR CIUDAD
# ─────────────────────────────────────────────────────────────────────────────

def calcular_estadisticas_ciudad(mapa_sar, danio_optico, fusion,
                                  mascara_urbana, rois):
    """
    Calcular estadísticas de área afectada por ciudad y método.

    Args:
        mapa_sar:     Clasificación SAR.
        danio_optico: Clasificación S2.
        fusion:       Clasificación combinada D0-D4.
        mascara_urbana: Máscara GHSL.
        rois:         Dict de geometrías por ciudad.

    Returns:
        dict: Estadísticas completas por ciudad.
    """
    ciudades = ['Maiquetía', 'Catia La Mar', 'La Guaira']
    resultados = {}

    print("\n📊 ESTADÍSTICAS POR CIUDAD")
    print("=" * 70)

    for ciudad in ciudades:
        r = rois[ciudad]

        # Área urbana
        au = mascara_urbana.multiply(ee.Image.pixelArea()) \
            .reduceRegion(ee.Reducer.sum(), r, 20, maxPixels=1e10).getInfo()
        au_ha = list(au.values())[0] / 10000

        # SAR: área por categoría
        def area_sar(val):
            mask = mapa_sar.eq(val).updateMask(mascara_urbana)
            a = mask.multiply(ee.Image.pixelArea()) \
                .reduceRegion(ee.Reducer.sum(), r, 10, maxPixels=1e10).getInfo()
            return (list(a.values())[0] or 0) / 10000

        sar_sin  = area_sar(1)
        sar_mod  = area_sar(2)
        sar_dest = area_sar(3)

        # S2: histograma de categorías
        hist_s2 = danio_optico.reduceRegion(
            reducer=ee.Reducer.frequencyHistogram(),
            geometry=r, scale=20, maxPixels=1e10
        ).getInfo()
        freq_s2 = hist_s2.get('danio_optico_S2', {}) or {}
        px2ha   = 400 / 10000
        s2_sin  = freq_s2.get('0', 0) * px2ha
        s2_lev  = freq_s2.get('1', 0) * px2ha
        s2_mod  = freq_s2.get('2', 0) * px2ha
        s2_sev  = freq_s2.get('3', 0) * px2ha

        # Fusión: histograma D0-D4
        hist_f = fusion.reduceRegion(
            reducer=ee.Reducer.frequencyHistogram(),
            geometry=r, scale=20, maxPixels=1e10
        ).getInfo()
        freq_f = hist_f.get('damage_level', {}) or {}
        d = {i: freq_f.get(str(i), 0) * px2ha for i in range(5)}

        # Edificaciones estimadas (GHSL + tipología)
        area_med = AREA_MEDIA_EDIF[ciudad]
        ghsl_col = ee.ImageCollection('JRC/GHSL/P2023A/GHS_BUILT_S') \
            .filterBounds(r).sort('system:time_start', False).first()
        sup_raw = ghsl_col.select('built_surface') \
            .reduceRegion(ee.Reducer.sum(), r, 100, maxPixels=1e10).getInfo()
        sup_m2   = list(sup_raw.values())[0]
        n_edif   = int(sup_m2 / area_med)
        n_dest   = int(sup_m2 * (sar_dest / au_ha) / area_med) if au_ha > 0 else 0

        # ISD
        isd = ((sar_mod * 1 + sar_dest * 2) / au_ha) if au_ha > 0 else 0

        resultados[ciudad] = {
            'urbano_ha':      au_ha,
            'sar_sin_ha':     sar_sin,
            'sar_mod_ha':     sar_mod,
            'sar_dest_ha':    sar_dest,
            'sar_afect_ha':   sar_mod + sar_dest,
            'sar_pct':        (sar_mod + sar_dest) / au_ha * 100 if au_ha > 0 else 0,
            's2_sin_ha':      s2_sin,
            's2_lev_ha':      s2_lev,
            's2_mod_ha':      s2_mod,
            's2_sev_ha':      s2_sev,
            's2_afect_ha':    s2_lev + s2_mod + s2_sev,
            's2_pct':         (s2_lev + s2_mod + s2_sev) / au_ha * 100 if au_ha > 0 else 0,
            'fusion_d':       d,
            'fusion_alta_conf': d[3] + d[4],
            'n_edif_total':   n_edif,
            'n_edif_dest':    n_dest,
            'isd':            isd,
        }

        print(f"\n📍 {ciudad}")
        print(f"   Área urbana:      {au_ha:.0f} ha")
        print(f"   SAR afectado:     {sar_mod+sar_dest:.1f} ha ({(sar_mod+sar_dest)/au_ha*100:.1f}%)")
        print(f"   S2 afectado:      {s2_lev+s2_mod+s2_sev:.1f} ha ({(s2_lev+s2_mod+s2_sev)/au_ha*100:.1f}%)")
        print(f"   Alta conf D3+D4:  {d[3]+d[4]:.1f} ha ({(d[3]+d[4])/au_ha*100:.1f}%)")
        print(f"   Edif. destruidas: ~{n_dest:,} (est.)")
        print(f"   ISD:              {isd:.4f}")

    return resultados


# ─────────────────────────────────────────────────────────────────────────────
# 8. VISUALIZACIÓN INTERACTIVA — FOLIUM
# ─────────────────────────────────────────────────────────────────────────────

def crear_mapa_interactivo(damage_index, mapa_sar, fusion,
                            rois, U_MOD, U_DEST):
    """
    Crear mapa interactivo con folium mostrando las tres capas principales.

    Args:
        damage_index: Índice de Daño continuo.
        mapa_sar:     Clasificación SAR (3 clases).
        fusion:       Clasificación combinada D0-D4.
        rois:         Dict de geometrías.
        U_MOD, U_DEST: Umbrales SAR.

    Returns:
        folium.Map: Mapa interactivo.
    """
    m = folium.Map(
        location=[10.600, -66.945],
        zoom_start=13,
        tiles='https://server.arcgisonline.com/ArcGIS/rest/services/'
              'World_Imagery/MapServer/tile/{z}/{y}/{x}',
        attr='Esri World Imagery'
    )

    # Clasificación SAR
    vis_sar = {'min': 1, 'max': 3,
               'palette': ['#2ecc71', '#f39c12', '#e74c3c']}
    tile_sar = mapa_sar.getMapId(vis_sar)['tile_fetcher'].url_format
    folium.TileLayer(
        tiles=tile_sar, name='SAR — 3 clases',
        attr='GEE', overlay=True, show=False
    ).add_to(m)

    # Fusión D0-D4
    vis_fus = {'min': 0, 'max': 4,
               'palette': ['#2ecc71', '#f1c40f', '#e67e22', '#e74c3c', '#8e44ad']}
    tile_fus = fusion.getMapId(vis_fus)['tile_fetcher'].url_format
    folium.TileLayer(
        tiles=tile_fus, name='Fusión SAR+S2 (D0-D4)',
        attr='GEE', overlay=True, show=True
    ).add_to(m)

    # Límites de ciudades
    estilos = {
        'Maiquetía':    ('#00BFFF', rois['Maiquetía']),
        'Catia La Mar': ('#FFD700', rois['Catia La Mar']),
        'La Guaira':    ('#FF4500', rois['La Guaira']),
    }
    for nombre, (color, geom) in estilos.items():
        folium.GeoJson(
            geom.getInfo(), name=f'Límite {nombre}',
            style_function=lambda x, c=color: {
                'fillColor': 'none', 'color': c,
                'weight': 3, 'fillOpacity': 0
            }
        ).add_to(m)

    # Leyenda
    leyenda = """
    <div style='position:fixed;bottom:30px;left:30px;z-index:1000;
         background:rgba(0,0,0,0.78);padding:12px;border-radius:8px;
         font-family:Arial;font-size:11px;color:white;'>
    <b>Clasificacion Fusión SAR+S2</b><br>
    <b>Terremoto Mw 7.5 — 24 jun 2026</b><hr style='border-color:#666;margin:5px 0'>
    <span style='color:#2ecc71'>■</span> D0 Sin daño<br>
    <span style='color:#f1c40f'>■</span> D1 Leve (solo S2)<br>
    <span style='color:#e67e22'>■</span> D2 Moderado<br>
    <span style='color:#e74c3c'>■</span> D3 Severo (SAR+S2)<br>
    <span style='color:#8e44ad'>■</span> D4 Destruccion (SAR confirma)<br>
    <hr style='border-color:#666;margin:5px 0'>
    <span style='font-size:9px'>Autores: MSc. D.C. Martinez | Mg. R.A. Camacho</span>
    </div>
    """
    m.get_root().html.add_child(folium.Element(leyenda))
    folium.LayerControl(collapsed=False).add_to(m)

    return m


# ─────────────────────────────────────────────────────────────────────────────
# 9. GRÁFICAS ESTADÍSTICAS
# ─────────────────────────────────────────────────────────────────────────────

def generar_graficas(resultados, deltas, output_dir=OUTPUT_DIR):
    """
    Generar gráficas estadísticas del análisis.

    Args:
        resultados: Dict de estadísticas por ciudad.
        deltas:     Dict de imágenes delta S2.
        output_dir: Directorio de salida.
    """
    BG    = '#1a1a2e'
    PANEL = '#16213e'
    W     = 'white'
    ciudades  = ['Maiquetía', 'Catia La Mar', 'La Guaira']
    cols_c    = ['#00BFFF', '#FFD700', '#FF4500']

    # ── Gráfica 1: Comparación metodológica ──
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.patch.set_facecolor(BG)

    x  = np.arange(len(ciudades))
    w  = 0.28

    sar_vals = [resultados[c]['sar_afect_ha']   for c in ciudades]
    s2_vals  = [resultados[c]['s2_afect_ha']    for c in ciudades]
    fus_vals = [sum(resultados[c]['fusion_d'][i] for i in range(1,5))
                for c in ciudades]
    urb_vals = [resultados[c]['urbano_ha']       for c in ciudades]

    for ax, (vals, label, col, titulo) in zip(axes, [
        (sar_vals, 'SAR (521 ha)', '#3498db', 'Área SAR afectada (ha)'),
        (s2_vals,  'S2 (1.671 ha)', '#2ecc71', 'Área S2 afectada (ha)'),
        (fus_vals, 'Fusión D1-D4', '#9b59b6', 'Área Fusión afectada (ha)'),
    ]):
        ax.set_facecolor(PANEL)
        bars = ax.bar(x, vals, 0.6, color=col, alpha=0.88)
        for bar, v, u in zip(bars, vals, urb_vals):
            ax.text(bar.get_x()+bar.get_width()/2, v+5,
                    f'{v:.0f} ha\n({v/u*100:.1f}%)',
                    ha='center', va='bottom', color=W, fontsize=8)
        ax.set_xticks(x)
        ax.set_xticklabels(ciudades, color=W, fontsize=9, rotation=10)
        ax.set_ylabel('Área (ha)', color=W, fontsize=9)
        ax.set_title(titulo, color=W, fontsize=10, fontweight='bold')
        ax.tick_params(colors=W)
        for sp in ax.spines.values(): sp.set_color('#444')
        ax.yaxis.grid(True, color='#333', lw=0.5)
        ax.set_axisbelow(True)

    fig.suptitle(
        'Comparación Metodológica — SAR vs S2 vs Fusión\n'
        'Terremoto Mw 7.5 · La Guaira · Venezuela · 24 Jun 2026',
        color=W, fontsize=12, fontweight='bold', y=1.02)
    plt.tight_layout()
    path1 = os.path.join(output_dir, 'fig1_comparacion_metodologica.png')
    plt.savefig(path1, dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close()
    print(f"✅ Figura 1 guardada: {path1}")

    # ── Gráfica 2: Clasificación fusión D0-D4 ──
    fig, ax = plt.subplots(figsize=(10, 5))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(PANEL)

    niveles   = ['D0\nSin daño', 'D1\nLeve', 'D2\nModerado',
                 'D3\nSevero',   'D4\nDestrucción']
    cols_niv  = ['#2ecc71', '#f1c40f', '#e67e22', '#e74c3c', '#8e44ad']
    ww        = 0.15

    for d_idx, (nivel, col) in enumerate(zip(niveles, cols_niv)):
        vals   = [resultados[c]['fusion_d'].get(d_idx, 0) for c in ciudades]
        offset = (d_idx - 2) * ww
        ax.bar(x + offset, vals, ww, label=nivel, color=col, alpha=0.88)

    ax.set_xticks(x)
    ax.set_xticklabels(ciudades, color=W, fontsize=10)
    ax.set_ylabel('Área (ha)', color=W, fontsize=10)
    ax.set_title('Clasificación Combinada SAR+S2 por Nivel de Daño y Ciudad',
                 color=W, fontsize=11, fontweight='bold')
    ax.tick_params(colors=W)
    ax.legend(fontsize=8, facecolor=BG, labelcolor=W, framealpha=0.8)
    for sp in ax.spines.values(): sp.set_color('#444')
    ax.yaxis.grid(True, color='#333', lw=0.5)
    ax.set_axisbelow(True)

    plt.tight_layout()
    path2 = os.path.join(output_dir, 'fig2_fusion_D0D4.png')
    plt.savefig(path2, dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close()
    print(f"✅ Figura 2 guardada: {path2}")

    print(f"\n✅ Gráficas guardadas en: {output_dir}/")


# ─────────────────────────────────────────────────────────────────────────────
# 10. EXPORTACIÓN A GOOGLE DRIVE
# ─────────────────────────────────────────────────────────────────────────────

def exportar_geotiffs(damage_index, mapa_sar, danio_optico,
                       fusion, roi, carpeta='GEE_LaGuaira_Terremoto2026'):
    """
    Exportar productos GeoTIFF a Google Drive.

    Args:
        damage_index:  Índice de Daño SAR continuo.
        mapa_sar:      Clasificación SAR (3 clases).
        danio_optico:  Clasificación óptica S2.
        fusion:        Clasificación combinada D0-D4.
        roi:           Geometría EE del área de estudio.
        carpeta:       Nombre de la carpeta en Google Drive.
    """
    productos = {
        'laguaira_01_SAR_damage_index':      damage_index.toFloat(),
        'laguaira_02_SAR_classified_3class': mapa_sar.toFloat(),
        'laguaira_03_S2_dNDBI_classified':   danio_optico.toFloat(),
        'laguaira_04_fusion_SAR_S2_5levels': fusion.toFloat(),
    }

    print(f"\n📤 Exportando a Google Drive — carpeta: {carpeta}")
    tareas = {}
    for nombre, img in productos.items():
        task = ee.batch.Export.image.toDrive(
            image=img,
            description=nombre,
            folder=carpeta,
            fileNamePrefix=nombre,
            region=roi,
            scale=10,
            crs='EPSG:4326',
            maxPixels=1e13
        )
        task.start()
        tareas[nombre] = task
        print(f"   ▶️  {nombre}")

    print(f"\n✅ {len(tareas)} exportaciones iniciadas")
    print("   Verificar en: code.earthengine.google.com → Tasks")
    return tareas


# ─────────────────────────────────────────────────────────────────────────────
# 11. PIPELINE PRINCIPAL
# ─────────────────────────────────────────────────────────────────────────────

def ejecutar_analisis_completo(exportar=True, generar_mapa=True):
    """
    Pipeline completo de análisis de daños sísmicos.

    Args:
        exportar:      Si True, exporta GeoTIFFs a Google Drive.
        generar_mapa:  Si True, genera mapa interactivo folium.

    Returns:
        dict: Todos los productos del análisis.
    """
    print("=" * 70)
    print("ANÁLISIS MULTISENSOR DE DAÑOS SÍSMICOS")
    print("Terremoto Mw 7.5 — La Guaira, Venezuela — 24 Jun 2026")
    print("MSc. Diego Camilo Martínez | Mg. Raúl Alfonso Camacho")
    print("=" * 70)

    # 0. Inicializar GEE
    inicializar_gee()

    # 1. Áreas de estudio
    rois = definir_rois()
    roi  = rois['total']

    # 2. Máscara urbana
    mascara_urbana = crear_mascara_urbana(roi)

    # 3. Sentinel-1 SAR
    print("\n── SENTINEL-1 SAR ──")
    s1_pre_asc, s1_pre_desc, s1_post_asc, s1_post_desc = cargar_sentinel1(roi)
    damage_index, mapa_sar, stats_DI, diffs = calcular_indice_danio(
        s1_pre_asc, s1_pre_desc,
        s1_post_asc, s1_post_desc,
        roi, mascara_urbana
    )

    # 4. Sentinel-2 óptico
    print("\n── SENTINEL-2 MSI ──")
    img_pre, imgs_post = cargar_sentinel2(roi)
    delta_post3, danio_optico, idx_posts, deltas = calcular_deltas_s2(
        img_pre, imgs_post, roi, mascara_urbana
    )

    # 5. Fusión SAR + S2
    print("\n── FUSIÓN SAR + S2 ──")
    fusion = fusionar_sar_s2(mapa_sar, danio_optico, mascara_urbana)

    # 6. Estadísticas por ciudad
    print("\n── ESTADÍSTICAS POR CIUDAD ──")
    resultados = calcular_estadisticas_ciudad(
        mapa_sar, danio_optico, fusion, mascara_urbana, rois
    )

    # 7. Gráficas
    print("\n── GRÁFICAS ──")
    generar_graficas(resultados, deltas)

    # 8. Mapa interactivo
    mapa = None
    if generar_mapa:
        print("\n── MAPA INTERACTIVO ──")
        mapa = crear_mapa_interactivo(
            damage_index, mapa_sar, fusion,
            rois, U_SAR_MODERADO, U_SAR_DESTRUIDO
        )
        print("✅ Mapa interactivo creado — mostrar con: mapa")

    # 9. Exportar GeoTIFFs
    tareas = None
    if exportar:
        print("\n── EXPORTACIÓN ──")
        tareas = exportar_geotiffs(
            damage_index, mapa_sar, danio_optico, fusion, roi
        )

    print("\n" + "=" * 70)
    print("✅ ANÁLISIS COMPLETADO")
    print("=" * 70)

    return {
        'rois':           rois,
        'mascara_urbana': mascara_urbana,
        'damage_index':   damage_index,
        'mapa_sar':       mapa_sar,
        'danio_optico':   danio_optico,
        'fusion':         fusion,
        'resultados':     resultados,
        'mapa':           mapa,
        'tareas':         tareas,
    }


# ─────────────────────────────────────────────────────────────────────────────
# PUNTO DE ENTRADA
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    # Ejecutar análisis completo
    # Cambiar exportar=False para correr sin exportar a Drive
    productos = ejecutar_analisis_completo(
        exportar=True,
        generar_mapa=True
    )
