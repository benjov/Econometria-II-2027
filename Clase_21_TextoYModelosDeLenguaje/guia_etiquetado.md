# Guía de etiquetado: presiones inflacionarias

Actividad en equipos de tres. Las reglas se escriben **antes** de ver los datos y antes de usar cualquier modelo.

## El concepto

Para cada oración de `oraciones_para_validar.csv`: ¿describe **mayores presiones inflacionarias** en México?

| Etiqueta | Cuándo |
|:--:|---|
| 1 | La oración dice que la inflación en México, sus expectativas o sus riesgos **aumentan**, persisten o tienen sesgo al alza |
| 0 | Cualquier otro caso: disminuyen, se mantienen, habla de otro país, o sólo describe una meta o un método |

**Casos difíciles.** Si la general sube y la subyacente baja, cuenta la general. Si la oración sólo enumera
riesgos en ambos sentidos, es 0. Si no se entiende sin el contexto, decida con lo que dice y anótelo.

## Procedimiento

1. Dos integrantes llenan `persona_1` y `persona_2` **por separado**, sin comentar y sin ver al modelo.
2. Calculen el porcentaje de acuerdo y la kappa de Cohen (`sklearn.metrics.cohen_kappa_score`). Discutan los
   desacuerdos y acuerden una etiqueta final. Si el acuerdo es bajo, el problema suele ser la guía.
3. La tercera persona pide las etiquetas a un modelo de lenguaje con el texto de «El concepto», sin mostrarle
   las respuestas humanas, y llena `modelo`.
4. Guarden: nombre y versión exacta del modelo, fecha, instrucción completa y todas las respuestas.

## Qué se entrega

* Acuerdo entre personas y kappa.
* Exactitud, detección ($s$) y falsa alarma ($f$) del modelo, **por periodo** (hasta 2022 y desde 2023).
* Tres oraciones en que el modelo falló y una explicación de cada una.
* Una respuesta defendida oralmente: ¿usarían las etiquetas del modelo en las 1,109 oraciones? ¿Con qué corrección?

Los textos son públicos. **No envíe a un servicio externo** textos con datos personales o confidenciales.
