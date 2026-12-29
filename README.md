# Econometría II — Facultad de Economía, UNAM

Material de código del curso de **Econometría II**, semestre **2027-II**.

**Profesores:** Benjamín Oliva · Jésica Tapia · Omar Alfaro

El curso se concentra en la **aplicación**: elegir un método, defender por qué contesta la pregunta y verificar el
resultado. La teoría está en las [Notas de Clase](Notas/), y cada carpeta corresponde a una sección de ellas.

> **Cómo trabajar con este material en tiempos de la IA.** Un asistente puede escribir casi todo el código de este
> repositorio. Lo que se aprende aquí es a **juzgar** si la respuesta es correcta. Por eso muchos cuadernos usan
> datos simulados, donde el resultado verdadero se conoce, piden escribir una predicción antes de correr nada y
> cierran con una respuesta de IA que contiene errores por encontrar.
>
> **Usar IA es opcional.** Todo el curso se puede hacer sin ella y sin perder puntos: las respuestas por auditar ya
> vienen escritas, el código está completo y, donde una actividad propone consultar a un asistente, hay una ruta
> equivalente con un compañero o con la documentación. Quien la use, lo declara y responde por el resultado.

## Temario y materiales

| Unidad | Tema | Notas | Carpetas |
|:--:|---|:--:|---|
| 0 | Herramientas de cómputo | — | [`Clase_00`](Clase_00_IntroduccionPython/) Python · [`Clase_22`](Clase_22_CodigoAsistidoPorIA/) código asistido por IA (transversal) |
| 1 | Repaso: MCO y variables instrumentales | 1 a 3 | [`Clase_01`](Clase_01_RegresionLineal/) · [`Clase_02`](Clase_02_VariablesInstrumentales/) |
| 2 | Sistemas de ecuaciones | 4 | [`Clase_03`](Clase_03_SistemasDeEcuaciones/) |
| 3 | Datos panel | 5 | [`Clase_04`](Clase_04_DatosPanel/) |
| 4 | Modelos no lineales | 6 a 8 | [`Clase_05`](Clase_05_EleccionBinaria/) binaria · [`06`](Clase_06_LogitMultinomial/) multinomial · [`07`](Clase_07_LogitOrdinal/) ordinal · [`08`](Clase_08_ModelosDeConteo/) conteo · [`09`](Clase_09_SeleccionDeMuestra/) selección · [`10`](Clase_10_TruncamientoYCensura/) censura |
| Optativo | Modelos de duración | 10 | [`Clase_23`](Clase_23_ModelosDeDuracion/) reincidencia: Kaplan-Meier, Weibull, Cox y tiempo discreto |
| 5 | Inferencia causal | 9 | [`Clase_11`](Clase_11_DiferenciaEnDiferencias/) diferencia en diferencias · [`12`](Clase_12_ControlSintetico/) control sintético · [`13`](Clase_13_SeleccionEnObservables/) selección en observables · [`14`](Clase_14_RegresionDiscontinua/) regresión discontinua |
| 6 | Aprendizaje estadístico, texto y modelos de lenguaje | 11 y 12 | [`Clase_15`](Clase_15_AprendizajeEstadistico/) Lasso · [`16`](Clase_16_LogitML/) logit clasificador · [`17`](Clase_17_LogitOrdinalML/) logit ordinal en R · [`18`](Clase_18_Agrupamiento/) agrupamiento · [`19`](Clase_19_ArbolesYRedes/) árboles y redes · [`20`](Clase_20_DobleAprendizaje/) doble aprendizaje · [`21`](Clase_21_TextoYModelosDeLenguaje/) texto y modelos de lenguaje |

La guía, la rúbrica y la plantilla del proyecto están en [`Proyecto_Final/`](Proyecto_Final/). La unidad 5 se imparte en
este orden: 13, 11, 14 y 12. Son optativas la 17, la 18, las redes neuronales de la 19 y la 23.

## En qué orden estudiar

**El material es más amplio de lo que cabe en un semestre.** Al inicio se hace un diagnóstico del grupo, y con él se decide por
dónde empezar y hasta qué tema llegar. Lo que no se vea en clase queda como consulta y puede usarse en el trabajo final.

El número de carpeta no siempre es el orden de estudio. Éste es el orden sugerido:

| Orden | Tema | Notas | Cuadernos |
|:--:|---|:--:|---|
| 1 | MCO, DAG y variable omitida | 1 y 2 | [`Regresion_Lineal`](Clase_01_RegresionLineal/Regresion_Lineal.ipynb) · [`Variable_Omitida_Y_DAG`](Clase_01_RegresionLineal/Variable_Omitida_Y_DAG.ipynb) · [`Python_Esencial`](Clase_00_IntroduccionPython/Python_Esencial.ipynb), por su cuenta |
| 2 | Variables instrumentales | 3 | [`Clase_02`](Clase_02_VariablesInstrumentales/) |
| 3 | Sistemas de ecuaciones | 4 | [`SUR_Grunfeld`](Clase_03_SistemasDeEcuaciones/SUR_Grunfeld.ipynb) y [ecuaciones simultáneas](Clase_03_SistemasDeEcuaciones/) · apoyo: [`MCG`](Clase_01_RegresionLineal/MCG_Heterocedasticidad.ipynb) |
| 4 | Datos panel | 5 | [`Clase_04`](Clase_04_DatosPanel/) |
| 5 | Máxima verosimilitud y sus pruebas; logit y probit | 6 y 7 | [`Maxima_Verosimilitud`](Clase_05_EleccionBinaria/Maxima_Verosimilitud.ipynb) · [`Modelos_Eleccion_Binaria`](Clase_05_EleccionBinaria/Modelos_Eleccion_Binaria.ipynb) |
| 6 | Multinomial, ordenado y conteo | 7 | [`06`](Clase_06_LogitMultinomial/) · [`07`](Clase_07_LogitOrdinal/) · [`08`](Clase_08_ModelosDeConteo/) |
| 7 | Censura y selección | 8 | [`09`](Clase_09_SeleccionDeMuestra/) · [`10`](Clase_10_TruncamientoYCensura/) |
| 8 | Selección en observables | 9, §9.2 | [`Clase_13`](Clase_13_SeleccionEnObservables/) |
| 9 | Diferencia en diferencias y estudio de eventos | 9, §9.3 | [`Clase_11`](Clase_11_DiferenciaEnDiferencias/), los dos cuadernos |
| 10 | Regresión discontinua | 9, §9.5 | [`Clase_14`](Clase_14_RegresionDiscontinua/) |
| 11 | Control sintético | 9, §9.4 | [`Clase_12`](Clase_12_ControlSintetico/) |
| 12 | Lasso, clasificación y árboles | 11 | [`15`](Clase_15_AprendizajeEstadistico/) · [`16`](Clase_16_LogitML/) · [`Arboles_Y_Bosques`](Clase_19_ArbolesYRedes/01_Arboles_Y_Bosques.ipynb) |
| 13 | Doble aprendizaje automático | 11, §11.8 | [`Clase_20`](Clase_20_DobleAprendizaje/) |
| 14 | Texto y modelos de lenguaje | 12 | [`Clase_21`](Clase_21_TextoYModelosDeLenguaje/) |

La [`Clase_23`](Clase_23_ModelosDeDuracion/), modelos de duración, es optativa y conviene leerla después de censura y selección.

Las actividades de la `Clase_22` tienen su propio [orden](Clase_22_CodigoAsistidoPorIA/README.md#orden-transversal).

**Cómo usar los cuadernos.** Cada uno indica al inicio su unidad y la sección de las notas. Escriba su predicción antes de correr,
y lea la salida antes que la «Lectura» que la sigue.

**Un ejercicio termina en una conclusión.** Los cuadernos de método siguen la misma ruta: pregunta, estimación, pruebas, respuesta en sus
unidades y lo que **no** se puede concluir. La sección «Cierre: qué se puede concluir» sirve de modelo para su trabajo final.

## Evaluación

| Componente | Peso | Modalidad | Fecha |
|---|:--:|---|---|
| Examen | 50 % | Individual y presencial. Opción múltiple: en cada pregunta, 50 % por la opción correcta y 50 % por la justificación | a mitad del semestre; el día se anuncia en clase |
| Trabajo final | 50 % | En equipo, con la [guía](Proyecto_Final/) y la [rúbrica](Proyecto_Final/RUBRICA.md) | 28 de mayo de 2027 |

El examen cubre sólo lo visto en clase, con la dificultad de los ejercicios de las [notas](Notas/). Una justificación parcialmente
correcta recibe puntos aunque la opción elegida no sea la correcta. El detalle está en el [programa del curso](Notas/Programa_Econometria_II.pdf).

## Cómo empezar

```bash
git clone https://github.com/benjov/Econometria-II-2027.git
cd Econometria-II-2027
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

En Google Colab, suba también los archivos de datos de la carpeta. La `Clase_17` usa R. Los cuadernos se verificaron con
Python 3.9 y 3.14; las redes neuronales requieren además `tensorflow`.

## Simuladores

Corren en el navegador, sin instalar nada. Son del curso de Econometría I y sirven igual aquí:
[MCO](https://benjov.github.io/Econometria-I-2026/sim/mco.html) ·
[Colisionador](https://benjov.github.io/Econometria-I-2026/sim/colisionador.html) ·
[Instrumentos débiles](https://benjov.github.io/Econometria-I-2026/sim/instrumentos.html) ·
[Efectos fijos](https://benjov.github.io/Econometria-I-2026/sim/efectos-fijos.html) ·
[Diferencia en diferencias](https://benjov.github.io/Econometria-I-2026/sim/did.html) ·
[Logit y probit](https://benjov.github.io/Econometria-I-2026/sim/logit-probit.html)

## Otros recursos

* [Material complementario](https://drive.google.com/drive/folders/1dhWf9xWX3Q_XpEDNyhI2rnwQ5ljbyQC5?usp=sharing) (bibliografía y artículos)
* [Videos del semestre 2026-II](https://www.youtube.com/playlist?list=PLlCKfRj1U6SyNRETe5vsZ34WCFJLKI7ok)
* [Repositorio del semestre 2026-II](https://github.com/benjov/Econometria-II-2026)

## Bibliografía básica

* **Wooldridge, J. M. (2010).** *Econometric Analysis of Cross Section and Panel Data*, 2a ed. MIT Press. Texto del curso.
* Cunningham, S. (2021). *Causal Inference: The Mixtape*. Yale University Press.
* Hastie, T., Tibshirani, R. y Friedman, J. *The Elements of Statistical Learning*, 2a ed. Springer.
* Jurafsky, D. y Martin, J. H. (2026). *[Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/)*, 3a ed., borrador en línea.

## Licencia

El material propio se distribuye con la [licencia MIT](LICENSE). No cubre lo que pertenece a terceros: los datos conservan
las condiciones de sus fuentes, citadas en cada carpeta, y las figuras de libros reproducidas en las Notas de Clase, los
derechos de sus autores y editoriales, citados al pie.
