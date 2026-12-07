# Génesis DIG — Registro consolidado de investigación formal DIG-001 a DIG-005

**Autoría:** José María Pérez Rodríguez (JMPR)  
**Repositorio:** `saxonaique/genesis-dig`  
**Fecha de registro:** 2026-12-07  
**Alcance:** consolidación documental basada en los resultados y decisiones comunicados en el historial de investigación. Este documento no sustituye los artefactos ejecutables originales.

## 1. Marco vigente

El núcleo formal de trabajo es **E2 + R-NE + G1**.

- **E2:** compromiso fundacional de no-equivalencia efectiva. No debe identificarse sin más con el criterio de profundidad usado actualmente para representar las expresiones.
- **R-NE:** filtro de consistencia. Rechaza descripciones que colapsen no-equivalencias comprometidas por E2; no genera términos, diferencias ni relaciones.
- **G1:** diferenciación formal unaria mediante una única operación `δ`.

Elementos fuera del núcleo o no establecidos:

- **G2:** fuera del núcleo.
- **γ:** herramienta auxiliar exclusivamente formal; excluida de los experimentos DIG-001 a DIG-005 descritos aquí.
- **E3:** no establecido.
- **Problemas 1–11:** cerrados provisionalmente según el registro de investigación, RP052–RP079.
- **Problema 12:** reservado, no abierto.

Guardrails: no introducir por anticipado pluralidad física, componentes, partes, relaciones constitutivas, espacio, geometría, sucesión temporal, dinámica, información, entropía u observadores. Los formalismos son instrumentos descriptivos y no se reifican automáticamente.

## 2. DIG-001 — Diferenciación unaria de referencia

### Pregunta
Caracterizar la diferenciación generada por G1 con un símbolo inicial y una única operación unaria.

### Configuración
- Alfabeto inicial: un único símbolo `•`.
- Expresiones: `•`, `[•]`, `[[•]]`, etc.
- Profundidad: número de aplicaciones de la operación unaria.
- Identidad sintáctica, equivalencia por profundidad, no-equivalencia E2 y filtro R-NE se tratan como nociones distintas.

### Resultados comunicados
Para profundidad máxima 10:
- 11 expresiones.
- 11 clases según el criterio representacional de profundidad.
- 55 pares no equivalentes bajo ese criterio.
- 0 rechazos salvo el control artificial de colapso total.
- 6/6 pruebas superadas.

### Interpretación y límites
G1 produce diferenciación formal estratificada en una única jerarquía unaria. No produce diversidad estructural independiente, ramificación ni relaciones físicas. La diferencia de profundidad es el criterio de representación adoptado, no una definición universal de E2.

**Estado:** cerrado formalmente según la consolidación comunicada por el investigador.

## 3. DIG-002 — Multiplicidad de símbolos iniciales y particiones por origen

### Pregunta
Determinar si varios símbolos iniciales independientes o particiones de origen producen un descriptor o una partición no equivalente a profundidad, manteniendo E2 + R-NE + G1.

### Resultados comunicados
- 1 símbolo: 11 expresiones, 11 clases, 55 pares E2 y 0 pares de igual profundidad con distinto origen.
- 2 símbolos: 22 expresiones, 11 clases, 220 pares E2 y 11 pares de igual profundidad con distinto origen.
- 3 símbolos: 33 expresiones, 11 clases, 495 pares E2 y 33 pares de igual profundidad con distinto origen.
- Permutaciones y tres órdenes: firma canónica invariante.
- 6/6 pruebas superadas.

### Interpretación y límites
La partición por origen es inducida por el alfabeto de partida. No constituye una nueva relación E2 ni una propiedad constitutiva. Bajo el criterio E2 representado por profundidad, expresiones de igual profundidad permanecen equivalentes aunque procedan de símbolos distintos.

**Estado:** cerrado por el investigador.

## 4. DIG-003 — Predicados derivados de profundidad

### Pregunta
Examinar si predicados como paridad, divisibilidad, distancias e intersecciones generan estructura independiente de la profundidad.

### Resultados comunicados
- 11 expresiones, 11 clases según profundidad y 55 pares no equivalentes.
- Paridad: 2 bloques de tamaños 5 y 6.
- Divisibilidad por 2: misma partición que paridad.
- Divisibilidad por 3: 2 bloques de tamaños 4 y 7.
- Divisibilidad por 4: 2 bloques de tamaños 3 y 8.
- Intersecciones: 6 grupos.
- Histograma de distancias: distancias 1 a 10 con frecuencias 10, 9, 8, 7, 6, 5, 4, 3, 2 y 1.
- Las notaciones y el orden no alteraron los resultados.
- 7/7 pruebas superadas.

### Interpretación y límites
Los predicados e intersecciones producen particiones auxiliares, pero todas dependen de la profundidad. No aportan una propiedad independiente ni estructura constitutiva. R-NE conserva su función de filtro y no se interpreta como generador de relaciones.

**Estado:** cerrado por el investigador.

## 5. DIG-004 — Invariancia sintáctica, truncamiento y selección de dominio

### Pregunta
Comprobar si variar la envoltura sintáctica, el horizonte de generación o el subconjunto analizado altera la estructura de la cadena unaria, sin añadir operaciones a G1.

### Fases
- A. Invariancia sintáctica: corchetes, paréntesis y prefijos.
- B. Truncamiento: profundidades máximas 5, 10, 20 y 30.
- C. Selección de dominio: familia completa y subconjuntos.

### Resultados comunicados
- 8/8 pruebas superadas.
- Fase A: firma canónica de profundidades invariante ante las tres notaciones.
- Fase B:
  - profundidad 5: 6 expresiones, 6 clases, 15 pares;
  - profundidad 10: 11 expresiones, 11 clases, 55 pares;
  - profundidad 20: 21 expresiones, 21 clases, 210 pares;
  - profundidad 30: 31 expresiones, 31 clases, 465 pares.
- Fase C:
  - familia completa: 31 expresiones y 465 pares;
  - pares: 16 expresiones y 120 pares;
  - impares: 15 expresiones y 105 pares;
  - múltiplos de 3: 11 expresiones y 55 pares;
  - extremos: 2 expresiones y 1 par;
  - interiores: 29 expresiones y 406 pares.

### Interpretación y límites
La envoltura sintáctica no altera la firma canónica; truncar cambia el tamaño del dominio, no su topología; seleccionar subconjuntos cambia los conteos, no las reglas generadoras. El motor queda caracterizado por un único parámetro de orden —profundidad— y no expresa vínculos transversales ni restricciones de compatibilidad entre descripciones parciales.

**Estado:** ejecución completada y resultados aceptados en la discusión. No se registra aquí una consolidación formal explícita independiente de esa aceptación.

## 6. DIG-005 — Caracterización inductiva y límite expresivo de G1

### Pregunta
Caracterizar exhaustivamente los términos generables por un símbolo inicial y una única operación unaria, e identificar invariantes y límites de expresividad sin ampliar el núcleo.

### Definición
Sea (T) la familia de términos generables:
- Caso base: (T_0=s_0).
- Regla de clausura: si (T_n) está definido, (T_{n+1}=δ(T_n)).
- No existen otros constructores ni reglas de formación en la firma examinada.

### Proposición
Todo término generable pertenece a la familia (T_n=δ^n(s_0)), para algún entero (n≥0).

### Demostración por inducción
**Caso base:**
[
T_0=s_0=δ^0(s_0).
]

**Paso inductivo:** si
[
T_n=δ^n(s_0),
]
la única regla constructiva permite:
[
T_{n+1}=δ(T_n)=δ^{n+1}(s_0).
]

Por inducción, todo término de la familia tiene esa forma. Como no hay otros constructores ni reglas de formación, todo término generable pertenece a esta familia. La conclusión depende de la firma y las reglas declaradas; no es un teorema sobre toda la matemática ni sobre la realidad.

### Invariantes comunicados
Para (δ^n(s_0)):
- nodos: (n+1);
- aplicaciones de (δ): (n);
- hojas: 1;
- único camino raíz-hoja de longitud (n);
- ramificación máxima no superior a 1;
- profundidades de subexpresiones propias: (0,ldots,n-1).

Los descriptores entre pares —identidad sintáctica, diferencia de profundidad, distancia, orden y paridad coincidente— son funciones de los índices ((n,m)), no nuevos constructores. Se pueden definir predicados arbitrarios sobre (n), pero eso es análisis externo, no estructura sintáctica generada por (δ).

### Resultados computacionales comunicados
- Profundidad máxima 30.
- 31 términos distintos.
- 465 pares.
- 10/10 pruebas automatizadas superadas.
- Ejecución con código y tests; se corrigió un problema de salida por stdout y se repitió la ejecución con código de salida 0.

### Conclusión y límites
La firma examinada genera únicamente caminos finitos unarios. No genera ramificación, dos subexpresiones independientes en un término, constructor binario ni relación n-aria constitutiva. Es un límite del lenguaje actual, no un límite ontológico. No demuestra que E3 exista o no exista.

E2 permanece como compromiso de no-equivalencia efectiva; la diferencia de profundidad es solo el criterio representacional vigente. R-NE filtra descripciones incompatibles con E2 y no genera términos ni diferencias.

**Estado:** ejecución completada; informe corregido y paquete ZIP reconstruido según el historial. **Pendiente de consolidación formal expresa por el investigador.**

## 7. Preauditoría de criterios comparativos y Protocolo F5

Se comunicó una preauditoría de criterios comparativos externos:
- C1, comparación textual: rechazado por dependencia de la representación.
- C2, comparación por índices: rechazado por dependencia del orden.
- C3, comparación por profundidad: rechazado por redundancia con DIG-001–005.
- C4, comparación mediante E2: rechazado por circularidad.
- C5, extensiones externas: suspendido; se informó que superaba los filtros preliminares, pero su regla concreta de asignación/pertenencia no está disponible en los artefactos recuperados.

La preauditoría fue descrita en la conversación como 10/10 pruebas superadas. Sin embargo, no se ha recuperado su código, configuración, registro ni ZIP originales. Por tanto, esa cifra se conserva como resultado comunicado, no como ejecución independiente reproducida durante este registro.

### Protocolo F5 consolidado
F5 es un filtro externo de procedencia y no reificación. No modifica E2 + R-NE + G1.

- **F5-A — Trazabilidad de origen:** reconstrucción unívoca y reproducible de cada asignación o pertenencia; constantes fijadas previamente pueden ser legítimas si su justificación es independiente.
- **F5-B — No manipulación post hoc:** regla fijada antes de comparar; estabilidad ante entradas de control no usadas en su construcción; sin parámetros ocultos acomodaticios.
- **F5-C — Compatibilidad excluyente:** permanencia en el plano formal/estructural, sin reificación física, espacial, temporal, dinámica, informativa o entrópica ni contrabando de nuevas reglas al núcleo.

Los perfiles de control A–D se conservan: asignación manual; regla determinista fijada previamente; regla ajustada tras comparar; regla formal independiente con parámetros justificados.

Veredictos permitidos: admitido provisionalmente; suspendido por información insuficiente; rechazado por arbitrariedad; rechazado por ajuste retrospectivo; rechazado por reificación o contrabando de núcleo. Los filtros son excluyentes: no hay compensación entre ellos.

**C5 permanece suspendido por información insuficiente** hasta recuperar su especificación original exacta. No debe reconstruirse de memoria ni sustituirse por una variante inventada. No se deben diseñar candidatos nuevos antes de resolver esta recuperación.

Superar F5 acreditaría únicamente admisibilidad metodológica de un criterio externo; no demostraría una propiedad adicional de E2 ni abriría automáticamente DIG-006.

## 8. Estado consolidado a 2026-12-07

| Elemento | Estado |
|---|---|
| DIG-001 | Cerrado |
| DIG-002 | Cerrado |
| DIG-003 | Cerrado |
| DIG-004 | Ejecutado; cierre documental según registro de investigación |
| DIG-005 | Ejecutado, 10/10; pendiente de consolidación formal |
| Preauditoría DIG-006 | Ejecutada según registro conversacional; artefactos originales no recuperados |
| F5 | Protocolo consolidado |
| C5 | Suspendido por falta de especificación original |
| DIG-006 sustantivo | Sin abrir |
| Problemas 1–11 | Cerrados provisionalmente, RP052–RP079 |
| Problema 12 | Reservado |
| Núcleo | E2 + R-NE + G1, intacto |
| G2 | Fuera del núcleo |
| γ | Auxiliar formal exclusivamente |
| E3 | No establecido |

## 9. Política de preservación y reproducibilidad

A partir de esta etapa, ningún motor o experimento ejecutable debe considerarse cerrado sin conservar fuera de la conversación, preferentemente en GitHub:
1. código fuente exacto ejecutado;
2. pruebas automatizadas y resultados de cada prueba;
3. configuración, parámetros, semillas y dependencias;
4. resultados brutos y procesados;
5. registro de ejecución y errores/correcciones;
6. informe metodológico con pregunta, hipótesis, procedimiento, observaciones, interpretación, límites y estado;
7. manifiesto SHA-256 de los artefactos;
8. versión/commit inequívoco que identifique la ejecución.

La primera ejecución funcional de un motor debe archivarse inmediatamente, antes de continuar ampliándolo. Los cambios posteriores deben guardarse como nuevas versiones o commits, sin sobrescribir evidencia histórica. Si faltan artefactos, se debe declarar explícitamente qué se conserva y qué no; nunca afirmar que código o resultados se han preservado si no se han subido y verificado.

**Autoría:** José María Pérez Rodríguez (JMPR)  
**Registro documental elaborado a partir del historial de investigación disponible.**
