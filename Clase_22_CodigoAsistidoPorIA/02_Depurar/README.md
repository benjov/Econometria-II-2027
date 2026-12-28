# Depurar código — errores que no producen un mensaje de error

**Actividad transversal** · Acompaña a `Clase_02`, `Clase_04` y `Clase_05` · Notas: caps. 2, 5 y 7

Cuatro cuadernos. Cada uno corre sin fallar, imprime una tabla de regresión de aspecto
normal y entrega un número equivocado.

Ésa es la elección de diseño de la actividad. Un error de sintaxis lo resuelve
cualquier asistente de IA en un intento, y no hay nada que aprender ahí. Los errores
que importan en trabajo empírico son los que **no** interrumpen la ejecución: el
código hace algo distinto de lo que su autor cree, la biblioteca no tiene motivo para
quejarse, y el resultado se reporta.

## Los cuatro casos

| Cuaderno | Síntoma | Datos |
|---|---|---|
| `Bug_01_Colinealidad.ipynb` | Coeficientes que no significan nada, sin aviso alguno | Mroz, `Clase_05` |
| `Bug_02_Muestra_Cambiante.ipynb` | El coeficiente de interés se desploma al agregar un control | Acemoglu et al., `Clase_02` |
| `Bug_03_Signos_Invertidos.ipynb` | Los signos contradicen la teoría económica | Mroz, `Clase_05` |
| `Bug_04_Panel_Desalineado.ipynb` | Un efecto demasiado grande para ser verdad | Panel de salarios, `Clase_04` |

## Cómo trabajar cada uno

1. **Ejecútelo y lea la salida completa.** Cada cuaderno termina con una pregunta o una
   comprobación que apunta al problema sin resolverlo, y con una celda vacía para su
   corrección.
2. **Formule su hipótesis** de qué está mal, antes de consultar a nadie.
3. **Busque un segundo diagnóstico.** Puede pedirlo a un asistente de IA, con el cuaderno
   completo, o a un compañero que tampoco conozca la solución. Las dos rutas valen igual.
4. **Verifique ese diagnóstico** con evidencia del propio cuaderno —un número que imprima,
   un objeto que pueda inspeccionar— y no por lo convincente que suene. En dos de los
   cuatro casos el diagnóstico correcto exige mirar un objeto que el cuaderno no imprime
   todavía; tendrá que agregar la línea.
5. **Corrija, y compruebe que la corrección cambia el número.** Una corrección que no
   mueve nada no era el problema.
6. **Sólo entonces**, compare con la solución que se discute en clase.

## Por qué estos cuatro

Cada uno se descubre con una herramienta distinta: un diagnóstico numérico, un metadato que nadie mira, el conocimiento
económico y una identidad matemática. ¿Cuál corresponde a cuál? Averiguarlo es la actividad.

## Registro de la actividad

Para cada bug, entregar:

| Campo | |
|---|---|
| Síntoma | Qué número se ve mal y por qué se sospecha |
| Diagnóstico | La línea culpable y el mecanismo |
| Evidencia | El número o el objeto que confirma el diagnóstico |
| Corrección | El cambio, y el número corregido |
| Segundo diagnóstico | De quién (asistente o compañero); si acertó: sí / no / en parte, con lo que dijo |

La última columna es la que interesa para la discusión en clase.

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README de la carpeta](../README.md) para el orden de las actividades.
