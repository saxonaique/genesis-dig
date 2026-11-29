# Génesis DIG — Comparación estructural de los núcleos de fase 4 con niveles 2 y 3
**Fecha:** 29 de noviembre de 2026  
**Autor:** José María Pérez Rodríguez (JMPR)  
**Estado:** análisis comparativo; fase 4 abierta.

## 1. Pregunta
¿En qué se diferencian los núcleos de los clústeres de fase 4 de las organizaciones de fase 3 y de las configuraciones de fase 2? ¿La diferencia indica una nueva propiedad organizativa o puede explicarse por las reglas de interacción y la operación de promedio?

## 2. Reconstrucción de fase 4
Se reconstruyeron las 20 configuraciones de partida y las 12 unidades colectivas T-A, T-B y T-C descritas en el informe de núcleos de fase 4.
Se recorrieron las 66 parejas de unidades colectivas y las 354 comparaciones internas. La regla de interacción fue A1*A2 > 0 e I1+I2 >= 0.6; cada resultado es la media aritmética de A, I y T de las dos configuraciones progenitoras.
Se obtuvieron 109 registros de interacción. Debido al solapamiento entre unidades T-B y la repetición de T-C, esos registros no son independientes.
Hay 72 parejas subyacentes distintas de configuraciones progenitoras, 57 resultados numéricos distintos y 51 resultados que no coinciden con ninguna de las 20 configuraciones iniciales. Seis resultados coinciden con configuraciones anteriores.

## 3. Topología de fase 4
Grafo: un nodo por cada uno de los 57 resultados distintos; conexión si |ΔA| <= 0.3 y |ΔI| <= 0.3.
- Componente positiva: 41 nodos, 620 aristas, densidad 0.7561, transitividad 0.8572, 5.425 triángulos.
- Componente negativa: 16 nodos, 113 aristas, densidad 0.9417, transitividad 0.9505, 474 triángulos.
- Núcleo máximo positivo: 24-core con 25 nodos.
- Núcleo máximo negativo: 13-core con 14 nodos.
- Coreness positiva: 13:1; 15:2; 16:1; 20:3; 21:1; 23:8; 24:25.
- Coreness negativa: 11:2; 13:14.

## 4. Comparación topológica con fase 3
Se aplicó exactamente el mismo criterio de proximidad a las 20 configuraciones originales de fase 3:
- A (12 nodos): 36 aristas, densidad 0.5455, transitividad 0.7277; núcleo máximo 5-core de 7 nodos. Coreness: 2:1; 3:1; 4:3; 5:7.
- B (6 nodos): 12 aristas, densidad 0.8, transitividad 0.8462; núcleo máximo 4-core de 5 nodos. Coreness: 2:1; 4:5.
- C (2 nodos): 1 arista, densidad 1; núcleo 1-core de 2 nodos.
En fase 3, el conjunto completo de 20 configuraciones tenía 49 aristas y densidad 0.2579, distribuido en tres componentes de tamaños 12, 6 y 2.

Comparación de núcleos normalizados (k/(n-1)):
- Fase 3 A: 5/11 = 0.455; fase 4 positiva: 24/40 = 0.600.
- Fase 3 B: 4/5 = 0.800; fase 4 negativa: 13/15 = 0.867.
Los núcleos de fase 4 tienen mayor coreness relativa y mayor transitividad que sus agrupaciones de origen. Sin embargo, k-core depende del tamaño, densidad y estructura de la red; no debe interpretarse como una magnitud universal de complejidad.

## 5. Comparación con fase 2
Para las seis unidades iniciales U1-U6, el mismo grafo de proximidad produce:
- 2 aristas, densidad 0.1333;
- 4 nodos en el 1-core y 2 aislados (coreness 0);
- núcleo máximo 1-core, de 4 nodos.
Por tanto, el patrón topológico se intensifica desde la configuración inicial hasta las agrupaciones de fase 3 y los resultados de fase 4. Esta comparación describe el modelo y sus reglas, no una ley general de la naturaleza.

## 6. Cambios en la distribución de propiedades
Comparación de desviaciones típicas (poblacionales) de las variables de las configuraciones:
- Fase 3 A: SD(A,I,T) = (0.2358, 0.1579, 0.2110).
- Fase 4 positiva: SD(A,I,T) = (0.1693, 0.1053, 0.1397).
La dispersión disminuye aproximadamente un 28–34 % en las tres variables.
- Fase 3 B: SD(A,I,T) = (0.1614, 0.1204, 0.0647).
- Fase 4 negativa: SD(A,I,T) = (0.1108, 0.0817, 0.0453).
La dispersión disminuye aproximadamente un 30–32 %.

Este estrechamiento es coherente con la operación de promedio: los puntos medios tienden a concentrarse entre los valores progenitores. Esa contracción numérica favorece que las configuraciones resultantes queden más próximas bajo el umbral de grafo, aumentando densidad, triángulos y coreness.

## 7. Diagnóstico de procedencia
- Las 41 configuraciones del componente positivo proceden de interacciones T-A/T-A.
- Las 16 del componente negativo proceden de T-B/T-B y T-B/T-C.
- No se produjeron interacciones T-A/T-B ni T-A/T-C.
- La regla A1*A2 > 0 impide por construcción mezclar afinidades de signo opuesto.
- La regla de intensidad filtra los pares antes de promediar.
- Los solapamientos entre T-B y las repeticiones de T-C hacen que varios registros repitan los mismos progenitores o resultados.

Por tanto, la separación positiva/negativa no es evidencia independiente de memoria, atracción o autonomía colectiva: está favorecida directamente por la regla y por cómo se formaron las unidades.

## 8. Interpretación
**Observado:** fase 4 produce más resultados distintos que el conjunto inicial, dos componentes densos, núcleos internos grandes y mayor cohesión topológica que las agrupaciones de fase 3 bajo el mismo criterio de grafo.

**Mecanismo suficiente conocido:** la combinación de (a) selección de parejas de igual signo, (b) umbral de intensidad, (c) promediado de sus parámetros y (d) umbral de proximidad posterior. El promedio reduce la dispersión de los valores; esa reducción aumenta la probabilidad de conexiones y núcleos densos.

**Hipótesis todavía abierta:** además de ese efecto matemático, podría haber una organización colectiva genuina que preserve o transforme relaciones. Los datos actuales no la aíslan.

## 9. Conclusión
La fase 4 presenta núcleos topológicamente más cohesionados que los clústeres de fase 3 y las configuraciones iniciales de fase 2. Sin embargo, una parte importante —y posiblemente suficiente— de ese aumento se explica por la selección por signo y el promedio, que contrae la dispersión de las propiedades y eleva la conectividad.

El hallazgo útil no es todavía «emergió una nueva fuerza organizativa», sino que el paso de configuraciones a resultados promediados puede producir núcleos colectivos densos. Para atribuir una propiedad nueva a las unidades colectivas habría que separar el efecto de la regla de promedio del efecto de la organización interna, sin introducir una regla diseñada para fabricar el resultado.

**Autor: José María Pérez Rodríguez (JMPR).**
