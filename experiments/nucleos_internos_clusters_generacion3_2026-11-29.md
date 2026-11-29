# Génesis DIG — Análisis de núcleos internos de los clústeres de la tercera generación

**Autor:** José María Pérez Rodríguez (JMPR)  
**Proyecto:** Génesis DIG — Nivel 0  
**Fecha:** 2026-11-29  
**Estado:** análisis exploratorio; no constituye una conclusión física ni una validación de la teoría DIG.

## 1. Pregunta

Antes de estudiar si la topología de una organización influye en sus descendientes, se analiza si los dos grandes clústeres obtenidos en la ronda de 80 configuraciones contienen núcleos internos o subagrupaciones.

## 2. Datos y reglas

Se reconstruyeron las 80 configuraciones a partir de las 20 unidades registradas en el documento de continuidad organizativa entre generaciones. Se mantuvieron las reglas originales:

- Encuentro: afinidades del mismo signo y suma de intensidades ≥ 0,6.
- Resultado: media aritmética de A, I y T.
- Conexión en el grafo: |ΔA| ≤ 0,3 y |ΔI| ≤ 0,3.

Se obtuvieron 80 configuraciones: 63 procedentes de encuentros A–A, 15 de B–B y 2 de B–C. El grafo con el umbral original de 0,3 contiene dos componentes: uno de 63 nodos y 1.566 aristas; otro de 17 nodos y 128 aristas.

## 3. Estructura del clúster de 63 configuraciones

Con el umbral original (0,3):

- 63 nodos y 1.566 aristas.
- Densidad: 0,8018.
- Grado mínimo: 20; medio: 49,71; máximo: 58.
- No hay puentes ni puntos de articulación.
- El grafo completo es biconexo.
- Su núcleo máximo (k-core) tiene k=40 e incluye 44 de los 63 nodos.

Esto indica una organización muy cohesionada bajo el criterio original. No hay un nodo único cuya retirada fragmente el clúster.

## 4. Sensibilidad del núcleo al umbral de proximidad

Para comprobar si la estructura interna es robusta o depende del umbral elegido, se repitió el análisis con umbrales iguales para |ΔA| y |ΔI|:

| Umbral | Aristas | Partición por modularidad (tamaños) | Modularidad |
|---|---:|---|---:|
| 0,10 | 476 | 29, 18, 16 | 0,414 |
| 0,15 | 815 | 34, 29 | 0,296 |
| 0,20 | 1.169 | 34, 29 | 0,197 |
| 0,25 | 1.395 | 33, 30 | 0,141 |
| 0,30 | 1.566 | 34, 29 | 0,096 |

En todos estos umbrales se mantiene conectado el conjunto de 63 nodos. Sin embargo, la partición interna cambia con el umbral. Con 0,10 aparece una división exploratoria en tres comunidades (29, 18 y 16); al aumentar el umbral, las comunidades se fusionan y la modularidad disminuye.

Con umbral 0,10, el núcleo máximo es un 13-core de 25 nodos. Al subir el umbral, el núcleo máximo crece (27 nodos para 0,15; 43 para 0,20; 44 para 0,30). Por tanto, la definición y tamaño del núcleo dependen de la escala de proximidad elegida.

Las tres comunidades detectadas con umbral 0,10 están formadas exclusivamente por configuraciones derivadas de encuentros A–A. El 13-core de 25 nodos incluye contribuciones de los doce progenitores del grupo A, aunque de forma desigual.

## 5. Estructura del clúster de 17 configuraciones

Con el umbral original (0,3):

- 17 nodos y 128 aristas.
- Densidad: 0,9412.
- Grado mínimo: 11; medio: 15,06; máximo: 16.
- No hay puentes ni puntos de articulación.
- El grafo es biconexo.
- Su núcleo máximo es un 14-core de 15 nodos.

Con umbral 0,10, el conjunto sigue conectado y contiene 61 aristas. La detección exploratoria de comunidades lo divide en dos grupos de 9 y 8 nodos (modularidad 0,254). El grupo de 9 procede de encuentros B–B; el de 8 contiene seis resultados B–B y los dos resultados B–C.

## 6. Interpretación

Hay evidencia descriptiva de cohesión interna y de subestructura en ambos clústeres. El clúster de 63 configuraciones contiene una estructura interna que se puede subdividir a umbrales más estrictos, pero no aparecen subclústeres desconectados: el conjunto permanece conectado incluso al umbral 0,10.

La división en comunidades no es invariante al umbral. Por ello, no se debe presentar la partición 29/18/16 como tres núcleos naturales definitivos. Es una estructura candidata que requiere pruebas de robustez y comparación con controles.

El clúster de 17 también presenta una posible subdivisión a umbral estricto, aunque sus dos comunidades son menos diferenciadas.

No se ha medido persistencia temporal: el análisis es una fotografía de una generación. Tampoco se ha demostrado memoria o una identidad autónoma de los clústeres. La densidad y las comunidades dependen del criterio de proximidad adoptado.

## 7. Siguiente paso

Una vez descritos los núcleos, se puede continuar con la pregunta ya planteada: ¿la topología interna de una organización influye en la generación posterior, más allá de las propiedades individuales A, I y T?

La comparación deberá controlar las distribuciones individuales y variar la estructura relacional inicial. Así se podrá distinguir transmisión de propiedades de posible continuidad organizativa.

**Autor:** José María Pérez Rodríguez (JMPR)  
**Proyecto:** Génesis DIG — Nivel 0
