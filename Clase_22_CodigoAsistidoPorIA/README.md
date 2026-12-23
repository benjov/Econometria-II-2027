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

## Calendario transversal sugerido

| Semana aprox. | Se cubre en clase | Actividad |
|:--:|---|---|
| 1 | Presentación del curso, `Clase_00` | `00_Flujo_de_trabajo` |
| 2–3 | Regresión lineal, `Clase_01` | `01_Escribir_con_especificacion` |
| 4–5 | Variables instrumentales, `Clase_02` | `03_Explicar_y_optimizar` *(explicar)* |
| 6–7 | Datos panel, `Clase_04` | `02_Depurar` *(bugs 02 y 04)* |
| 6–7 | Datos panel, `Clase_04` | `03_Explicar_y_optimizar` *(optimizar)* |
| 6–7 | Datos panel, `Clase_04` | `07_Datos_y_visualizacion` |
| 9–10 | Elección binaria, `Clase_05` | `02_Depurar` *(bugs 01 y 03)* |
| 9–10 | Elección binaria, `Clase_05` | `04_Verificar_resultados` *(catálogo)* |
| con inferencia causal | Diferencia en diferencias, `Clase_11` | `04_Verificar_resultados` *(réplica)* |
| con inferencia causal | Diferencia en diferencias, `Clase_11` | `05_Reproducibilidad` |
| 14 en adelante | — | [`Proyecto_Final/`](../Proyecto_Final/), en la raíz del repositorio |

Las semanas son orientativas y se ajustan al avance real del curso. Las dos actividades que usan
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

Las siete actividades sostienen una sola tesis, que conviene enunciar de una vez:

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

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia entre temario, notas y código.
