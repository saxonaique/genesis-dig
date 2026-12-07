# DIG-006 — Prueba preparatoria de consistencia y reducción
**Experimento:** DIG-006-PREP-CONTROLS-001  
**Autoría:** JMPR  
**Estado:** controles preparatorios ejecutados; DIG-006 sustantivo no abierto.

## 1. Objetivo
Comprobar si el procedimiento distingue: identidad descriptiva, reetiquetado biyectivo, reordenación/cambio de notación, asignación externa arbitraria y regla externa previamente declarada. No se busca demostrar independencia estructural.

## 2. Dominio y firma
Dominio finito D_5 = {T_0, ..., T_5}, con T_n = delta^n(s_0).  
Vocabulario principal V = {A, B}; en el control de reetiquetado se usa {X, Y}.  
El núcleo E2 + R-NE + G1 permanece intacto. G2 queda fuera del núcleo; gamma es auxiliar formal; E3 no se establece; Problema 12 permanece reservado.

## 3. Procedimiento
- **P1 — reducción conocida a G1:** comparación de la partición inducida por cada asignación con una biblioteca finita declarada de patrones ya examinados: partición constante, singleton/identidad y residuos módulo 2, 3 y 4. Es una criba limitada, NO una prueba universal de independencia respecto de toda función de n.
- **P2 — normalización de etiquetas:** se compara la partición del dominio inducida por la igualdad de valores, eliminando nombres mediante firma canónica de bloques. Así se detectan reetiquetados biyectivos.
- **P3 — invariancia de presentación:** se restaura el orden canónico del dominio y se excluye la notación superficial de la firma semántica. En cada caso se comprobó también la invariancia al invertir el orden de presentación.

Dos descripciones son representacionalmente equivalentes en esta prueba si inducen la misma partición del dominio tras normalizar el orden. Esta equivalencia externa no es la equivalencia E2.

## 4. Resultados
| Caso | Resultado | Veredicto |
|---|---|---|
| 1. Idéntico | Misma partición y misma descripción | Sin diferencia |
| 2. Reetiquetado biyectivo | Mismo patrón de clases pese a cambiar A/B por X/Y | Artefacto representacional |
| 3. Reordenación/notación | La normalización recupera el mismo patrón; P3 invariante | Artefacto representacional |
| 4. Asignación externa arbitraria | Partición distinta que sobrevive a la normalización; regla marcada como manual/post hoc | No acredita independencia estructural |
| 5. Regla externa declarada previamente | Partición distinta y regla identificada en el fixture antes de ejecutar el script | Candidata únicamente a examen posterior |

**Pruebas automatizadas:** 8/8 superadas.  
**Ejecución:** correcta; JSON de resultados generado.  
**P3:** invariancia al invertir la presentación verificada en los cinco casos.  
**P1:** un test específico confirma que el patrón de paridad se reconoce como residuo módulo 2, evitando que una variante ya examinada en DIG-003 pase como novedad.

## 5. Interpretación y límites
1. P2 elimina cambios de nombres, pero no elimina patrones distintos de asignación.
2. Una partición distinta puede ser enteramente arbitraria. Su persistencia tras normalizar no acredita estructura constitutiva.
3. La regla del caso 5 está predeclarada dentro del fixture de control. Esto prueba que el procedimiento puede etiquetar una regla previamente fijada; NO aporta una justificación externa independiente ni supera por sí mismo F5-A/B/C.
4. P1 solo cubre la biblioteca finita indicada. No demuestra que cualquier patrón no coincidente sea independiente de G1; sobre un dominio finito, cualquier asignación puede codificarse como tabla indexada por los términos.
5. Por tanto, el resultado no identifica ninguna candidata estructural válida. La batería verifica controles metodológicos, no la existencia de independencia estructural.

## 6. Conclusión
Los cinco controles producen los veredictos previstos. El procedimiento distingue equivalencia representacional de diferencias de asignación, pero no puede convertir una diferencia externa en evidencia de independencia estructural. El caso 5 queda como ejemplo sintético para examen posterior, no como candidata real ni como apertura de DIG-006.

**Estado final:** DIG-006 permanece en fase preparatoria. No se modifica E2 + R-NE + G1, no se incorpora G2, no se establece E3 y el Problema 12 sigue reservado.
