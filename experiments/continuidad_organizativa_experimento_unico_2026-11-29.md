# Génesis DIG — Experimento único de continuidad organizativa entre generaciones

**Autoría:** José María Pérez Rodríguez (JMPR)  
**Fecha:** 2026-11-29  
**Estado:** Exploración reproducida numéricamente; interpretación provisional.

## Pregunta

¿Qué características de una organización se conservan, desaparecen o aparecen cuando sus relaciones generan una nueva generación de configuraciones?

Se realiza un único experimento de una generación, sin pruebas auxiliares ni mecanismos de memoria añadidos.

## Condiciones iniciales

Se utilizan seis unidades con propiedades (afinidad A, intensidad I, transformación T):

| Unidad | A | I | T |
|---|---:|---:|---:|
| D3 | 0.698 | 0.490 | 0.700 |
| D4 | 0.633 | 0.440 | 0.528 |
| D5 | 0.568 | 0.390 | 0.355 |
| D6 | 0.503 | 0.340 | 0.183 |
| U3 | 0.660 | 0.190 | 0.030 |
| U5 | 0.030 | 0.790 | 0.640 |

La organización de origen contiene todas las conexiones posibles entre D3, D4, D5, D6 y U3 (un subgrafo completo de cinco unidades: 10 enlaces). U5 está aislada. Por tanto, la secuencia de grados es [4,4,4,4,4,0] y hay dos componentes, de tamaños 5 y 1.

## Reglas

1. Cada enlace existente genera exactamente una configuración descendiente.
2. Las propiedades de cada descendiente son la media aritmética de las tres propiedades de sus dos progenitores.
3. No se crean enlaces entre progenitores que no estuvieran conectados.
4. Para medir la organización descendiente, se conectan dos descendientes si sus diferencias absolutas cumplen simultáneamente |ΔA| ≤ 0.30 e |ΔI| ≤ 0.30.
5. T se conserva como propiedad y se registra, pero no interviene en el criterio de proximidad.
6. No se introduce memoria, reproducción, selección ni reglas adicionales.

## Resultados reproducidos

- Unidades de origen: 6.
- Enlaces de origen: 10.
- Descendientes: 10.
- Enlaces entre descendientes según el criterio de proximidad: 45 de los 45 posibles.
- Densidad descendiente: 1.0.
- Componentes descendientes: uno, de tamaño 10.
- Secuencia de grados descendiente: diez nodos con grado 9.
- Puentes descendientes: ninguno.

### Propiedades

La media de A, I y T de las cinco unidades que participan en la generación es:

- A = 0.6124
- I = 0.3700
- T = 0.3592

La media de las diez configuraciones descendientes es exactamente la misma en las tres propiedades. Esto ocurre porque cada una de las cinco unidades progenitoras participa en cuatro de las diez parejas: el promedio de todas las medias por pareja reproduce el promedio de los progenitores.

La dispersión disminuye:

| Propiedad | Desviación típica progenitores participantes | Desviación típica descendientes |
|---|---:|---:|
| A | 0.06922 | 0.04239 |
| I | 0.10296 | 0.06305 |
| T | 0.23836 | 0.14596 |

Los rangos también se estrechan:

| Propiedad | Rango progenitores | Rango descendientes |
|---|---:|---:|
| A | 0.503–0.698 | 0.5355–0.679 |
| I | 0.190–0.490 | 0.265–0.465 |
| T | 0.030–0.700 | 0.1065–0.614 |

U5 no participa en la generación porque está aislada. No debe interpretarse su ausencia como incapacidad intrínseca: es consecuencia de la topología inicial y de la regla de generación por enlaces.

## Qué se conserva, qué cambia y qué aparece

### Se conserva
- La media de las tres propiedades de las unidades que participan en la generación.
- La información de procedencia: cada descendiente corresponde a una pareja concreta de progenitores.

### Cambia
- El número de unidades: de seis a diez.
- La distribución de propiedades: los valores se concentran y la dispersión disminuye.
- La organización relacional: el origen tiene dos componentes (5+1), mientras que los descendientes forman un único componente completo de diez nodos según el criterio de proximidad.

### Aparece en esta representación
- Una organización descendiente completamente conectada bajo el umbral elegido, aunque la organización de origen tenía una unidad aislada.

## Interpretación y límites

El resultado muestra que la organización descendiente no tiene por qué copiar la topología de origen. En este caso, las diez configuraciones derivadas de las diez parejas del núcleo quedan mutuamente próximas según el criterio fijado.

La igualdad de las medias no es una ley general de emergencia: se debe a que el origen participante es un grafo completo regular, donde cada progenitor aparece el mismo número de veces en las parejas. Con grados desiguales, el promedio de los descendientes ponderaría más a los progenitores con mayor grado.

La cohesión total de los descendientes depende del umbral de proximidad elegido y de los valores concretos de este conjunto. No demuestra una propiedad física nueva, memoria ni una capacidad generativa universal. La topología descendiente se construye mediante un criterio de medición aplicado a las propiedades calculadas.

## Conclusión de etapa

En este experimento único se observa una transformación organizativa clara: una estructura de cinco unidades conectadas y una aislada da lugar a diez configuraciones que forman una red completa bajo el criterio de proximidad. La media de propiedades se conserva por la regularidad del grafo de origen, mientras que la dispersión disminuye.

La observación útil para la siguiente fase es que la continuidad entre generaciones no tiene por qué consistir en conservar las mismas conexiones. Puede haber conservación de ciertos resúmenes de propiedades junto con una reorganización de las relaciones.

**No se afirma que esto describa el Nivel 0 físico ni que valide la teoría DIG. Es un resultado de un modelo abstracto concreto.**
