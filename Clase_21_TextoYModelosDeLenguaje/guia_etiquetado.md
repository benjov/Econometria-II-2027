# Guía de etiquetado: presiones inflacionarias

Actividad en equipos de tres. Las reglas se escriben **antes** de ver los datos y antes de usar cualquier instrumento.

## El concepto

Para cada oración de `oraciones_para_validar.csv`: ¿describe **mayores presiones inflacionarias** en México?

| Etiqueta | Cuándo |
|:--:|---|
| 1 | La oración dice que la inflación en México, sus expectativas o sus riesgos **aumentan**, persisten o tienen sesgo al alza |
| 0 | Cualquier otro caso: disminuyen, se mantienen, habla de otro país, o sólo describe una meta o un método |

**Casos difíciles.** Si la general sube y la subyacente baja, cuenta la general. Si la oración sólo enumera
riesgos en ambos sentidos, es 0. Si no se entiende sin el contexto, decida con lo que dice y anótelo.

## Procedimiento

1. Dos integrantes llenan `persona_1` y `persona_2` **por separado**, sin comentar y sin ver al instrumento.
2. Calculen el porcentaje de acuerdo y la kappa de Cohen (`sklearn.metrics.cohen_kappa_score`). Discutan los
   desacuerdos y acuerden una etiqueta final. Si el acuerdo es bajo, el problema suele ser la guía.
3. La tercera persona, sin ver las respuestas humanas, obtiene las etiquetas de un **instrumento automático** y llena
   la columna `modelo`. El equipo elige uno, y los dos se evalúan igual:
   * **Con modelo de lenguaje:** se le da el texto de «El concepto». Guarden nombre y versión exacta, fecha,
     instrucción completa y todas las respuestas.
   * **Sin IA:** un diccionario. Escriban, **antes** de abrir el archivo, qué palabras o combinaciones valen 1 (por
     ejemplo, «al alza» cerca de «inflación») y prográmenlo con `str.contains`. Guarden la lista y su fecha. La sección 4
     de `02_Medir_Con_Un_Instrumento_Imperfecto.ipynb` muestra uno.

## Qué se entrega

* Acuerdo entre personas y kappa.
* Exactitud, detección ($s$) y falsa alarma ($f$) del instrumento, **por periodo** (hasta 2022 y desde 2023).
* Tres oraciones en que el instrumento falló y una explicación de cada una.
* Una respuesta defendida oralmente: ¿usarían las etiquetas del instrumento en las 1,109 oraciones? ¿Con qué corrección?

Los textos son públicos. **No envíe a un servicio externo** textos con datos personales o confidenciales.
