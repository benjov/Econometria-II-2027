# Modelos de elección binaria: probabilidad lineal, logit y probit

**Unidad 4 del temario** · **Notas de Clase: cap. 7, §7.1**

Estimación de la participación laboral de mujeres casadas con los datos de Mroz.

El cuaderno estima un **probit** y se concentra en la diferencia entre los coeficientes y los
**efectos marginales**: el cambio discreto en la probabilidad para las variables dicotómicas
(`wc`, `hc`), evaluado en la media; las probabilidades predichas según el número de hijos
pequeños; y el efecto marginal promedio que reporta `get_margeff`.

La última sección compara el probit con el **logit** y el **modelo de probabilidad lineal**: los
coeficientes difieren por la escala del error (los del logit son unas 1.65 veces los del probit) y los
efectos marginales promedio casi coinciden. El modelo lineal predice probabilidades fuera de [0, 1]
en 15 de 753 casos. El ejercicio de aplicación del cap. 7 de las notas profundiza en la comparación.

## Cuaderno

`Modelos_Eleccion_Binaria.ipynb`

## Datos

`Mroz.csv` — 753 mujeres casadas, Panel Study of Income Dynamics, 1975.

## Referencias

Mroz (1987).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
