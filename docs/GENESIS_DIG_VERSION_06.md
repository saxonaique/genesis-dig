# GÉNESIS DIG — Versión 0.6
## Ecosistema informacional de estructuras acopladas

**Autor:** José María Pérez Rodríguez (JMPR)  
**Estado:** Prototipo computacional exploratorio  
**Fecha:** 2 de diciembre de 2026

## 1. Objetivo

Construir un ecosistema informacional del Nivel +1 en el que las estructuras manifestadas y el campo evolucionen de forma acoplada. Las estructuras modifican el campo, reciben su influencia y pueden transformar su estado interno, sus relaciones, su posición y su composición. No se presuponen cooperación, competencia, atracción, repulsión ni sincronización como resultados universales.

## 2. Componentes

- Campo informacional \(\Phi(x,t)\): variable espacial continua con dinámica propia.
- Memoria espacial \(M(x,t)\): conserva una huella de la actividad estructural e influye posteriormente en el campo.
- Estructura \(S_i\): conjunto variable de unidades, con posición, estado interno \(q_i\) y matriz de relaciones \(R_i\).
- Organización \(O_i\): promedio de las relaciones internas de una estructura.

## 3. Reglas de interacción

### 3.1 Emisión

Cada estructura introduce una fuente localizada:

\[
J_i(x,t)=\lambda_E e_i q_i(t)[c+(1-c)O_i(t)]\sum_{a\in S_i}K_\sigma(x-x_{ia})
\]

En el prototipo, \(K_\sigma\) es gaussiana. La emisión puede ser positiva o negativa según \(q_i\).

### 3.2 Dinámica del campo y memoria

\[
\frac{\partial\Phi}{\partial t}=D\nabla^2\Phi-\gamma\Phi+\sum_iJ_i+\eta M
\]

\[
\frac{\partial M}{\partial t}=\mu\sum_iJ_i-\beta M
\]

El campo se difunde y relaja. La memoria acumula una fracción de las fuentes y decae más lentamente.

### 3.3 Recepción y respuesta interna

\[
E_i(t)=\frac{1}{n_i}\sum_{a\in S_i}\Phi(x_{ia},t)
\]

\[
\dot q_i=-\rho q_i+\lambda_{R,i}\tanh(E_i)
\]

La exposición depende del campo compartido, por lo que incorpora influencias de otras estructuras y de la historia almacenada en el entorno. En esta implementación se aplica una corrección local aproximada a la contribución propia; no es una separación exacta de los campos individuales.

### 3.4 Transformación de relaciones

\[
\dot R_{i,ab}=a[\tanh(E_i)]_+(1-R_{i,ab})-b[-\tanh(E_i)]_+R_{i,ab}-dR_{i,ab}
\]

Con \([z]_+=\max(z,0)\). Los valores se mantienen entre 0 y 1 y la diagonal es cero.

### 3.5 Movimiento

\[
\dot x_{ia}=m_i\nabla\Phi(x_{ia},t)+\kappa(\bar x_i-x_{ia})
\]

Las unidades se desplazan según el gradiente del campo y una cohesión interna débil. Es una regla exploratoria, no una ley de fuerza física.

### 3.6 Crecimiento y contracción

La composición puede cambiar estocásticamente. La probabilidad de añadir unidades aumenta cuando el producto del estado interno y la exposición supera un umbral positivo; la de perder unidades aumenta cuando supera un umbral negativo. La implementación impone límites de 3 a 9 unidades por estructura.

## 4. Configuración

- Dominio 2D: 10 × 10; malla 100 × 100.
- Estructuras iniciales: 7.
- Unidades iniciales: 5, 3, 5, 4, 4, 4 y 4 (29 en total).
- Semilla: 20261202.
- Pasos: 1800; paso temporal: 0.012.
- Difusión: 0.075; relajación: 0.12.
- Memoria: ganancia 0.16; decaimiento 0.025.
- Intensidades de emisión, respuesta y movilidad heterogéneas.

Los parámetros son elecciones de modelización, no constantes físicas del universo.

## 5. Resultado de la ejecución

| Magnitud | Resultado |
|---|---:|
| Estructuras iniciales | 7 |
| Unidades iniciales | 29 |
| Unidades finales | 58 |
| Unidades finales por estructura | 8, 9, 9, 9, 9, 5, 9 |
| Media absoluta del campo final | 0.229135 |
| Máximo absoluto del campo final | 1.986883 |
| Media absoluta de la memoria final | 0.076705 |

El estado interno y la organización final difieren entre estructuras. Cinco estructuras alcanzaron el límite superior de nueve unidades.

## 6. Lectura del resultado

**Observado:** el campo y la memoria evolucionan; las estructuras emiten, reciben influencia, se desplazan y cambian su composición. El total pasa de 29 a 58 unidades.

**Interpretación:** el prototipo implementa retroalimentación entre estructuras y entorno. El campo no es un fondo pasivo: depende de la actividad previa y condiciona la evolución posterior.

**No demuestra:** una ley física de interacción, que el campo sea un campo físico real, gravedad, atracción universal, conservación física de información ni crecimiento espontáneo en la naturaleza. El crecimiento está condicionado por una regla programada y una ejecución con una semilla no establece robustez estadística.

## 7. Decisiones para la evolución posterior

La versión 0.6 es una arquitectura funcional inicial, no definitiva. Las siguientes etapas podrán estudiar interacción mediada por el campo, memoria retardada, crecimiento y contracción, agrupación, separación, reorganización y comportamientos colectivos no programados de antemano.

Se conservará la distinción entre reglas implementadas, resultados observados e interpretaciones.

## 8. Estado

**Versión 0.6 creada y ejecutada.** Es un primer ecosistema informacional computacional del Nivel +1. Su función es explorar dinámicas de interacción y retroalimentación, no certificar de antemano una teoría física.

**Autor:** José María Pérez Rodríguez (JMPR)
