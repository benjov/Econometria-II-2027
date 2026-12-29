# Logit ordinal: el éxito de un videojuego

**Unidad 6 del temario** · **Notas de Clase: cap. 11, §11.5**

Aplicación en **R**: ingresos anuales de videojuegos en cuatro categorías ordenadas, con separación de
entrenamiento y prueba. `App_AB/` contiene una aplicación Shiny que simula cambios en las características.

Punto de interés: el modelo se estima con 5 % de los juegos de la categoría más baja. Es muestreo según
la variable dependiente: los cortes y las probabilidades **no** corresponden a la población (ver `Clase_07_LogitOrdinal`).

**Segunda advertencia:** el ingreso es una estimación de la fuente, casi idéntica a 19 × precio × reseñas. Usar el precio y las
reseñas como regresores es circular; el documento lo señala.

## Archivos

* `Logit_Ordinal_Videojuegos.Rmd` y `Datos_SEL.csv` (elaboración propia de Benjamín Oliva, con información de [games-stats.com](https://games-stats.com/) de 2021).
* `App_AB/SimulApp.rmd`: se ejecuta con `rmarkdown::run("SimulApp.rmd")`.

## Referencias

[McCullagh (1980)](https://doi.org/10.1111/j.2517-6161.1980.tb01109.x).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
