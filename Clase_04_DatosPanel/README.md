# Modelos de datos panel

**Unidad 3 del temario** · **Notas de Clase: cap. 5**

Estimación por regresión pool, efectos fijos, efectos aleatorios y primeras diferencias en dos paneles: uno de
**salarios** (Vella y Verbeek, 1998; 545 hombres, 1980-1987) y las **funciones de inversión de
Grunfeld** (10 empresas, 1935-1954), estas últimas verificadas contra el cuadro 2.1 de Baltagi.

Puntos de interés: las variables invariantes en el tiempo que la transformación intragrupos
aniquila —el cuaderno lo muestra con el error que devuelve `linearmodels`—, los efectos fijos de
individuo y de año, los errores estándar agrupados, y la prueba de Hausman programada a mano (sin
la constante en el contraste y con aviso cuando la diferencia de varianzas no es definida
positiva), y **primeras diferencias**: con dos periodos coinciden con efectos fijos; con ocho no (el premio
sindical es de 4.0 % contra 7.3 %), y se discute por qué. La equivalencia con variables dicotómicas y el parámetro θ se piden en el ejercicio de aplicación del cap. 5.

**Pruebas y cierre.** El cuaderno llega hasta la conclusión: pruebas $F$, de Breusch-Pagan, de Hausman y de Mundlak, elección del modelo y lectura del
premio sindical (7.3 %). También muestra por qué la prueba de Mundlak agrupada exagera los rechazos con sólo 10 empresas.

## Cuaderno

`Panel_Data_Grunfeld_Investment.ipynb`

## Datos

`wage_panel.csv` — panel de salarios.
Los datos de Grunfeld se cargan desde `statsmodels`, sin archivo local.

## Referencias

Vella y Verbeek (1998); Grunfeld y Griliches (1960); Baltagi, *Econometric Analysis of Panel
Data*; Mundlak (1978).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
