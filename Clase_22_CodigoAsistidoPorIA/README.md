# Código asistido por Inteligencia Artificial

**Actividad transversal**: no se imparte como bloque

---

## Cómo se usa esta carpeta

Este material **no se imparte seguido**: no tiene sentido hablar de herramientas sin problemas
econométricos sobre los que aplicarlas.

Cada subcarpeta es una actividad que **se hace la semana en que se cubre el tema
econométrico correspondiente**, sobre los datos de ese tema. La actividad de depuración
en panel se hace cuando se está viendo panel; la de verificación cuando se está viendo
diferencia en diferencias.

A diferencia del resto del repositorio, este material **no tiene respaldo en las Notas
de Clase**: no es teoría econométrica, es práctica de trabajo. Las notas se citan
constantemente, pero el contenido es propio de esta carpeta.

## ¿Hay que usar IA?

**No.** Usarla es opcional en todo el curso y no usarla no resta puntos. Lo que se aprende aquí es a
especificar, verificar y reproducir, y eso hace falta con cualquier código: el propio, el de un
compañero o el de un asistente.

* Donde una actividad propone consultar a un asistente, indica una **ruta equivalente**: un compañero
  que no conozca la solución, o la documentación. Se entrega y se califica lo mismo.
* Los errores y las respuestas por auditar **ya están escritos** en los cuadernos.
* Quien use IA lo declara y responde por el resultado igual que quien no la usó.

## Calendario transversal

| Semana | Se cubre en clase | Actividad |
|:--:|---|---|
| 1 | Presentación del curso, `Clase_00` | `00_Flujo_de_trabajo` |
| 1 | Regresión lineal, `Clase_01` | `01_Escribir_con_especificacion` |
| 2 | Variables instrumentales, `Clase_02` | `02_Depurar` *(bug 02)* y `03_Explicar_y_optimizar` *(explicar)* |
| 4 | Panel: efectos fijos, `Clase_04` | `02_Depurar` *(bug 04)* y `07_Datos_y_visualizacion` |
| 5 | Panel: inferencia, `Clase_04` | `03_Explicar_y_optimizar` *(optimizar)* |
| 6 | Logit y probit, `Clase_05` | `02_Depurar` *(bugs 01 y 03)* y `04_Verificar_resultados` *(catálogo)* |
| 10 | Diferencia en diferencias, `Clase_11` | `04_Verificar_resultados` *(réplica)* y `05_Reproducibilidad` |
| 10 a 16 | — | [`Proyecto_Final/`](../Proyecto_Final/), en la raíz del repositorio |

Las semanas son las del [programa](../Notas/Programa_Econometria_II.pdf) y se ajustan al avance real del curso. No hay carpeta `06_`. Las dos actividades que usan
Card y Krueger (1994) conviene hacerlas **antes del proyecto final**, cuya rúbrica exige verificación
y reproducibilidad.

## Las actividades

| Carpeta | Qué se hace | Datos que usa |
|---|---|---|
| [`00_Flujo_de_trabajo/`](00_Flujo_de_trabajo/) | Dejar el ambiente en un estado conocido y saber leerlo | — |
| [`01_Escribir_con_especificacion/`](01_Escribir_con_especificacion/) | De la ficha de especificación al código. Réplica de Nerlove (1963) | `Clase_01` |
| [`02_Depurar/`](02_Depurar/) | Cuatro errores que **corren sin fallar** y dan un número equivocado | `Clase_02`, `04`, `05` |
| [`03_Explicar_y_optimizar/`](03_Explicar_y_optimizar/) | Explicar 2SLS matricial; medir antes de optimizar | `Clase_02`, `04` |
| [`04_Verificar_resultados/`](04_Verificar_resultados/) | Réplica de Card y Krueger (1994) y catálogo de errores que no fallan | `Clase_11`, `04`, `05` |
| [`05_Reproducibilidad/`](05_Reproducibilidad/) | Semillas, ambiente declarado y la lista de verificación de entrega | `Clase_11` |
| [`07_Datos_y_visualizacion/`](07_Datos_y_visualizacion/) | Del archivo crudo al cuadro y la figura que se entregan | `Clase_04` |

La guía, la rúbrica y la plantilla del **proyecto final** están en
[`Proyecto_Final/`](../Proyecto_Final/): el
proyecto es una evaluación del curso completo, no una actividad de esta carpeta.

## Requisitos

```bash
pip install -r requirements.txt
```

Después, abrir `00_Flujo_de_trabajo/Verificar_Ambiente.ipynb` y ejecutar todas sus celdas:
comprueba versiones y que los datos del curso estén en su lugar.

Todos los cuadernos se abren **desde su propia carpeta** y leen los datos con rutas
relativas al repositorio (`../../Clase_04_DatosPanel/wage_panel.csv`), de modo que basta
con haber clonado el repositorio completo.

No requieren `linearmodels` ni `scikit-learn`: bastan `numpy`, `pandas`, `statsmodels`,
`scipy` y `matplotlib`.

Los cuadernos vienen **con sus salidas ya ejecutadas**, para poder leerlos sin correrlos.
Los de `02_Depurar` terminan con una celda vacía donde va la corrección del alumno.

---

## El hilo conductor

Las actividades sostienen una sola tesis, que conviene enunciar de una vez:

> **Un asistente de IA es un buen programador y no es economista.** Escribe código
> correcto con facilidad. No sabe qué signo espera la teoría, ni a qué nivel se agrupan
> los errores estándar en este diseño, ni si el control que le pedimos es un confusor o
> un mediador. Esas decisiones son el contenido del curso, y son las que deciden si el
> número que sale sirve para algo.

De ahí la elección de diseño del material: **ningún error de estas actividades produce
un mensaje de error**. Los de sintaxis no valen la pena — se resuelven en un intento y
no enseñan nada. Los ocho casos aquí reunidos corren, imprimen tablas de aspecto normal
y entregan cifras equivocadas.

Y de ahí también la pregunta que organiza la evaluación de todo el material:

> La verificación no es **«¿corrió?»** sino **«¿tiene la propiedad matemática que debía
> tener?»** — y saber cuál es esa propiedad es trabajo del economista.

Casi todo objeto econométrico trae una identidad comprobable en dos líneas de código:
una variable centrada por grupo tiene media cero dentro de cada grupo; los residuales
de MCO con constante suman cero; las probabilidades ajustadas de un logit caen en
(0,1); una matriz de proyección es idempotente; los pesos de un control sintético son
no negativos y suman uno. El cuadro completo está en
[`05_Reproducibilidad/lista_de_verificacion.md`](05_Reproducibilidad/lista_de_verificacion.md).

### Un resultado que salió al revés de lo esperado

Vale registrarlo, porque es buen material de discusión y porque muestra que las
actividades se construyeron corriendo el código y no razonándolo:

- **Agrupar errores estándar no siempre los agranda.** En el DiD de Card y Krueger,
  agrupar por establecimiento reduce el error estándar de la interacción (1.73 → 1.34) y
  aumenta el de `tratado` (1.22 → 1.48). La dirección depende de si el regresor varía
  dentro o entre conglomerados.

## Referencias

[Nerlove (1963)](https://econbiz.de/Record/measurement-in-economics-studies-in-mathematical-economics-and-econometrics-in-memory-of-yehuda-grunfeld-christ-carl/10000585357);
[Mroz (1987)](https://doi.org/10.2307/1911029);
[Acemoglu, Johnson y Robinson (2001)](https://doi.org/10.1257/aer.91.5.1369);
[Vella y Verbeek (1998)](https://doi.org/10.1002/%28SICI%291099-1255%28199803/04%2913:2%3C163::AID-JAE460%3E3.0.CO;2-Y);
[Card y Krueger (1994)](https://davidcard.berkeley.edu/papers/njmin-aer.pdf);
[Staiger y Stock (1997)](https://doi.org/10.2307/2171753);
[Bertrand, Duflo y Mullainathan (2004)](https://doi.org/10.1162/003355304772839588).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia entre temario, notas y código.
