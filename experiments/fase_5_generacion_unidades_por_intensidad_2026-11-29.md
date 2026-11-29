# Génesis DIG — Fase 5: primera ejecución del mecanismo de generación por intensidad
**Autor:** José María Pérez Rodríguez (JMPR)  
**Fecha:** 2026-11-29  
**Estado:** primera prueba exploratoria; reglas y umbral provisionales.

## 1. Objetivo
Probar si una población de unidades colectivas procedentes de fase 4 puede ampliarse mediante una regla sencilla: una unidad cuya intensidad alcanza un umbral interactúa con su unidad más cercana y genera una nueva unidad.

## 2. Regla aplicada
Para una unidad generadora A y su unidad asociada B:
- A debe tener intensidad I_A >= umbral.
- B es la unidad más cercana entre las unidades existentes al inicio de la ronda, usando distancia euclídea en las propiedades Afinidad e Intensidad: d(A,B)=sqrt((A_A-A_B)^2+(I_A-I_B)^2).
- Se crea una hija C con la media aritmética de las propiedades originales de A y B: A_C=(A_A+A_B)/2; I_C=(I_A+I_B)/2; T_C=(T_A+T_B)/2.
- A cede la mitad de su intensidad: I_A_nueva=I_A_original/2.
- B conserva todas sus propiedades.
- Las unidades progenitoras permanecen.
- En esta primera ronda, cada unidad puede participar como máximo en una pareja y las parejas se resuelven usando la población congelada al inicio. Las hijas no participan hasta la ronda siguiente. Esta convención evita duplicar el mismo encuentro y evita cascadas dentro de una misma ronda; deberá compararse en pruebas posteriores.

## 3. Población inicial
Se reconstruyeron las 12 unidades colectivas de fase 4 a partir de las composiciones de sus miembros y del conjunto de propiedades de fase 3 ya empleado en los experimentos anteriores.

| Unidad | Miembros | Afinidad | Intensidad | Transformación |
|---|---|---:|---:|---:|
| TA1 | U5, D10, D4 | 0.357667 | 0.590000 | 0.558667 |
| TA2 | D8, C3, U3 | 0.441000 | 0.473333 | 0.399333 |
| TA3 | D7, D6, D3 | 0.484667 | 0.506667 | 0.514333 |
| TA4 | C4, D5, U2 | 0.611000 | 0.423333 | 0.470000 |
| TB1 | U1, C1, C2 | -0.663333 | 0.455000 | 0.263333 |
| TB2 | C1, C2, D1 | -0.586667 | 0.403333 | 0.281667 |
| TB3 | C2, D1, D2 | -0.673333 | 0.451000 | 0.278333 |
| TB4 | D1, D2, D9 | -0.663333 | 0.455333 | 0.263333 |
| TC1 | U4 | -0.030000 | 0.050000 | 0.380000 |
| TC2 | U6 | -0.150000 | 0.000000 | 0.560000 |
| TC3 | U4 | -0.030000 | 0.050000 | 0.380000 |
| TC4 | U6 | -0.150000 | 0.000000 | 0.560000 |

## 4. Sensibilidad al umbral
Se probaron tres umbrales, sin declararlos constantes definitivas:

| Umbral de intensidad | Unidades generadas |
|---:|---:|
| 0.45 | 4 |
| 0.50 | 2 |
| 0.55 | 1 |

La primera ejecución detallada usa 0.45 como umbral exploratorio, porque permite observar más de un evento sin activar a toda la población.

## 5. Resultado con umbral 0.45
Se generaron cuatro unidades nuevas:

| Hija | Generadora (A) | Pareja más cercana (B) | Afinidad hija | Intensidad hija | Transformación hija | Intensidad restante de A |
|---|---|---|---:|---:|---:|---:|
| N1 | TA1 | TA2 | 0.399333 | 0.531667 | 0.479000 | 0.295000 |
| N2 | TA3 | TA4 | 0.547833 | 0.465000 | 0.492167 | 0.253333 |
| N3 | TB4 | TB1 | -0.663333 | 0.455167 | 0.263333 | 0.227667 |
| N4 | TB3 | TB2 | -0.630000 | 0.427167 | 0.280000 | 0.225500 |

Población: 12 unidades iniciales + 4 nuevas = 16 unidades al finalizar la ronda.

Las unidades acompañantes B no transfirieron intensidad y conservaron sus propiedades. Las unidades generadoras A cedieron la mitad de su intensidad original. Las propiedades de cada hija se calcularon con las medias de los valores originales de ambos progenitores, antes de la cesión.

## 6. Interpretación
- El mecanismo permite aumentar la población sin imponer de antemano el número ni la forma de los nuevos grupos.
- El umbral controla fuertemente el ritmo de generación: en este conjunto, bajar de 0.50 a 0.45 duplica las hijas (de 2 a 4); subir a 0.55 deja solo una.
- La regla produce descendientes intermedios en las tres propiedades, mientras que la intensidad de la unidad generadora disminuye.
- Esta prueba todavía no demuestra una capacidad generativa espontánea de la naturaleza ni de DIG: muestra el comportamiento del mecanismo computacional que hemos definido.

## 7. Decisiones provisionales y límites
1. El umbral 0.45 es un valor de prueba, no una constante fundamental.
2. La proximidad se calculó con afinidad e intensidad, siguiendo la representación usada para proximidad en fases anteriores. Debe confirmarse si transformación debe entrar también en la distancia.
3. Se permitió que cada unidad participara en una sola pareja por ronda. Es una convención para evitar doble emparejamiento; no se ha demostrado que sea necesaria.
4. Las hijas no participan en la misma ronda en que nacen. En rondas sucesivas sí podrán hacerlo si superan el umbral.
5. No se introdujeron desaparición, transformación de progenitores aparte de la cesión de intensidad, memoria ni selección adicional.
6. Los resultados dependen del conjunto de 12 unidades de fase 4 reconstruido y de las convenciones anteriores.

## 8. Próximo paso
Ejecutar varias rondas con el mismo mecanismo, dejando que las hijas entren en la población en la ronda siguiente. Registrar crecimiento, unidades que vuelven a superar el umbral, distribución de propiedades y agrupaciones resultantes. Mantener el umbral como parámetro experimental y evitar añadir reglas adicionales antes de observar el comportamiento.
