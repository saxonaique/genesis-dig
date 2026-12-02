# GÉNESIS DIG — Versión 0.7

**Reproducción de unidades y emergencia de organizaciones informacionales**  
**Autor:** José María Pérez Rodríguez (JMPR)  
**Fecha:** 2 de diciembre de 2026  
**Estado:** primera ejecución exploratoria completada.

## 1. Pregunta de investigación

¿Pueden aparecer nuevas organizaciones informacionales a partir de las interacciones entre unidades ya manifestadas, permitiendo que las fronteras de las estructuras iniciales cambien sin programar de antemano qué organizaciones deben formarse?

## 2. Decisión de diseño

La versión 0.7 conserva como condición inicial las siete estructuras y las 29 unidades de la versión 0.6. Se mantienen sus posiciones, estados iniciales y matrices relacionales internas. Desde el comienzo de la evolución, las relaciones se representan en una **matriz global**: ya no existe una prohibición estructural que impida relacionar unidades procedentes de grupos iniciales distintos.

La cuestión de si una estructura debe tratarse como una unidad indivisible queda expresamente abierta. En esta versión se descompone cada estructura en sus unidades para poder estudiar relaciones entre ellas, pero no se cambia todavía la definición conceptual general de estructura.

## 3. Regla de reproducción implementada

Una unidad puede producir una descendiente cuando su respuesta local al campo compartido supera el umbral:

\[
q_i\tanh(E_i)>0.22.
\]

Si hay unidades elegibles, se realiza un intento estocástico de reproducción con probabilidad 0.045 por paso. La descendiente nace cerca de la progenitora, hereda su estado interno, emisión, respuesta y movilidad con pequeñas variaciones, conserva una referencia de linaje y recibe un enlace inicial moderado con su progenitora.

No queda asignada de forma permanente a una organización: sus relaciones posteriores con cualquier unidad dependen de la evolución de la red global. El linaje no equivale a pertenencia organizativa.

## 4. Relaciones y organizaciones

La red global evoluciona mediante relaciones dependientes de la proximidad espacial y de la compatibilidad de las respuestas locales al campo. Los enlaces pueden reforzarse o debilitarse. No se ordena al sistema que fusione o fragmente estructuras.

Las organizaciones se identifican como componentes conexos de la red con un umbral de relación de 0.16. Este umbral es una convención computacional, no una frontera física ni una constante de la teoría. La fusión o fragmentación se entiende como cambio en los componentes conexos; no se programa una operación explícita de fusión o división.

## 5. Parámetros principales

- Semilla: 20261202.
- Dominio: 10 × 10; malla 100 × 100.
- Pasos: 1800; paso temporal: 0.012.
- Difusión: 0.075; relajación: 0.12.
- Ganancia de memoria: 0.16; decaimiento: 0.025.
- Ganancia de emisión: 0.34; anchura gaussiana: 0.34.
- Umbral de enlace: 0.16.
- Umbral de reproducción: 0.22; probabilidad de intento con unidades elegibles: 0.045.
- Capacidad máxima técnica: 100 unidades.

## 6. Resultado de la ejecución

| Magnitud | Resultado |
|---|---:|
| Estructuras iniciales | 7 |
| Unidades iniciales | 29 |
| Unidades finales | 55 |
| Nacimientos registrados | 26 |
| Organizaciones finales | 2 |
| Tamaños finales | 31 y 24 |
| Enlaces entre linajes distintos sobre el umbral | 86 |
| Media absoluta del campo final | 0.190741 |
| Máximo absoluto del campo final | 3.329995 |
| Media absoluta de la memoria final | 0.051527 |

## 7. Observación, interpretación e hipótesis

### Observado

- La población pasó de 29 a 55 unidades mediante 26 nacimientos.
- La red global desarrolló enlaces efectivos entre unidades de distintos linajes.
- Al final, el criterio de componentes conexos identificó dos organizaciones, con 31 y 24 unidades.
- Las siete agrupaciones iniciales dejaron de corresponder uno a uno con las organizaciones finales.

### Interpretación

Con estas reglas y parámetros, una red iniciada a partir de siete estructuras puede evolucionar hacia un número diferente de organizaciones. La reproducción aumenta el número de unidades, mientras que las relaciones globales permiten que unidades de distinto origen formen agrupaciones comunes.

### Hipótesis abierta

La interacción entre unidades y campo, junto con la reproducción y la evolución de relaciones globales, podría ser suficiente para generar reorganizaciones colectivas sin especificar de antemano la forma final de las organizaciones. Esta ejecución es compatible con esa hipótesis, pero una sola semilla no permite afirmar que el resultado sea general o inevitable.

## 8. Alcance y límites

- Es un modelo computacional exploratorio, no una simulación validada de un sistema físico conocido.
- La reproducción es una regla explícita del modelo; no se afirma que haya surgido espontáneamente sin mecanismo.
- Las relaciones, umbrales y probabilidades son elecciones de modelización, no constantes físicas.
- La identificación de organizaciones depende del umbral 0.16.
- Se ha ejecutado una semilla; el resultado documenta esta realización concreta.
- La versión 0.6 permanece intacta como referencia. La 0.7 es una evolución independiente.
- No se ha demostrado gravedad, emergencia física, conservación física de información ni equivalencia con estructuras materiales.

## 9. Conclusión provisional

La versión 0.7 implementa la reproducción de unidades y sustituye las fronteras relacionales cerradas por una red global dinámica. En la ejecución realizada, 29 unidades iniciales dieron lugar a 55 unidades y dos organizaciones finales, con enlaces entre linajes diferentes. Se obtiene una primera realización computacional en la que el número y la composición de las organizaciones pueden cambiar como consecuencia de las reglas de interacción y reproducción.

La siguiente discusión debe centrarse en qué significa una organización cuando sus unidades pueden cambiar de agrupación, no en dar por supuesta su indivisibilidad.

**Autoría:** José María Pérez Rodríguez (JMPR)  
**Proyecto:** Génesis DIG — Nivel +1, versión 0.7.
