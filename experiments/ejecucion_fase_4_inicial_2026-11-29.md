# Génesis DIG — Ejecución inicial de la fase 4
## Interacción entre unidades colectivas procedentes de la fase 3

**Autoría:** José María Pérez Rodríguez (JMPR)  
**Fecha:** 2026-11-29  
**Estado:** Ejecución exploratoria reproducida; resultado insuficiente para considerar completada la fase 4.

## 1. Pregunta experimental

¿Pueden las unidades colectivas construidas en la fase 3 relacionarse entre sí y producir configuraciones u organizaciones nuevas de nivel superior?

## 2. Datos de partida

Se reutilizan las 20 unidades de la reconstrucción documentada en la investigación anterior, agrupadas en tres clústeres:

- **A (12):** C3, C4, D3, D4, D5, D6, D7, D8, D10, U2, U3, U5.
- **B (6):** U1, C1, C2, D1, D2, D9.
- **C (2):** U4, U6.

Cada elemento tiene tres atributos experimentales: afinidad A, intensidad I y transformación T. Estos atributos son parámetros del modelo, no propiedades físicas demostradas.

Las representaciones medias de las unidades colectivas son:

| Unidad | n | Afinidad media | Intensidad media | Transformación media |
|---|---:|---:|---:|---:|
| A | 12 | 0.473583 | 0.498333 | 0.485583 |
| B | 6 | -0.663333 | 0.455167 | 0.263333 |
| C | 2 | -0.090000 | 0.025000 | 0.470000 |

Se conserva también la distribución interna de cada grupo; no se utiliza la media como única representación.

## 3. Regla aplicada

Se mantienen, sin añadir reglas nuevas, las condiciones de interacción de las generaciones anteriores:

- Dos configuraciones interactúan si el producto de sus afinidades es positivo.
- Además, la suma de sus intensidades debe ser igual o superior a 0.6.
- La configuración resultante es la media aritmética de los tres atributos de las dos configuraciones participantes.

Se examinan todas las parejas cruzadas entre miembros de dos unidades colectivas distintas. Son 108 parejas posibles: A–B (72), A–C (24) y B–C (12).

No se introduce una regla de transformación adicional, porque no existe todavía un mecanismo de transformación de unidades colectivas definido y justificado para esta fase.

## 4. Resultados

| Pareja de unidades | Parejas examinadas | Interacciones válidas |
|---|---:|---:|
| A–B | 72 | 0 |
| A–C | 24 | 0 |
| B–C | 12 | 2 |
| **Total** | **108** | **2** |

Las dos interacciones válidas fueron:

| Origen | Configuración resultante (A, I, T) |
|---|---|
| U1 + U4 | (-0.490, 0.360, 0.270) |
| U1 + U6 | (-0.550, 0.335, 0.360) |

Ambos resultados coinciden exactamente con configuraciones C1 y C2 ya presentes en los datos de generaciones anteriores. Por tanto, no son configuraciones nuevas en cuanto a sus atributos.

La distancia entre ambos resultados en afinidad e intensidad es (0.060, 0.025), por lo que cumplen el criterio de proximidad usado anteriormente (diferencias absolutas ≤ 0.3 en ambas variables). Su media es:

- Afinidad: -0.520000
- Intensidad: 0.347500
- Transformación: 0.315000

La desviación típica poblacional de los dos resultados es (0.0300, 0.0125, 0.0450).

## 5. Comparación con la representación basada solo en medias

Si se aplica la regla de interacción directamente a las tres medias colectivas:

- A–B no interactúan porque sus afinidades medias tienen signos opuestos.
- A–C no interactúan porque sus afinidades medias tienen signos opuestos.
- B–C tienen afinidades medias del mismo signo, pero sus intensidades medias suman 0.480167, por debajo del umbral 0.6.

La representación mediante medias predice cero interacciones. Al conservar las configuraciones internas aparecen dos interacciones B–C.

Este resultado muestra, dentro de este modelo y estos datos, que condensar cada clúster en tres medias elimina información relevante para determinar las interacciones. No demuestra una propiedad física ni una emergencia autónoma; demuestra una limitación concreta de esta compresión.

## 6. Interpretación

**Observado:**
- Hubo dos interacciones entre miembros de B y C.
- No hubo interacciones entre A–B ni A–C.
- Las dos configuraciones resultantes ya existían como C1 y C2.
- Los dos resultados cumplen el criterio de proximidad ya establecido.

**No observado:**
- No apareció ninguna configuración nueva en el espacio de atributos.
- No apareció una propiedad cuyos valores quedaran fuera de los rangos de sus componentes.
- No se generó una organización colectiva nueva y distinta de las agrupaciones ya presentes.

**Interpretación prudente:**
La ejecución no ha conseguido todavía un avance generativo efectivo de fase 4. Ha revelado algo útil para diseñarla: una unidad colectiva no puede reducirse sin más a sus medias; la distribución interna puede determinar si existen interacciones que la media oculta. Sin embargo, preservar la distribución no basta por sí solo para producir novedades.

## 7. Conclusión y decisión

**Resultado de esta ejecución: fase 4 no superada todavía.**

La regla de interacción heredada, aplicada a las unidades colectivas actuales, reproduce dos configuraciones antiguas y no genera una organización nueva. No se debe presentar esto como descubrimiento de nuevas propiedades o configuraciones.

El resultado útil es identificar el problema que debe resolver el siguiente diseño: definir cómo una unidad colectiva participa como entidad de nivel superior sin limitarse a volver a ejecutar, por separado, las interacciones de sus componentes.

No se añaden reglas para forzar novedad. La siguiente revisión deberá abordar explícitamente la transición entre el comportamiento interno de una unidad colectiva y su comportamiento como unidad de nivel superior.

## 8. Reproducibilidad y alcance

Los datos iniciales son los valores explícitos documentados en el experimento anterior; no se afirma que procedan de una semilla aleatoria. Las 108 parejas cruzadas y las dos interacciones se obtienen aplicando directamente las reglas indicadas.

Esta es una ejecución exploratoria de un modelo abstracto. No valida la teoría DIG ni representa interacciones físicas reales.
