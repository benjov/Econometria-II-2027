# Modelos de conteo: regresión Poisson

**Unidad 4 del temario** · **Notas de Clase: cap. 7**

Determinantes del número de hijos en Botsuana con los datos FERTIL2.

Puntos de interés: la interpretación de los coeficientes como **semielasticidades**, y que
la varianza no sea igual a la media. Aquí hay **sub**dispersión (cociente de 0.75): los estimadores puntuales siguen siendo
consistentes, pero los errores estándar de Poisson quedan mal, de ahí los robustos. Si hubiera sobredispersión, una
alternativa sería el modelo binomial negativo, que el cuaderno no estima. También se compara con MCO, que
predice un número negativo de hijos en 368 de 4,358 casos.

**Pruebas y cierre.** Prueba de Cameron y Trivedi, Wald robusta y RESET. La media no está del todo bien especificada, y se muestra cuánto cambia la
respuesta con modelos más flexibles.

## Cuaderno

`Poisson_Regress.ipynb`

## Datos

`FERTIL2.DTA` — mujeres en Botsuana, [encuesta de salud familiar de 1988](https://dhsprogram.com/publications/publication-FR3-DHS-Final-Reports.cfm).

## Referencias

[Cameron y Trivedi (1990)](https://doi.org/10.1016/0304-4076%2890%2990014-K);
[Gourieroux, Monfort y Trognon (1984)](https://doi.org/10.2307/1913472);
[Ramsey (1969)](https://doi.org/10.1111/j.2517-6161.1969.tb00796.x);
[Wooldridge (2010)](https://mitpress.mit.edu/9780262232586/econometric-analysis-of-cross-section-and-panel-data/), cap. 18.

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
