# Modelos de duración

**Tema optativo, complemento de la unidad 4** · **Notas de Clase: capítulo 10**

No entra en el calendario semanal. Sirve a quien necesite analizar cuánto tarda en ocurrir un evento, por ejemplo en su proyecto. Conviene
estudiar antes [`Maxima_Verosimilitud`](../Clase_05_EleccionBinaria/Maxima_Verosimilitud.ipynb).

`Modelos_De_Duracion.ipynb` pregunta si un programa de trabajo en prisión se asocia con menos reincidencia y si el riesgo de regresar
cambia con el tiempo en libertad:

1. Censura: por qué fallan los dos atajos, y Kaplan-Meier programado a mano.
2. Rangos logarítmicos y diagnóstico gráfico.
3. Weibull por máxima verosimilitud con censura, y la prueba de riesgo constante.
4. Una prueba que descubre que el Weibull tampoco es adecuado, con el modelo por semestres (enlace log-log complementario).
5. Cox, cocientes de riesgo y prueba de proporcionalidad.
6. Heterogeneidad no observada: la dependencia de la duración cambia de signo.
7. Cierre, «Audita a la IA» y ejercicios.

La numeración de las carpetas no indica el orden de estudio: ésta se agregó al final para no cambiar los enlaces de las demás.

## Datos

`recid.csv`: 1,445 personas liberadas de prisión en Carolina del Norte entre julio de 1977 y junio de 1978, con seguimiento hasta abril de 1984. Proviene de la
biblioteca `wooldridge` de Python (conjunto `recid`), reducido a las columnas usadas. No contiene identificadores.

| Columna | Significado |
|---|---|
| `durat`, `cens` | meses hasta el evento o hasta el último dato; 1 si está censurada |
| `workprg` | participó en el programa de trabajo |
| `priors`, `tserved`, `felon` | condenas previas; meses cumplidos; delito grave |
| `alcohol`, `drugs` | problemas con el alcohol; antecedentes de drogas |
| `black`, `married`, `educ`, `age` | afroamericano; casado; años de escolaridad; edad en **meses** |

El evento es el **regreso a prisión**, como en los trabajos de [Schmidt y Witte](https://www.nber.org/papers/w2445); algunos libros de texto dicen «arresto».

## Referencias

[Chung, Schmidt y Witte (1991)](https://doi.org/10.1007/BF01083132);
[Schmidt y Witte (1989)](https://doi.org/10.1016/0304-4076%2889%2990034-1);
[Kaplan y Meier (1958)](https://doi.org/10.1080/01621459.1958.10501452);
[Mantel (1966)](https://pubmed.ncbi.nlm.nih.gov/5910392/);
[Cox (1972)](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x);
[Grambsch y Therneau (1994)](https://doi.org/10.1093/biomet/81.3.515);
[Prentice y Gloeckler (1978)](https://doi.org/10.2307/2529588);
[Heckman y Singer (1984)](https://doi.org/10.2307/1911491);
[Wooldridge (2010)](https://mitpress.mit.edu/9780262232586/econometric-analysis-of-cross-section-and-panel-data/), cap. 22.

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
