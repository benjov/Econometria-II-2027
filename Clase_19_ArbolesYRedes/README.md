# Árboles, bosques y redes neuronales

**Unidad 6 del temario** · **Notas de Clase: cap. 11, §11.6 y §11.7**

| Cuaderno | Contenido |
|---|---|
| `01_Arboles_Y_Bosques.ipynb` | Árboles con los datos del Titanic; bosques aleatorios para diagnóstico de diabetes |
| `02_Introduccion_A_Redes.ipynb` | Una red pequeña comparada con un logit, **fuera de la muestra** |
| `03_Redes_MNIST.ipynb` | Clasificación de dígitos escritos a mano |

Los dos últimos requieren `tensorflow`. En macOS, si `import tensorflow` cierra el kernel sin mensaje,
instale la versión 2.16.2: es la que se usó para verificarlos. En Google Colab ya viene instalado.

## Datos

`titanic.csv` ([curso CS109, Stanford](https://web.stanford.edu/class/archive/cs/cs109/cs109.1166/problem12.html)) y `diabetes.csv` (Pima Indians Diabetes; Smith et al., 1988).

## Referencias

[Breiman et al. (1984)](https://doi.org/10.1201/9781315139470);
[Breiman (2001)](https://doi.org/10.1023/A:1010933404324);
[Smith et al. (1988)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2245318/);
[Rumelhart, Hinton y Williams (1986)](https://doi.org/10.1038/323533a0);
[Kingma y Ba (2014)](https://arxiv.org/abs/1412.6980);
[LeCun et al. (1998)](https://doi.org/10.1109/5.726791).

---
Parte del curso de Econometría II, Facultad de Economía, UNAM.
Ver el [README principal](../README.md) para la correspondencia completa entre temario, notas y código.
