# DIG-006-PREP-CONTROLS-001 — Revalidación 2026-12-08

**Autoría:** JMPR  
**Repositorio:** `saxonaique/genesis-dig`  
**Ruta:** `experimentos/preparacion-dig-006-controles-001/`

## Revalidación ejecutada

- Código recuperado del paquete local original y ejecutado en el entorno disponible.
- `python -m pytest -q tests/test_dig006_preparatoria.py`: **8/8 pruebas superadas**.
- Reejecución independiente desde el ZIP final extraído: **8/8 pruebas superadas**.
- Integridad ZIP: correcta.
- Manifiesto: **7/7 hashes SHA-256 correctos**.
- `SHA256SUMS.txt`: **8/8 entradas correctas**.
- Se registró el aviso no fatal de inicialización de `artifact_tool`; no afectó a pytest.

## Incidencia conservada

En la integración inicial, una prueba llamaba a `p1_known_G1_reduction` mientras el módulo exponía `p1_direct_G1_reduction`. Se corrigió la interfaz antes de cerrar el paquete. No se alteró la hipótesis ni se amplió la conclusión científica.

## Resultado científico

La batería distingue los cinco controles previstos. No identifica una candidata estructural independiente. El caso 5 sigue siendo un fixture sintético predeclarado, no una justificación independiente. P1 sigue siendo una criba finita, no una prueba universal.

**DIG-006 sustantivo permanece cerrado/no abierto.** Se mantienen E2 + R-NE + G1; G2 fuera del núcleo; E3 no establecido; Problema 12 reservado.

## Paquete local definitivo

Archivo: `DIG-006_preparatoria_controles_JMPR_FINAL.zip`  
Tamaño: 11.393 bytes  
SHA-256: `665a0b479e9621a18c49bd2eab851fc70f345c41ef973e68606752efc0956f6b`

El ZIP definitivo está verificado localmente y se entrega en la conversación. **No se afirma que el ZIP binario esté subido a GitHub**: la conexión disponible no expone una operación de carga de adjuntos binarios. Las copias textuales previas del repositorio tampoco se consideran byte-idénticas a los originales locales salvo donde se haya verificado expresamente.
