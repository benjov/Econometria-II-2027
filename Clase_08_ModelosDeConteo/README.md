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

`FERTIL2.DTA` — mujeres en Botsuana, Wooldridge.

## Referencias

Wooldridge (2010), cap. 18.

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
