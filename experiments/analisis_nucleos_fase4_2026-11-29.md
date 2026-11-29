# Génesis DIG — Análisis de núcleos de la fase 4
**Fecha:** 29 de noviembre de 2026  
**Autor:** José María Pérez Rodríguez (JMPR)  
**Estado:** análisis exploratorio reproducible; fase 4 abierta.

## 1. Objetivo
Examinar si las configuraciones producidas en la fase 4 forman clústeres y si esos clústeres contienen núcleos internos, siguiendo el análisis topológico aplicado anteriormente a los niveles 2 y 3.

## 2. Datos y construcción de las unidades colectivas
Se utilizaron las 20 configuraciones de la reconstrucción de fase 3:
- A: C3, C4, D3, D4, D5, D6, D7, D8, D10, U2, U3, U5.
- B: U1, C1, C2, D1, D2, D9.
- C: U4, U6.

Se construyeron 12 unidades colectivas:
- T-A1 = U5, D10, D4
- T-A2 = D8, C3, U3
- T-A3 = D7, D6, D3
- T-A4 = C4, D5, U2
- T-B1 = U1, C1, C2
- T-B2 = C1, C2, D1
- T-B3 = C2, D1, D2
- T-B4 = D1, D2, D9
- T-C1 = U4
- T-C2 = U6
- T-C3 = U4
- T-C4 = U6

Las particiones T-A distribuyen las doce configuraciones A en cuatro grupos de tres. Las T-B son ventanas solapadas de tres sobre las seis configuraciones B. Las T-C repiten las dos configuraciones C en cuatro unidades individuales. Por tanto, las 12 unidades no son independientes: existe solapamiento deliberado por insuficiencia de configuraciones B y C.

## 3. Regla de interacción y generación
Se examinaron las 66 parejas no ordenadas de unidades colectivas. Para cada pareja se recorrieron todas las parejas cruzadas de configuraciones internas. Se conservó la regla previa:
- interacción si A1 × A2 > 0;
- y si I1 + I2 ≥ 0,6.
El resultado de una interacción es la media aritmética de A, I y T de las dos configuraciones participantes.

Se obtuvieron 109 registros de interacción:
- T-A/T-A: 51
- T-B/T-B: 54
- T-B/T-C: 4
- los demás tipos: 0.

Debido al solapamiento de las unidades, los 109 registros no son acontecimientos independientes ni equivalen a 109 configuraciones distintas.

## 4. Reconstrucción de configuraciones
Al deduplicar por los tres valores (A, I, T), aparecen:
- 57 configuraciones distintas de fase 4;
- 6 coinciden con alguna de las 20 configuraciones originales;
- 51 son distintas de todas las configuraciones originales.

**Corrección de auditoría:** una comunicación anterior afirmó 68 configuraciones distintas y 64 nuevas. Esa cifra fue incorrecta. El recálculo reproducible da 57 distintas y 51 nuevas.

## 5. Grafo de proximidad y clústeres
Cada configuración distinta se representa como un nodo. Se conecta un par si:
- |ΔA| ≤ 0,3
- |ΔI| ≤ 0,3

Resultado para fase 4:
- nodos: 57
- aristas: 733
- densidad: 0,4593
- componentes conexos: 2, de tamaños 41 y 16.

Componente 1 (familia positiva):
- 41 nodos
- 620 aristas
- densidad: 0,7561
- grado mínimo/medio/máximo: 13 / 30,244 / 36
- sin puentes ni puntos de articulación.

Componente 2 (familia negativa):
- 16 nodos
- 113 aristas
- densidad: 0,9417
- grado mínimo/medio/máximo: 11 / 14,125 / 15
- sin puentes ni puntos de articulación.

La pertenencia de las componentes es coherente con su procedencia: la componente de 41 resultados procede de T-A/T-A; la de 16 procede principalmente de T-B/T-B, con resultados T-B/T-C. No hubo interacciones T-A/T-B ni T-A/T-C.

## 6. Análisis de núcleos (k-core)
Se aplicó descomposición k-core. Un k-core es un subgrafo máximo en el que cada nodo tiene al menos k conexiones dentro del propio subgrafo. Es una medida topológica de cohesión, no una prueba de núcleo físico o causal.

Componente 1, tamaño 41:
- núcleo máximo: 24-core
- contiene 25 de los 41 nodos
- los 16 restantes se distribuyen en capas de coreness 13, 15, 16, 20, 21 y 23.
- distribución de coreness: 13:1; 15:2; 16:1; 20:3; 21:1; 23:8; 24:25.

Componente 2, tamaño 16:
- núcleo máximo: 13-core
- contiene 14 de los 16 nodos
- los dos restantes tienen coreness 11.

Por tanto, ambos clústeres presentan núcleos internos densamente conectados. El núcleo positivo es mayor en tamaño absoluto; el negativo es más compacto y presenta mayor densidad global.

## 7. Sensibilidad al umbral
Se repitió la construcción del grafo variando simultáneamente los límites de proximidad de A e I:

| Umbral | Componentes | Núcleo máximo componente 1 | Núcleo máximo componente 2 |
|---|---:|---:|---:|
| 0,20 | 41 + 16 | 17-core (26 nodos) | 9-core (14 nodos) |
| 0,25 | 41 + 16 | 21-core (25 nodos) | 12-core (13 nodos) |
| 0,30 | 41 + 16 | 24-core (25 nodos) | 13-core (14 nodos) |
| 0,35 | 41 + 16 | 28-core (29 nodos) | 14-core (16 nodos) |
| 0,40 | 41 + 16 | 31-core (32 nodos) | 15-core (16 nodos) |

La separación en dos componentes permanece estable en este intervalo. El tamaño exacto de los núcleos cambia con el umbral, como es esperable; por ello no debe atribuirse carácter absoluto a una frontera concreta.

## 8. Comparación con la organización original de 20 configuraciones
Con el mismo criterio de proximidad, las 20 configuraciones de partida forman:
- 3 componentes de tamaños 12, 6 y 2;
- 49 aristas;
- densidad 0,2579.

Las 57 configuraciones únicas de fase 4 forman:
- 2 componentes de tamaños 41 y 16;
- 733 aristas;
- densidad 0,4593.

La organización resultante es más conectada y las tres agrupaciones originales quedan reorganizadas en dos componentes. Sin embargo, la continuidad de las familias positivas y negativas está favorecida por la propia regla de interacción, que exige afinidades del mismo signo, y por la composición de las unidades. No es evidencia independiente de memoria ni de una fuerza de agrupación emergente.

## 9. Interpretación y límites
**Observado:**
1. La fase 4 genera 51 configuraciones distintas de las 20 originales.
2. Las configuraciones únicas se organizan en dos componentes densos.
3. Ambos componentes contienen núcleos k-core claros.
4. La separación en dos componentes resiste la variación del umbral entre 0,20 y 0,40.
5. El núcleo negativo es proporcionalmente más compacto; el positivo contiene más nodos y un núcleo absoluto mayor.

**Interpretación prudente:**
La fase 4 presenta una organización topológica más conectada que el conjunto de partida, con dos núcleos diferenciados. Esto es un resultado estructural interesante para la hipótesis de organizaciones de orden superior.

**No demostrado:**
- que los núcleos sean entidades autónomas;
- que exista memoria o una fuerza de atracción entre configuraciones;
- que la complejidad emergente haya aumentado en sentido general;
- que las propiedades colectivas se hayan derivado sin depender de las reglas impuestas.

La reutilización de configuraciones en T-B y T-C introduce multiplicidad de registros y debe eliminarse en una futura prueba de independencia, no corregirse inventando datos.

## 10. Conclusión
La fase 4 sí presenta dos clústeres con núcleos internos. El componente positivo contiene un 24-core de 25 configuraciones; el negativo, un 13-core de 14 configuraciones. La partición en dos componentes es robusta al intervalo de umbrales probado. Es un resultado topológico reproducible dentro del modelo actual, pero todavía no demuestra emergencia causal ni autonomía de las unidades colectivas.

**Autor: José María Pérez Rodríguez (JMPR).**
