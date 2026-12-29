# Aprendizaje estadístico: Lasso

**Unidad 6 del temario** · **Notas de Clase: cap. 11, §11.1 a §11.3**

Precios de vivienda en la Ciudad de México: limpieza, mapas, MCO, Lasso y validación cruzada.

Punto de interés: con 6 regresores y más de 20 mil anuncios, la penalización óptima es casi cero; con 209
regresores y 600 anuncios, MCO se desploma fuera de la muestra y Lasso no. Aun así, Lasso sólo le gana al
modelo simple cuando hay más datos: con 600 empata, con 3,000 gana siempre.

## Cuaderno y datos

`Lasso_Inmuebles.ipynb`. `Ventas.csv.gz`: anuncios de venta de un portal inmobiliario, mayo de 2020. Elaboración propia de Benjamín Oliva.
Se quitaron el título, la descripción, la liga y la dirección de cada anuncio.

## Referencias

[Tibshirani (1996)](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
