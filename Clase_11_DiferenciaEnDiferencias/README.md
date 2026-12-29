# Diferencia en diferencias

**Unidad 5 del temario** · **Notas de Clase: cap. 9, §9.3**

Réplica de Card y Krueger (1994): efecto del aumento del salario mínimo en Nueva Jersey sobre
el empleo en la industria de comida rápida, usando Pensilvania como grupo de control.

Puntos de interés: la doble diferencia calculada a mano frente al coeficiente de la interacción en
la regresión, la discusión del supuesto de **tendencias paralelas** —que no es contrastable—, y el
problema de los errores estándar con muy pocos conglomerados (aquí sólo dos estados).

## Cuadernos

| Cuaderno | Contenido |
|---|---|
| `Increase_Minimum_Wage_On_Employment.ipynb` | Dos estados y dos fechas: la réplica de Card y Krueger |
| `Estudio_De_Eventos.ipynb` | Muchos periodos, con datos simulados: estudio de eventos, poder de la prueba de tendencias previas, adopción escalonada, pesos negativos de TWFE y $ATT(g,t)$ de Callaway y Sant'Anna programado a mano |

El segundo contesta una pregunta incómoda: si una política beneficia a todos en todos los periodos, ¿puede la regresión
con efectos fijos de estado y de año decir que no sirvió? Sí: con efectos de entre 1 y 7, reporta −0.02.

## Datos

`employment.csv` — encuesta de establecimientos de comida rápida, 1992.

## Referencias

[Card y Krueger (1994)](https://davidcard.berkeley.edu/papers/njmin-aer.pdf);
[Goodman-Bacon (2021)](https://doi.org/10.1016/j.jeconom.2021.03.014);
[Callaway y Sant'Anna (2021)](https://doi.org/10.1016/j.jeconom.2020.12.001);
[Bertrand, Duflo y Mullainathan (2004)](https://doi.org/10.1162/003355304772839588);
[Roth (2022)](https://doi.org/10.1257/aeri.20210236).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
