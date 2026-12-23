# Logit como clasificador

**Unidad 6 del temario** · **Notas de Clase: caps. 7 y 11, §11.5**

El logit del capítulo 7, evaluado por su capacidad de clasificar carpetas de investigación de la CDMX: umbral, detección
y precisión, curva ROC, clases desbalanceadas y desempeño cuatro años después.

Punto de interés: el modelo aprende cómo se **clasifican y denuncian** los delitos, no quién los comete.

## Cuaderno y datos

`Logit_Delitos.ipynb`.

* `carpetas_2019_2023.csv.gz`: dos categorías de delito, personas adultas, sin fecha ni identificador, edad en grupos de cinco
  años y ubicación redondeada a cerca de un kilómetro.
* `delitos_por_mes.csv`: conteos mensuales por categoría.

Fuente: Fiscalía General de Justicia de la CDMX, datos abiertos. Los microdatos completos no se redistribuyen aquí: contienen
fecha, hora y lugar de hechos que podrían identificar a las víctimas.

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
