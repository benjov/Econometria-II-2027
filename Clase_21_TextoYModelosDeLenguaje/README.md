# Texto y modelos de lenguaje

**Unidad 6 del temario** · **Notas de Clase: cap. 12**

| Archivo | Contenido |
|---|---|
| `01_Texto_Como_Datos.ipynb` | tf-idf y similitud a mano; cuándo cambió el lenguaje de Banxico; cómo evaluar un clasificador de texto cuando importa el tiempo |
| `02_Medir_Con_Un_Instrumento_Imperfecto.ipynb` | Sesgo y corrección con muestra validada: simulación y comunicados reales |
| `guia_etiquetado.md` y `oraciones_para_validar.csv` | Actividad en equipo: etiquetar a mano y evaluar un instrumento: un modelo de lenguaje o, sin IA, un diccionario |

**No se necesita ninguna cuenta ni clave** para correr los cuadernos.

## Datos

`comunicados.csv`: los 73 comunicados de política monetaria del Banco de México de febrero de 2018 a
diciembre de 2026, descargados de su sitio con `descarga_banxico.py`. `muestra_oraciones.py` hace el sorteo de las 120 oraciones.

## Referencias

[Spärck Jones (1972)](https://doi.org/10.1108/eb026526);
[Gentzkow, Kelly y Taddy (2019)](https://doi.org/10.1257/jel.20181020);
[Ludwig, Mullainathan y Rambachan (2025)](https://arxiv.org/abs/2412.07031);
[Egami et al. (2023)](https://arxiv.org/abs/2306.04746);
[Angelopoulos et al. (2023)](https://doi.org/10.1126/science.adi6000);
[Jurafsky y Martin (2026)](https://web.stanford.edu/~jurafsky/slp3/).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
