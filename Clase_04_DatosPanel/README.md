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

[Vella y Verbeek (1998)](https://doi.org/10.1002/%28SICI%291099-1255%28199803/04%2913:2%3C163::AID-JAE460%3E3.0.CO;2-Y);
[Grunfeld (1958)](https://www.proquest.com/openview/780b28fe1f4a3db9ba0b24739e8a23cd/);
[Kleiber y Zeileis (2010)](https://doi.org/10.1111/j.1468-0475.2010.00513.x);
[Hausman (1978)](https://doi.org/10.2307/1913827);
[Mundlak (1978)](https://doi.org/10.2307/1913646);
[Breusch y Pagan (1980)](https://doi.org/10.2307/2297111);
Baltagi, [*Econometric Analysis of Panel Data*](https://doi.org/10.1007/978-3-030-53953-5).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
