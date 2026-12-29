# Datos truncados y censurados: Tobit y regresión truncada

**Unidad 4 del temario** · **Notas de Clase: cap. 8**

Dos aplicaciones:

1. **Censura: gasto de los hogares en gas LP** (ENIGH 2016), con 50 % de ceros. Tobit con
   `tobit.py` frente a MCO sobre toda la muestra, que atenúa todos los efectos.
2. **Truncamiento: horas trabajadas de mujeres casadas** (Mroz, 1987). El mismo problema tratado
   como censura (Tobit, 753 mujeres; reproduce el ejemplo 17.2 de Wooldridge) y como
   truncamiento (regresión truncada por máxima verosimilitud, sólo las 428 que trabajan). MCO
   sobre la muestra truncada atenúa los efectos, y la discrepancia entre la regresión truncada y
   el Tobit muestra por qué la restricción de coeficientes comunes del Tobit puede no ser
   defendible: la motivación del modelo de dos partes.

**Cambio de diciembre de 2026.** La versión anterior usaba `dropna(how = 'any')`, que eliminaba a los hogares sin precio
de gas natural, una variable que el modelo no usa: quedaban 13,702, 83 % de ellos urbanos (62 % en la muestra completa). Ahora se conservan los
64,571 con las variables del modelo, y los coeficientes cambian (el del precio, de −7.1 a −9.7; el del ingreso, de 6.2 a
12.4). El cuaderno conserva el error como ejemplo de selección accidental.

Las tres esperanzas del Tobit con sus efectos marginales, y la distinción entre censura
verdadera y solución de esquina, se piden en el ejercicio de aplicación del cap. 8.

**Pruebas y cierre.** Razón de verosimilitudes del Tobit contra el modelo de **dos partes**: se rechaza en las dos aplicaciones. En gas LP, el precio
reduce la probabilidad de gastar y aumenta el gasto de quienes sí gastan.

## Cuaderno

`Datos_Censurados.ipynb`

## Datos

`Gas_LP.dta.gz` — consumo de gas LP en hogares.
`tobit.py` — implementación del estimador por máxima verosimilitud.
Los datos de Mroz se cargan desde `linearmodels`.

## Referencias

[Tobin (1958)](https://doi.org/10.2307/1907382);
[Cragg (1971)](https://doi.org/10.2307/1909582);
[Mroz (1987)](https://doi.org/10.2307/1911029);
[Wooldridge (2010)](https://mitpress.mit.edu/9780262232586/econometric-analysis-of-cross-section-and-panel-data/), cap. 17.

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
