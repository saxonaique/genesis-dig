# Génesis DIG — Criterio de candidata auténtica y decisión de apertura de DIG-006

**Autoría:** José María Pérez Rodríguez (JMPR)  
**Fecha:** 2026-12-08  
**Repositorio:** `saxonaique/genesis-dig`  
**Estado:** criterio metodológico fijado; DIG-006 sustantivo permanece cerrado/no abierto.

## 1. Principio rector

La ausencia de una candidata auténtica es un resultado legítimo de investigación. No constituye un hueco que deba rellenarse diseñando fórmulas, asignaciones o aproximaciones retrospectivas. Antes de proponer cualquier candidata nueva se revisarán los registros históricos, códigos, configuraciones y respaldos previos de Génesis DIG.

Si el material histórico disponible no contiene una candidata que cumpla los requisitos siguientes, se registrará expresamente que no hay candidata admisible con la documentación disponible.

## 2. Requisitos previos de una candidata auténtica

Todos los requisitos son necesarios. La falta de cualquiera impide su admisión a evaluación sustantiva y conduce a descarte o suspensión, según la causa.

### A. Origen y trazabilidad

1. **Existencia previa o recuperación verificable.** La candidata debe proceder de un registro, código, configuración o definición preexistente, o de archivos/respaldos cuya recuperación sea verificable. No se admite reconstrucción de memoria ni variantes inventadas ad hoc para ajustarse al resultado buscado.
2. **Resolución estricta de C5.** C5 solo dejará de estar suspendido si se recupera su regla original exacta de asignación y pertenencia. Si no se recupera, permanece suspendido. No se permiten aproximaciones ni sustituciones.
3. **Regla previa y explícita.** La definición y la regla de aplicación sobre el dominio
   `D_N = {T_0, T_1, ..., T_N}`, con `T_n = δ^n(s_0)`, deben estar formuladas antes de observar cómo puntúan en la prueba.

### B. No trivialidad y no colapso representacional

1. Debe superar la criba previa de equivalencia representacional `≅_R`: no puede ser un mero cambio de notación, reordenación de filas/entradas o reetiquetado biyectivo sobre un vocabulario externo `V`.
2. No puede reducirse al índice o a la cadena unaria: profundidad `n`, conteo de iteraciones de `δ` ni predicados externos ya cubiertos en DIG-001–005.
3. No puede ser arbitrariedad pura: una elección libre de etiquetas en `V` sin justificación formal independiente no es candidata auténtica.

### C. Compatibilidad con el marco y los guardrails

1. No modifica el núcleo `E2 + R-NE + G1`.
2. No incorpora G2 al núcleo, no promueve `γ` más allá de herramienta auxiliar exclusivamente formal y no da por establecido E3.
3. No abre ni adelanta el Problema 12 y respeta el cierre provisional de los Problemas 1–11.
4. No reifica el dominio ni el criterio en magnitudes físicas, espacio, geometría, sucesión temporal, dinámica, pluralidad física previa, componentes, partes, relaciones constitutivas, información, entropía u observadores.

## 3. Evaluación F5 y regla de decisión

Una candidata auténtica que cumpla todos los requisitos previos podrá someterse a F5-A, F5-B y F5-C. Los filtros son excluyentes: no hay compensación entre ellos ni ajustes retrospectivos.

| Resultado | Decisión sobre DIG-006 sustantivo | Consecuencia |
|---|---|---|
| No existe candidata auténtica, o no supera cualquiera de los requisitos previos | Permanece cerrado/no abierto | Registrar la ausencia o el resultado negativo; conservar los resultados sin fabricar alternativas. |
| Candidata auténtica, pero F5-A, F5-B o F5-C queda incompleto o no se supera | Permanece cerrado/no abierto; candidata suspendida o descartada según la causa | Registrar el motivo concreto. No abrir la fase sustantiva. |
| Supera F5-A, F5-B y F5-C de forma limpia | Se evalúa una apertura acotada de DIG-006 sustantivo | Solo acredita admisibilidad metodológica de la comparación. No demuestra por sí sola independencia estructural ni modifica el núcleo. |

Superar F5 no equivale a demostrar que la candidata aporta una estructura independiente de G1. Esa cuestión requeriría evaluación posterior y separada.

## 4. Estado de referencia preservado

- **DIG-001–005:** cerrados en el análisis; DIG-005 consolidado formalmente con demostración inductiva corregida. El archivo reproducible completo de estos experimentos sigue pendiente de incorporación local y verificación total en GitHub.
- **Preauditoría DIG-006:** ejecución comunicada de 10/10 pruebas; registro subido a GitHub.
- **Preparación DIG-006, `preparacion-dig-006-controles-001`:** ejecutada y revalidada, 8/8 pruebas; 7/7 hashes del manifiesto verificados; `SHA256SUMS.txt` incorporado; `REVALIDACION_2026-12-08.md` en GitHub. El ZIP binario permanece pendiente de subir al repositorio.
- **Protocolo F5:** consolidado (F5-A, F5-B, F5-C; perfiles A–D; cinco veredictos sin compensaciones).
- **C5:** suspendido por falta de especificación original exacta; no reconstruir de memoria ni sustituir por ejemplos inventados.
- **DIG-006 sustantivo:** cerrado/no abierto; condicionado a la existencia de una candidata auténtica que merezca evaluación bajo F5.
- **Problemas 1–11:** cerrados provisionalmente.
- **Problema 12:** reservado, sin abrir.
- **Núcleo vigente:** E2 + R-NE + G1, intacto.
- **G2:** fuera del núcleo.
- **γ:** herramienta auxiliar exclusivamente formal.
- **E3:** no establecido.
- **Guardrails:** intactos; no introducir espacio, geometría, sucesión temporal, dinámica, pluralidad física previa, componentes, partes, relaciones constitutivas, información, entropía u observadores, ni reificar el formalismo.

## 5. Regla operativa para la continuación

La primera tarea ante cualquier futura búsqueda de candidata será revisar los registros históricos, códigos, configuraciones y respaldos preexistentes. Solo se documentará una candidata si su procedencia y regla exacta pueden verificarse. Si no aparece ninguna, se registrará ese resultado negativo y DIG-006 sustantivo seguirá cerrado.

Este documento fija un criterio metodológico de admisión y apertura; no declara que exista actualmente una candidata admisible ni inicia DIG-006 sustantivo.
