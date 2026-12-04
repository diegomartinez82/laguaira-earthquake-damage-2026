# ¿Cuánto daño ven realmente los satélites gratuitos?

**Control de ruido y validación edificio por edificio tras el terremoto de 2026 en La Guaira, Venezuela**

Diego Camilo Martínez ([ORCID 0000-0001-8382-2293](https://orcid.org/0000-0001-8382-2293)) · Artículo versión 1.0 · Código v2 · diciembre de 2026 · Preprint no arbitrado

📄 Artículo completo: [`docs/Martinez_2026_danos_sismicos_La_Guaira.pdf`](docs/Martinez_2026_danos_sismicos_La_Guaira.pdf) · DOI: [10.5281/zenodo.24837827](https://doi.org/10.5281/zenodo.24837827)

---

## Resumen

El 24 de junio de 2026 un doblete sísmico (Mw 7,2 y 7,5) afectó la costa central de Venezuela. Este repositorio contiene el código y los datos derivados con los que se evalúa qué parte del daño en edificios de la franja costera del estado La Guaira (Maiquetía, Catia La Mar y La Guaira–Caraballeda) puede detectarse con **Sentinel-1** y **Sentinel-2**, usando un protocolo con **control de ruido** y una **validación edificio por edificio** frente a la cartografía de daños de **Copernicus EMS (EMSR884)**.

Resultados principales:

| | Sentinel-1 (día +1) | Sentinel-2 (día +28) |
|---|---|---|
| Edificios destruidos detectados | 39,3 % | 24,5 % |
| Edificios sin daño marcados (falsas alarmas) | 4,8 % | 4,0 % |
| AUC, destruidos frente a sin daño | 0,69 (pareada; IC 95 %: 0,66–0,72) | 0,74 (0,71–0,76) |

- Los edificios marcados por **ambos sensores** tienen una precisión del 34 %, frente a una prevalencia del 1,8 %.
- Sin control de ruido, los umbrales por percentiles del propio evento **sobreestiman el área dañada unas 50 veces**.

## Estructura

```
├── notebooks/
│   └── danos_sismicos_LaGuaira_v2.ipynb   Análisis completo (celdas 0–6)
├── data/
│   ├── validacion_EMSR884_AOI12.csv        Valores SAR y S2 por edificio + grado de daño EMS
│   ├── EMSR884_AOI12_puntos_dano.csv       Puntos de daño de Copernicus EMS (AOI 12)
│   └── EMSR884_AOI12_area_analizada.geojson  Área analizada por EMS
├── figuras/                                Figuras 1–4 y tabla de AUC del artículo
├── docs/                                   Artículo en PDF
└── requirements.txt
```

## Cómo reproducir

1. Abre `notebooks/danos_sismicos_LaGuaira_v2.ipynb` en Google Colab (o en Jupyter).
2. En la celda 0, cambia `project=` por tu proyecto de Google Earth Engine.
3. Ejecuta las celdas en orden (0 → 6). Las celdas 0 a 5 usan Earth Engine; la celda 6 solo necesita `data/validacion_EMSR884_AOI12.csv` y puede ejecutarse por separado para reproducir las tablas y figuras del artículo.

## Datos de terceros

- **Sentinel-1 y Sentinel-2** (Copernicus / ESA), **Open Buildings v3** (Google) y **GHS-BUILT-S R2023A** (JRC), vía Google Earth Engine.
- **Copernicus EMS, activación EMSR884**, AOI 12, *Grading Monitoring 1* v2 — © Unión Europea, Copernicus Emergency Management Service. Los archivos de `data/` derivados de EMS se redistribuyen con fines de investigación citando la fuente: <https://mapping.emergency.copernicus.eu/activations/EMSR884/>.

## Nota sobre cifras oficiales

Las cifras oficiales de víctimas y daños de este evento no han sido verificadas de forma independiente y no se usan como referencia. La validación se apoya exclusivamente en la cartografía de Copernicus EMS.

## Cita

Martínez, D. C. (2026). ¿Cuánto daño ven realmente los satélites gratuitos? Control de ruido y validación edificio por edificio tras el terremoto de 2026 en La Guaira, Venezuela (versión 1.0) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.24837827

## Licencia

Código bajo licencia MIT. Texto, figuras y datos derivados bajo CC BY 4.0, salvo los datos de terceros, que conservan sus licencias originales.
