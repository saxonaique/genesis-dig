# Génesis DIG — Continuidad organizativa entre generaciones

**Autor:** José María Pérez Rodríguez (JMPR)  
**Proyecto:** Génesis DIG — Investigación del Nivel 0  
**Registro:** Exploración de continuidad y trazabilidad entre clústeres  
**Fecha:** 2026-11-29  
**Estado:** exploratorio; resultados numéricos recalculados sobre las condiciones iniciales registradas en este documento. No constituye una validación de la teoría DIG.

---

## 1. Pregunta de investigación

Al pasar de una generación de unidades a otra, ¿las configuraciones nuevas tienden a agruparse con unidades procedentes de la misma organización anterior? ¿Puede esa continuidad explicarse por las propiedades individuales y las reglas de interacción, o hace falta investigar una posible huella de la organización previa?

La observación que motiva esta línea es que los clústeres parecen conservar cierta continuidad a través de sucesivas generaciones. Se investigará sin presuponer memoria, herencia organizativa ni identidad persistente.

## 2. Marco de trabajo

Se trabaja en el Nivel 0 de Génesis DIG, con representaciones abstractas. Las variables actuales son:

- Afinidad (A), en el intervalo [-1, +1].
- Intensidad (I), en el intervalo [0, 1].
- Capacidad de transformación (T), en el intervalo [0, 1].

No se interpretan como magnitudes físicas. Son parámetros operativos provisionales.

### Reglas de interacción heredadas

Dos unidades producen una configuración si:

1. El producto de sus afinidades es positivo: A1 × A2 > 0.
2. La suma de sus intensidades es igual o superior a 0,6: I1 + I2 ≥ 0,6.

La configuración resultante recibe la media aritmética de A, I y T de sus dos participantes.

### Regla de agrupación

Dos configuraciones se conectan si:

- La diferencia absoluta de afinidad es ≤ 0,3.
- La diferencia absoluta de intensidad es ≤ 0,3.

Los clústeres se identifican como componentes conexos del grafo de proximidad. T no interviene en esta regla.

Estas reglas son convenciones experimentales elegidas para explorar el sistema; no se consideran derivadas de primeros principios.

## 3. Procedencia de las 20 unidades

Las condiciones iniciales utilizadas fueron fijadas explícitamente en una exploración anterior. No proceden de la semilla aleatoria que se había mencionado inicialmente; deben tratarse como valores manuales registrados.

| Unidad | A | I | T | Grupo de origen |
|---|---:|---:|---:|---|
| U1 | -0,950 | 0,670 | 0,160 | B |
| U2 | +0,920 | 0,390 | 0,720 | A |
| U3 | +0,660 | 0,190 | 0,030 | A |
| U4 | -0,030 | 0,050 | 0,380 | C |
| U5 | +0,030 | 0,790 | 0,640 | A |
| U6 | -0,150 | 0,000 | 0,560 | C |
| C1 | -0,490 | 0,360 | 0,270 | B |
| C2 | -0,550 | 0,335 | 0,360 | B |
| C3 | +0,475 | 0,590 | 0,680 | A |
| C4 | +0,345 | 0,360 | 0,335 | A |
| D1 | -0,720 | 0,515 | 0,215 | B |
| D2 | -0,750 | 0,503 | 0,260 | B |
| D3 | +0,698 | 0,490 | 0,700 | A |
| D4 | +0,633 | 0,440 | 0,528 | A |
| D5 | +0,568 | 0,390 | 0,355 | A |
| D6 | +0,503 | 0,340 | 0,183 | A |
| D7 | +0,253 | 0,690 | 0,660 | A |
| D8 | +0,188 | 0,640 | 0,488 | A |
| D9 | -0,520 | 0,348 | 0,315 | B |
| D10 | +0,410 | 0,540 | 0,508 | A |

Los grupos de origen son los tres clústeres identificados en el análisis anterior:

- A: 12 unidades.
- B: 6 unidades.
- C: 2 unidades.

La composición de los grupos se conserva aquí para poder seguir la genealogía de las nuevas configuraciones.

## 4. Ronda de interacciones

Se examinaron las 190 parejas no ordenadas posibles entre las 20 unidades.

Resultado recalculado:

- 80 interacciones efectivas.
- 110 parejas que no produjeron configuración.
- 80 configuraciones generadas.

Distribución de las interacciones por procedencia:

| Pareja de grupos | Configuraciones |
|---|---:|
| A–A | 63 |
| B–B | 15 |
| B–C | 2 |
| A–B, A–C y C–C | 0 |
| **Total** | **80** |

Por tanto, 78 de las 80 interacciones se produjeron entre unidades del mismo grupo de origen. Dos fueron entre B y C.

## 5. Agrupación de las 80 configuraciones

Se construyó un grafo de proximidad entre las 80 configuraciones resultantes, aplicando el mismo umbral de afinidad e intensidad.

Resultado recalculado:

| Componente | Configuraciones | Conexiones internas |
|---|---:|---:|
| Nuevo clúster A | 63 | 1.566 |
| Nuevo clúster B | 17 | 128 |
| **Total** | **80** | **1.694** |

Los 63 resultados proceden de interacciones A–A. Los otros 17 proceden de 15 interacciones B–B y 2 interacciones B–C.

Se obtienen dos componentes conexos. Este resultado describe la ejecución bajo las reglas actuales; por sí solo no demuestra memoria ni una propiedad autónoma de los clústeres.

## 6. Control de procedencia mediante permutación

Se realizó un control computacional manteniendo fijos:

- Los valores A, I y T de las 20 unidades.
- Las 80 parejas que efectivamente interactuaron.
- Las reglas y los resultados de cada interacción.
- Los tamaños de los grupos de origen: 12, 6 y 2.

Se permutaron aleatoriamente 50.000 veces las etiquetas de procedencia y se contó cuántas de las 80 interacciones conectaban unidades etiquetadas como pertenecientes al mismo grupo.

Resultados:

- Observado en la asignación original: 78 de 80.
- Media del control aleatorio: 34,5209 de 80.
- Desviación típica del control: aproximadamente 4,013.
- Percentiles 2,5 % y 97,5 %: 29 y 43.
- Ninguna de las 50.000 permutaciones alcanzó 78.

Interpretación limitada: la asignación original de procedencias está muy asociada con las parejas que interactúan. Pero este control solo permuta etiquetas; no cambia los valores ni las interacciones.

**Limitación decisiva:** los grupos originales fueron construidos utilizando afinidad e intensidad, y esas mismas variables determinan qué parejas interactúan. Por ello, la asociación observada puede explicarse por la construcción de los grupos y las reglas actuales. El control no demuestra memoria organizativa independiente.

## 7. Interpretación y preguntas abiertas

La observación central es una continuidad de agrupación entre generaciones: las configuraciones nuevas aparecen agrupadas de acuerdo con las propiedades y procedencias de las unidades que las producen.

Se abren tres explicaciones candidatas, todavía no decididas:

1. **Conservación de propiedades:** las medias de los componentes transmiten características que favorecen interacciones posteriores similares.
2. **Conservación relacional:** la organización de las conexiones previas puede influir en la organización posterior, más allá de los valores individuales.
3. **Continuidad organizativa:** podría existir una propiedad colectiva de la organización que afecte a sus descendientes. Esta posibilidad requiere pruebas específicas y no se ha observado directamente todavía.

No se ha introducido memoria artificial, herencia explícita, etiquetas activas en las reglas ni un mecanismo que obligue a las unidades a permanecer con su grupo de origen.

## 8. Próxima línea experimental

Investigar si la organización previa aporta algo que no pueda explicarse por las propiedades individuales:

- Comparar organizaciones con distribuciones similares de A, I y T, pero con topologías internas diferentes.
- Mantener constantes las propiedades individuales y variar la estructura relacional inicial.
- Comparar la genealogía de las configuraciones y la topología de los clústeres entre generaciones.
- Medir qué propiedades se conservan, cuáles cambian y cuáles desaparecen.
- Registrar persistencia solo cuando existan rondas temporales suficientes; no inferirla de una única ronda.

La siguiente prueba debe separar deliberadamente los efectos de las propiedades individuales de los efectos de la organización. No se añadirá un mecanismo de memoria hasta que los resultados indiquen que es necesario investigarlo.

## 9. Estado

Exploración registrada como línea abierta del Nivel 0. No se declara cerrado el estudio de continuidad organizativa.

**Autor:** José María Pérez Rodríguez (JMPR)  
**Proyecto:** Génesis DIG
