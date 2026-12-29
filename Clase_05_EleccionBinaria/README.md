# Modelos de elección binaria: probabilidad lineal, logit y probit

**Unidad 4 del temario** · **Notas de Clase: caps. 6 y 7, §7.1**

Estimación de la participación laboral de mujeres casadas con los datos de Mroz.

El cuaderno estima un **probit** y se concentra en la diferencia entre los coeficientes y los
**efectos marginales**: el cambio discreto en la probabilidad para las variables dicotómicas
(`wc`, `hc`), evaluado en la media; las probabilidades predichas según el número de hijos
pequeños; y el efecto marginal promedio que reporta `get_margeff`.

La última sección compara el probit con el **logit** y el **modelo de probabilidad lineal**: los
coeficientes difieren por la escala del error (los del logit son unas 1.65 veces los del probit) y los
efectos marginales promedio casi coinciden. El modelo lineal predice probabilidades fuera de [0, 1]
en 15 de 753 casos. El ejercicio de aplicación del cap. 7 de las notas profundiza en la comparación.

**Pruebas y cierre.** Razones de verosimilitudes, RESET y clasificación. La prueba de forma descubre que `lwg` se midió de manera distinta según el
resultado, y por eso el modelo que se reporta no la incluye.

## Cuadernos

1. `Maxima_Verosimilitud.ipynb` (cap. 6): el probit estimado desde cero, las pruebas de Wald, razón de verosimilitudes y multiplicador de
   Lagrange programadas a mano, qué tan seguido se equivocan y qué pasa si la distribución es falsa.
2. `Modelos_Eleccion_Binaria.ipynb` (cap. 7): efectos marginales, comparación de modelos, pruebas y cierre.

## Datos

`Mroz.csv` — 753 mujeres casadas, Panel Study of Income Dynamics, 1975.

## Referencias

[Mroz (1987)](https://doi.org/10.2307/1911029);
[Ramsey (1969)](https://doi.org/10.1111/j.2517-6161.1969.tb00796.x);
[White (1980)](https://doi.org/10.2307/1912934).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
