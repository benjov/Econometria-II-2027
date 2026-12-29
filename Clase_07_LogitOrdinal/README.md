# Logit y probit ordinal

**Unidad 4 del temario** · **Notas de Clase: caps. 7 y 11**

Clasificación de videojuegos para PC a partir de sus etiquetas de Steam, con un modelo de
respuesta ordenada sobre categorías de ingreso.

Es el cuaderno que enlaza la econometría con el aprendizaje estadístico: incluye separación entre
conjuntos de entrenamiento y prueba, matriz de confusión y reducción de dimensionalidad. Por eso
corresponde tanto al capítulo 7 (el modelo) como al 11 (la evaluación predictiva).

Puntos de interés: los umbrales y por qué el vector de regresores no lleva término constante, y
que el signo del efecto marginal sobre las **categorías intermedias es ambiguo**.

**Pruebas y cierre.** Prueba conjunta de las etiquetas, prueba de Brant (el supuesto de un solo $\beta$ **se rechaza**) y evaluación fuera de la muestra.

## Cuaderno

`Estimacion_OrdinalLogit.ipynb`

## Datos

`Datos.csv` — videojuegos con sus etiquetas e ingresos. Elaboración propia de Benjamín Oliva, con información de [games-stats.com](https://games-stats.com/) de 2021.
El archivo `OLM_01_model.pkl` lo genera el propio cuaderno y no se versiona.

## Referencias

[McCullagh (1980)](https://doi.org/10.1111/j.2517-6161.1980.tb01109.x);
[Brant (1990)](https://doi.org/10.2307/2532457);
[Greene (2012)](https://pages.stern.nyu.edu/~wgreene/Text/econometricanalysis.htm), cap. 18.

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
