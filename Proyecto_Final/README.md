# Proyecto final

Equipos de 2 a 3 personas · **35 % de la calificación** ·
Entrega: **viernes 28 de mayo de 2027, 23:59 h** ·
[Rúbrica detallada](RUBRICA.md)

El proyecto es donde se juntan las dos mitades del curso: una pregunta econométrica
que exige elegir un estimador y defender una identificación, y un producto de código
que otra persona debe poder ejecutar y verificar.

## Alcance

El proyecto se resuelve con uno de estos bloques, o con una combinación. La regresión lineal y las
variables instrumentales son el punto de partida, no el tema del proyecto.

| Bloque | Métodos | Notas | Cuadernos |
|---|---|:--:|---|
| Sistemas | SUR, 2SLS y 3SLS de sistemas | cap. 4 | `Clase_03` |
| Datos panel | Efectos fijos y aleatorios, primeras diferencias, Hausman | cap. 5 | `Clase_04` |
| Respuesta discreta y conteo | Binaria, multinomial, ordenada, Poisson | cap. 7 | `Clase_05` a `08` |
| Selección y censura | Heckman, Tobit, regresión truncada | cap. 8 | `Clase_09` y `10` |
| Inferencia causal | Diferencia en diferencias, control sintético, selección en observables, regresión discontinua | cap. 9 | `Clase_11` a `14` |
| Aprendizaje estadístico | Lasso, árboles, bosques, redes, agrupamiento, doble aprendizaje | cap. 11 | `Clase_15` a `20` |
| Texto | Texto como regresor, modelos de lenguaje como instrumento de medición | cap. 12 | `Clase_21` |

**Dos condiciones para los últimos dos bloques.** Un proyecto de predicción se evalúa fuera de la
muestra y contra una regla ingenua pertinente. Uno que mida con un modelo de lenguaje debe validar a
mano una muestra sorteada y reportar las tasas de error por grupo (notas, §12.3).

## Etapas

| Etapa | Peso en el curso | Fecha |
|---|:--:|---|
| **Propuesta**, una página: pregunta, datos ya abiertos, supuesto de identificación y qué lo violaría | 5 % | semana del 12 de abril |
| **Trabajo escrito y repositorio**, con la [rúbrica](RUBRICA.md) | 20 % | 28 de mayo |
| **Defensa oral**, unos quince minutos por equipo, calificación individual | 10 % | 1 al 11 de junio |

## Qué se entrega

Un **repositorio** —no un archivo suelto— con esta estructura, que está lista para
copiar en [`plantilla/`](plantilla/):

```
proyecto-nombre-del-equipo/
├── README.md            qué se pregunta, qué datos, cómo reproducirlo
├── requirements.txt      versiones EXACTAS (con ==, no >=)
├── .gitignore
├── datos/                los datos, o el código que los descarga
├── codigo/               cuadernos y módulos
└── resultados/           cuadros y figuras que el código genera
```

Para empezar:

```bash
cp -r Proyecto_Final/plantilla ~/proyecto-mi-equipo
cd ~/proyecto-mi-equipo && git init
```

## Requisitos de contenido

1. **Una pregunta empírica**, no un tema. «¿Afecta la escolaridad materna la
   probabilidad de asistencia escolar de los hijos?» es una pregunta; «educación en
   México» no lo es.
2. **Una ficha de especificación** como la de [`01_Escribir_con_especificacion`](../Clase_22_CodigoAsistidoPorIA/01_Escribir_con_especificacion/):
   datos, unidad de observación, modelo, estimador, errores estándar y qué se reporta.
   Se entrega junto con el trabajo. Escribirla antes de programar es el punto.
3. **Una estrategia de identificación defendida explícitamente.** Qué supuesto hace
   creíble la interpretación causal, y qué lo pondría en duda. Si el trabajo es
   descriptivo, decirlo y no usar lenguaje causal.
4. **Al menos una verificación independiente** de las tres que se enseñaron en
   [`04_Verificar_resultados`](../Clase_22_CodigoAsistidoPorIA/04_Verificar_resultados/): contraste con un número publicado, dos implementaciones
   que deban coincidir, o una identidad matemática comprobada. Decir en el texto cuál
   se hizo.
5. **La [lista de verificación](../Clase_22_CodigoAsistidoPorIA/05_Reproducibilidad/lista_de_verificacion.md) de `05_Reproducibilidad` recorrida.** Se entrega marcada.
6. **Declaración del uso de IA**: en qué se usó, o que no se usó, y la confirmación de que toda
   referencia bibliográfica fue verificada contra la fuente real.

## Cómo se evalúa

| Componente | Peso | Qué se mira |
|---|:--:|---|
| Pregunta e identificación | 30 % | La pregunta es contestable; el supuesto de identificación está enunciado y discutido, no dado por hecho |
| Ejecución econométrica | 25 % | El estimador corresponde al problema; errores estándar al nivel correcto; efectos marginales bien definidos e interpretados |
| Verificación | 20 % | Existe y está documentada. Un trabajo sin verificación no aprueba este rubro, por bueno que sea el resto |
| Reproducibilidad | 15 % | El repositorio se clona y corre de principio a fin en otra máquina, sin ajustes |
| Comunicación | 10 % | De la tabla de regresión a la afirmación empírica, con su margen de error y sus supuestos declarados |

Los niveles de cada rubro, los descuentos por requisitos faltantes y la forma de
entrega están en la **[rúbrica](RUBRICA.md)**.

**El rubro de verificación es el que distingue a este curso.** Un resultado correcto
sin verificación vale menos que un resultado modesto que se comprobó y se acotó,
porque el primero no da manera de saber que es correcto.

## Sobre el uso de IA en el proyecto

Está **permitido y no es obligatorio**. Un proyecto hecho sin IA se califica con la misma
rúbrica y no pierde ni gana puntos por ello. Las condiciones son tres:

1. **Se declara.** En qué se usó: escribir código, depurar, redactar, buscar
   referencias. Si no se usó, se dice así, y basta.
2. **Cada integrante puede explicar cada línea** del código que entrega. Los
   profesores podrán pedir a cualquier integrante, en la defensa oral,
   que explique una línea concreta elegida al azar. Si no se puede explicar, no se entrega.
3. **Ningún número sale de un modelo generativo.** Los números salen de correr código
   sobre datos. Ninguna referencia se cita sin haberla abierto.

Lo que no está permitido es entregar como propio un trabajo cuyo razonamiento
econométrico —la elección del estimador, la defensa de la identificación, la
interpretación— no sea del equipo. Ahí está el contenido del curso; el código es el
vehículo.

## Ideas de punto de partida

Extensiones de los cuadernos del curso:

| Idea | Base | Notas |
|---|---|:--:|
| Premio salarial (sindical, por sector) con efectos fijos y Hausman | `Clase_04` | cap. 5 |
| Participación laboral u ocupación con la ENOE; efectos marginales promedio | `Clase_05`, `06` | cap. 7 |
| Gasto en un bien que muchos hogares no compran, con la ENIGH | `Clase_09`, `10` | cap. 8 |
| Una política estatal aplicada en fechas conocidas: tendencias previas y estudio de eventos | `Clase_11` | cap. 9 |
| Un programa con umbral de edad, puntaje o población | `Clase_14` | cap. 9 |
| ¿Mejora un bosque aleatorio al logit para predecir, y a costa de qué? | `Clase_16`, `19` | cap. 11 |
| Medir el tono de textos públicos y validar la medición | `Clase_21` | cap. 12 |

Las encuestas mexicanas (ENIGH, ENOE, ENADID, ENCOVI) dan datos con estas
estructuras; un buen proyecto puede incorporarse al material del curso.

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver la [rúbrica](RUBRICA.md), la [plantilla](plantilla/) y las actividades de
[código asistido por IA](../Clase_22_CodigoAsistidoPorIA/), que preparan los requisitos del proyecto.
