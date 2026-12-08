# Génesis DIG — Revisión histórica de candidatas y reglas preexistentes para DIG-006

**Autoría:** José María Pérez Rodríguez (JMPR)  
**Fecha:** 2026-12-08  
**Repositorio:** `saxonaique/genesis-dig`  
**Estado:** revisión documental y de código realizada sobre los archivos recuperados; DIG-006 sustantivo permanece cerrado/no abierto.

## 1. Pregunta y alcance

Se revisó si los respaldos, códigos, configuraciones, resultados y registros históricos disponibles contienen una regla preexistente, explícita y trazable que pueda servir como candidata auténtica para comparar descripciones completas sobre

`D_N = {T_0, ..., T_N}`, con `T_n = δ^n(s_0)`,

sin reducirse a la profundidad unaria, sin ser una asignación arbitraria y sin introducir compromisos excluidos por los guardrails.

La revisión se organizó en tres frentes:
1. Preauditoría DIG-006, C1–C5 y experimento F5.
2. Código, tests, configuraciones, resultados y logs de DIG-001–005 y preparación DIG-006.
3. Registros fundacionales, RP052–RP079 y notas históricas disponibles.

No se reconstruyeron reglas ausentes ni se modificaron los artefactos originales.

## 2. Hallazgo principal: C5 sigue sin especificación admisible

### 2.1 Preauditoría recuperada

Se recuperó `DIG-006_PREAUDITORIA_JMPR_entrega.zip`:
- SHA-256 del ZIP: `5779179d5e2c04cf71ff1c785660e52b646354267af693671ef18a6492c25a4b`.
- Integridad ZIP: correcta.
- Manifiesto: 5/5 hashes correctos.
- Tests reejecutados desde el paquete extraído: 10/10 superados.

El código define C5 como `C5_external_extensions`: extensiones externas suministradas sobre un dominio fijo. C5 supera los cuatro filtros formales iniciales, pero su `semantic_grounding` está marcado explícitamente como `unresolved`.

El control de C5 no contiene una regla generadora de pertenencia. En el código se escriben directamente dos conjuntos de ejemplo (`A = {t0,t2,t4}` y `B = {t0,t2,t4}`) y otro conjunto distinto para comprobar que la comparación extensional detecta diferencias. Esos fixtures comprueban igualdad, invariancia ante permutación y detección de extensiones distintas; no explican por qué un término pertenece a una extensión ni justifican esa pertenencia.

**Veredicto:** C5 conserva valor como caso de cribado formal, pero no se ha recuperado una regla original exacta de asignación/pertenencia. Permanece suspendido por información insuficiente. No se completa por analogía ni se sustituye por los conjuntos de prueba.

### 2.2 Prueba F5 recuperada

Se recuperó `DIG-006_F5_JMPR_entrega.zip`:
- SHA-256 del ZIP: `a8d43a931168e4a09c6d0c38bc2772bdb150f34802c7673154334e5d89becc11`.
- Integridad ZIP: correcta.
- Manifiesto: 5/5 hashes correctos.
- Tests reejecutados desde el paquete extraído: 10/10 superados.

Los cinco casos son fixtures metodológicos:
- A: se describe como hash de índice con semilla publicada, pero el código introduce directamente la lista `[0,1,1,0,1,0,0,1]`; no implementa el hash ni declara la semilla. El propio informe la clasifica como trazable pero no justificada.
- B: asignación retrospectiva ligada al resultado buscado.
- C: asignación derivada de profundidad.
- D: asignación constante.
- E: regla externa con procedencia incompleta.

Estos casos verifican que el filtro detecta distintos defectos; no constituyen candidatas históricas auténticas. En particular, A no debe reinterpretarse como una regla hash efectivamente especificada: el código no contiene esa implementación.

**Veredicto:** la prueba F5 es un control metodológico sintético. No aporta una regla externa auténtica que pueda pasar ahora a F5.

## 3. Código y artefactos de DIG-001–005

### 3.1 Paquetes recuperados y reejecutados

Se recuperaron y verificaron los siguientes ZIP:

| Paquete | SHA-256 del ZIP | Integridad | Tests reejecutados |
|---|---|---|---:|
| DIG-002 | `64dbb0c20aa01f6dfc23f945a16f4d38228f9d9f98565d24f9d92f118787f8ee` | Correcta | 6/6 |
| DIG-003 | `e1e6345ad74db3e9db6917229f5c0f3d70efafe4e9ac517b98741d50af1c2d70` | Correcta | 7/7 |
| DIG-004 | `188c0d927a450802daaa8e2cc02066dbfe58e457522699d02c16547db1cbd1e6` | Correcta | 8/8 |
| DIG-005 | `86627b1a531ca8d19f7b77e0ef4bab9cc7dd1c0b2f710a1d4a7f876533fc3c9b` | Correcta | 10/10 |

Los paquetes contienen código, tests, configuraciones, resultados y registros de ejecución. La revisión de sus fuentes confirma:
- DIG-002 estudia símbolos iniciales y particiones por origen; estas dependen de la construcción de partida y no constituyen una regla de pertenencia independiente.
- DIG-003 estudia predicados y particiones derivados de profundidad.
- DIG-004 varía notación, truncamiento y selección de subconjuntos; no añade una regla estructural independiente.
- DIG-005 caracteriza inductivamente la firma unaria y confirma que los descriptores considerados son funciones de los índices/profundidades. El informe reconoce que pueden definirse predicados externos arbitrarios sobre n, pero no los presenta como estructura generada por G1.

No se encontró en estos cuatro paquetes una regla externa predeclarada para asignar términos a descripciones completas con justificación independiente de profundidad y de la elección arbitraria de etiquetas.

### 3.2 DIG-001

En la biblioteca recuperada no aparece un paquete fuente denominado `DIG-001_JMPR_entrega.zip` ni un archivo `experimento_dig_001.py` correspondiente a la serie formal E2 + R-NE + G1.

Sí aparece `genesis_dig_001.py`, fechado el 31-10-2026 y titulado «Génesis DIG — Prototipo 001». Es un prototipo exploratorio de campo escalar 2D con estímulos espaciales, difusión y parámetros de evolución. No es el experimento formal DIG-001 de la cadena unaria descrito en el registro consolidado y, por su dominio espacial/dinámico, no es candidato admisible para DIG-006.

**Límite documental:** DIG-001 formal queda pendiente de recuperar su paquete original. No se afirma que el inventario actual pruebe que nunca existió; solo que no está en los respaldos examinados.

## 4. Regla histórica de pertenencia encontrada fuera de la serie formal

En la rama exploratoria anterior de Génesis DIG 0.9–1.2 sí existe una regla auténtica y codificada de pertenencia organizativa:
- Construcción de triángulos (`k=3`) en una matriz relacional `R`.
- Unión de triángulos que comparten una arista (percolación de cliques).
- Umbral relacional, por ejemplo `R >= 0.28` en las versiones 1.0–1.2.
- Recuento de pertenencia simple, múltiple o nula de unidades a comunidades.

En 0.9 y 1.0 la detección se usa como análisis de la red evolucionada; en 1.1 la pertenencia se recalcula a partir de `R` y participa en un acoplamiento dinámico con el campo. La versión 1.2 incorpora además una métrica conformal explícita.

Esta regla es históricamente real y reproducible en su propio modelo, pero **no es una candidata admisible para DIG-006**:
1. Opera sobre unidades y una matriz de relaciones `R`, no sobre descripciones completas de `D_N`.
2. Presupone componentes/unidades y relaciones entre ellas.
3. Usa umbrales de una red relacional y, en las versiones posteriores, retroalimentación dinámica.
4. La línea 1.2 introduce geometría/métrica explícita.

Por tanto, incumple la frontera de DIG-006 y los guardrails actuales. Se conserva como antecedente de otro nivel/modelo; no se traslada a C5 ni se adapta para convertirla en candidata.

## 5. Preparación DIG-006: integridad y discrepancia de hash

Se recuperó `DIG-006_preparatoria_controles_JMPR_FINAL.zip`:
- Tamaño: 11.393 bytes.
- SHA-256 verificado del archivo recuperado: `665a0b479e9621a18c49bd2eab851fc70f345c41ef973e68606752efc0956f6b`.
- Integridad ZIP: correcta.
- Tests reejecutados: 8/8 superados.
- `SHA256SUMS.txt`: 8/8 entradas correctas.
- `MANIFEST.json`: sus siete archivos controlados están cubiertos por el manifiesto y coinciden.

También se recuperó la versión anterior de 9.143 bytes:
- SHA-256: `898eb3dc19e011e8fdbaadf83c159d6eb183e291e1a662c488be1741c67a0307`.
- Integridad ZIP: correcta.

**Discrepancia que debe quedar visible:** el hash `5b4e075c1874f08f0697f8dbaac988d197816e4001d4d9141c638b3136114873`, citado anteriormente para el ZIP de 11.393 bytes, no coincide con el archivo final recuperado ni con la versión anterior recuperada. El hash del ZIP final que sí se ha verificado es `665a0b...`. No se ha localizado el artefacto al que correspondería `5b4e...`; por tanto, ese valor no debe seguir citándose como hash verificado del ZIP final.

## 6. Registros fundacionales y RP052–RP079

En el repositorio se recuperó el registro consolidado `investigacion_formal/REGISTRO_DIG-001_a_DIG-005_Y_F5.md`. Este recoge el estado de los Problemas 1–11 y la referencia a RP052–RP079, pero no contiene las fichas primarias individuales completas de esas resoluciones.

La búsqueda en la biblioteca y en el repositorio no localizó un documento primario adicional que especifique una regla de comparación de descripciones completas, ni la regla exacta original de C5. Las notas históricas consultadas tampoco aportaron esa especificación.

**Límite documental:** el registro resumido de RP052–RP079 permite conservar las conclusiones comunicadas, pero no sustituye los documentos primarios que no se han recuperado. No se infiere de esa ausencia que las resoluciones nunca existieran.

## 7. Clasificación de hallazgos

| Hallazgo | Clasificación | Tratamiento |
|---|---|---|
| C5: extensiones externas; regla de pertenencia no definida en el paquete recuperado | Referencia incompleta | Suspendida; no completar por analogía |
| A–E de la prueba F5 | Fixtures sintéticos de auditoría | No son candidatas históricas |
| DIG-002: partición por origen | Dependiente de la representación de partida | No candidata |
| DIG-003: predicados/particiones de profundidad | Dependiente de n | No candidata |
| DIG-004: notación, truncamiento y selección de dominio | Variaciones representacionales/del dominio | No candidata |
| DIG-005: descriptores de la cadena unaria | Funciones de profundidad/índices | No candidata |
| Percolación de cliques en Génesis DIG 0.9–1.2 | Regla histórica auténtica, pero de otro modelo y nivel | Excluida por dominio y guardrails |
| `genesis_dig_001.py` | Prototipo 2D de campo, no DIG-001 formal | Excluido por alcance y guardrails |
| Fichas primarias RP052–RP079 | No recuperadas en esta inspección | Mantener como referencia resumida; no inventar detalle |

## 8. Conclusión de la revisión

Con los archivos y registros efectivamente recuperados:
- No se ha encontrado una candidata auténtica que cumpla todos los requisitos previos para pasar a F5.
- C5 sigue suspendido porque su regla exacta de asignación/pertenencia no está especificada en el material recuperado.
- La regla histórica de percolación de cliques sí existe, pero pertenece a modelos con unidades, relaciones, umbrales, espacio y dinámica; no es trasladable al marco actual.
- DIG-001 formal y las fichas primarias RP052–RP079 siguen pendientes de recuperación documental.
- Los controles y pruebas de los paquetes recuperados se han reejecutado y sus resultados se conservan; esto no transforma los fixtures sintéticos en candidatas reales.

**Hallazgo negativo válido:** con el material disponible y revisado a 2026-12-08, no hay una candidata admisible para DIG-006 sustantivo.

## 9. Estado preservado

DIG-006 sustantivo permanece cerrado/no abierto. Se mantienen:
- Núcleo E2 + R-NE + G1 intacto.
- G2 fuera del núcleo.
- `γ` como herramienta auxiliar exclusivamente formal.
- E3 no establecido.
- Problemas 1–11 cerrados provisionalmente.
- Problema 12 reservado.
- C5 suspendido.
- Ninguna regla histórica incompatible se adapta o reinterpreta para forzar una apertura.

Este informe registra una revisión del material recuperado; no declara completo el archivo histórico ni sustituye los paquetes fuente que siguen pendientes.
