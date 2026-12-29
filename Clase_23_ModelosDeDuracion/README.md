# Modelos de duración

**Tema optativo, complemento de la unidad 4** · **Notas de Clase: capítulo 10**

No entra en el calendario semanal. Sirve a quien necesite analizar cuánto tarda en ocurrir un evento, por ejemplo en su proyecto. Conviene
estudiar antes [`Maxima_Verosimilitud`](../Clase_05_EleccionBinaria/Maxima_Verosimilitud.ipynb).

`Modelos_De_Duracion.ipynb` pregunta si un programa de trabajo en prisión se asocia con menos reincidencia y si el riesgo de un nuevo arresto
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

Los libros de Wooldridge describen el evento como un nuevo arresto; la etiqueta del archivo dice «regreso» (*time until return*).

## Referencias

Chung, Schmidt y Witte (1991), *Journal of Quantitative Criminology* 7, 59-98; Cox (1972); Kaplan y Meier (1958); Wooldridge (2010), cap. 22.

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
