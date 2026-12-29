# Agrupamiento y componentes principales

**Unidad 6 del temario** · **Notas de Clase: cap. 11, §11.4**

| Carpeta | Contenido | Pregunta que deja |
|---|---|---|
| `01_ComponentesPrincipales/` | La idea con dos variables; PCA sobre textos convertidos en vectores | ¿Cuánta información se pierde al proyectar? |
| `02_Clientes/` | Segmentación de clientes de un supermercado | ¿Para qué sirve un segmento? |
| `03_Paises/` | Agrupamiento jerárquico de países por indicadores sociales | ¿Cambian los grupos con el método? |
| `04_Defunciones/` | K-medias con defunciones por COVID-19 en México | ¿Son grupos, o es la unidad de medida? |
| `05_Acciones/` | Cuatro formas de agrupar series de tiempo | ¿Son grupos o son tendencias? |
| `06_NodosPML/` | Precios de electricidad por nodo en México | ¿Los grupos coinciden con la geografía? |

## Origen de los materiales

Los datos de `02` y `03` se publicaron en Kaggle (ligas en cada cuaderno). Los datos de `04` son de la [Secretaría de Salud](https://www.gob.mx/salud/documentos/datos-abiertos-bases-historicas-direccion-general-de-epidemiologia) y los de `06`, del
[CENACE](https://www.cenace.gob.mx/Paginas/SIM/Reportes/PreEnerServConMDA.aspx). Los precios de `05` son de [Yahoo Finance](https://finance.yahoo.com/):
`Descargar_Precios_Yahoo.ipynb` enseña a obtenerlos, revisarlos y actualizarlos desde Python.

## Referencias

[Pearson (1901)](https://doi.org/10.1080/14786440109462720);
[Hotelling (1933)](https://doi.org/10.1037/h0070888);
[MacQueen (1967)](https://projecteuclid.org/proceedings/berkeley-symposium-on-mathematical-statistics-and-probability/Proceedings-of-the-Fifth-Berkeley-Symposium-on-Mathematical-Statistics-and/Chapter/Some-methods-for-classification-and-analysis-of-multivariate-observations/bsmsp/1200512992);
[Ward (1963)](https://doi.org/10.1080/01621459.1963.10500845);
[Rousseeuw (1987)](https://doi.org/10.1016/0377-0427%2887%2990125-7);
[Hubert y Arabie (1985)](https://doi.org/10.1007/BF01908075);
[Sakoe y Chiba (1978)](https://doi.org/10.1109/TASSP.1978.1163055).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
