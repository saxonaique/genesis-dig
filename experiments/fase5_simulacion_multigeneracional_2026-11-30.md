# Fase 5 — Simulación multigeneracional por intensidad

**Autor:** José María Pérez Rodríguez (JMPR)  
**Fecha:** 30 de noviembre de 2026  
**Estado:** ejecución experimental reproducible; reglas de emparejamiento provisionales.

## Pregunta

¿Qué dinámica de reproducción aparece cuando una unidad con intensidad igual o superior a 0,45 genera una hija junto a su unidad más cercana?

## Reglas aplicadas

1. Población inicial: las 12 unidades colectivas TA1–TC4 de la fase 4.
2. Umbral provisional: intensidad ≥ 0,45.
3. Proximidad: distancia euclídea en el plano Afinidad–Intensidad.
4. Cada unidad puede intervenir como máximo en una pareja por ronda.
5. Se procesan las unidades elegibles en el orden de la población. La población queda congelada al inicio de cada ronda y las hijas no participan hasta la siguiente.
6. La hija recibe la media aritmética de Afinidad, Intensidad y Transformación de los valores originales de ambos participantes al inicio de la ronda.
7. Solo la unidad generadora reduce su intensidad a la mitad. La acompañante no cambia.
8. Las unidades progenitoras permanecen en el sistema.
9. No se incorpora memoria, desaparición ni otras reglas.

## Resultados

Se ejecutaron 20 rondas, fijadas como límite de observación de esta corrida, no como condición de parada natural.

- Población inicial: 12 unidades.
- Nuevas unidades: 43.
- Población final: 55.
- Reproducciones por ronda: 4 en la ronda 1; 3 en la ronda 2; 2 por ronda desde la ronda 3 hasta la 20.
- La simulación seguía produciendo descendientes en la ronda 20; por tanto, no se observó una detención espontánea.

### Primera ronda

| Generadora | Acompañante | Hija | Intensidad hija | Intensidad restante generadora |
|---|---|---|---:|---:|
| TA1 | TA2 | R1N1 | 0,5316665 | 0,295000 |
| TA3 | TA4 | R1N2 | 0,4650000 | 0,2533335 |
| TB1 | TB4 | R1N3 | 0,4551665 | 0,227500 |
| TB3 | TB2 | R1N4 | 0,4271665 | 0,225500 |

La hija recibe la media de las intensidades originales. La mitad se aplica únicamente a la intensidad restante de la generadora. Esta distinción corrige la confusión detectada en el cálculo preliminar.

## Observaciones

- Se observan dos líneas persistentes de reproducción, una en el conjunto de afinidad positiva y otra en el conjunto de afinidad negativa.
- En la línea positiva, las propiedades de los descendientes se aproximan progresivamente a valores cercanos a A=0,413222, I=0,512222 y T=0,452444.
- En la línea negativa, las parejas sucesivas son casi coincidentes en A e I, y las hijas mantienen aproximadamente A=-0,663333 e I=0,455222.
- La población crece de forma sostenida durante las 20 rondas observadas.

## Interpretación provisional

La regla actual puede producir cadenas de descendencia y convergencia de propiedades en determinadas líneas. No demuestra que exista una dinámica general de crecimiento ilimitado: el resultado depende de las condiciones iniciales, del umbral, de la métrica de proximidad y, especialmente, del orden secuencial usado para resolver parejas.

## Limitaciones y siguiente comprobación

- El orden de procesamiento es una convención determinista y puede introducir sesgo. Debe compararse con otros órdenes y con una resolución simultánea de parejas.
- La distancia usa solo Afinidad e Intensidad; Transformación no interviene en la selección de pareja.
- El umbral 0,45 es provisional.
- No se ha añadido memoria ni se ha estudiado todavía herencia informacional.
- Antes de cerrar la fase, conviene realizar pruebas de sensibilidad del orden de emparejamiento y del umbral.

## Código

El script asociado es `fase5_simulacion_multigeneracional_2026-11-30.py`. Usa únicamente la biblioteca estándar de Python y contiene las condiciones iniciales y reglas completas.

---
**JMPR — Génesis DIG**
