# Regresión lineal por Mínimos Cuadrados Ordinarios

**Unidad 1 del temario** · **Notas de Clase: caps. 1 y 2**

Estimación del modelo lineal clásico sobre la **función de costos de la industria
eléctrica** de Nerlove (1963), que es la aplicación canónica del capítulo 2 de las notas.

La forma funcional se deriva de una Cobb-Douglas y del problema dual de minimización de costos,
por lo que resulta lineal en logaritmos. Puntos de interés: interpretación de los coeficientes
como elasticidades, la medida de rendimientos a escala como `1/β₂`, y la restricción de
homogeneidad de grado uno en los precios de los factores, `β₃ + β₄ + β₅ = 1`, contrastable con
una prueba F.

## Cuadernos

| Cuaderno | Notas | Contenido |
|---|:--:|---|
| `Regresion_Lineal.ipynb` | §2.7 | MCO sobre la función de costos: estimación, bondad de ajuste, inferencia |
| `Variable_Omitida_Y_DAG.ipynb` | §1.9 y cap. 2 | Qué se controla y qué no: confusor, mediador y colisionador; sesgo por variable omitida; errores agrupados. Datos simulados |
| `MCG_Heterocedasticidad.ipynb` | §4.3 | Mínimos Cuadrados Generalizados (se puede dejar para la unidad 2) |

### `MCG_Heterocedasticidad.ipynb`

Los mismos datos de Nerlove presentan heterocedasticidad ligada al tamaño de la empresa
—Breusch-Pagan y White la rechazan de manera contundente, y la varianza del grupo de
empresas más pequeñas es **34 veces** la del grupo más preciso—. El cuaderno la modela con
la misma agrupación que usó Nerlove para estimar por separado —cinco grupos de 29 empresas
ordenadas por producto—, suponiendo varianza constante dentro de cada grupo: un MCG factible.

Lo que muestra, y que suele confundirse:

| | Corrige el punto estimado | Corrige la inferencia | Requiere modelar $\Omega$ |
|---|:--:|:--:|:--:|
| MCO | — | — | no |
| MCO + errores robustos | no | **sí** | no |
| MCG factible | **sí** (eficiencia) | **sí** | sí |

El error estándar robusto es casi el **doble** del clásico (0.033 contra 0.018): la
inferencia de MCO era inválida. Y MCG mueve además el punto estimado, llevando las
economías de escala de 1.39 a 1.25 — lo que sugiere que la forma Cobb-Douglas no ajusta
igual en todo el rango de tamaños, que es justo la crítica que llevó a Christensen y
Greene (1976) a la forma translogarítmica.

### `Variable_Omitida_Y_DAG.ipynb`

La misma regresión en tres mundos donde el efecto verdadero es 0.5. Controlar por $X$ corrige al confusor (de 1.00 a
0.50), cambia la pregunta con el mediador (0.20) e invierte el signo con el colisionador (−0.25). En los tres casos $X$ es
significativa y el $R^2$ sube: los datos no dicen cuál es cuál. Cierra con errores agrupados: si un programa se asigna
por escuela, los errores clásicos «encuentran» un efecto inexistente en más de 40 % de las muestras.

## Datos

`nerlove63.dta` — 145 empresas eléctricas de Estados Unidos, 1955.

## Referencias

[Nerlove (1963)](https://econbiz.de/Record/measurement-in-economics-studies-in-mathematical-economics-and-econometrics-in-memory-of-yehuda-grunfeld-christ-carl/10000585357);
[Christensen y Greene (1976)](https://doi.org/10.1086/260470);
[White (1980)](https://doi.org/10.2307/1912934);
[MacKinnon y White (1985)](https://doi.org/10.1016/0304-4076%2885%2990158-7);
[Breusch y Pagan (1979)](https://doi.org/10.2307/1911963);
[Pearl (1995)](https://doi.org/10.1093/biomet/82.4.669).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
