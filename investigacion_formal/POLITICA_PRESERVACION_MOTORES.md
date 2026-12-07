# Política de preservación de motores y experimentos — Génesis DIG

**Autoría:** José María Pérez Rodríguez (JMPR)  
**Vigencia:** 2026-12-07

## Regla obligatoria

Todo motor nuevo y todo experimento ejecutable de Génesis DIG debe preservarse en GitHub desde su primera ejecución funcional. El archivo no se deja para el cierre final: se realiza inmediatamente después de obtener la primera ejecución válida y antes de ampliar el motor. Al cerrar una versión o experimento se completa y verifica el registro.

## Paquete mínimo de preservación

- Código fuente exacto ejecutado.
- Tests automatizados y salida completa de las pruebas.
- Configuración, parámetros, semillas y dependencias.
- Resultados brutos y procesados.
- Registro de ejecución, incluidos errores y correcciones.
- Informe con objetivo, hipótesis, método, resultados, interpretación, límites y estado.
- Manifiesto SHA-256.
- Commit identificable y referencia a la versión exacta.

## Secuencia de trabajo

1. Definir identificador y pregunta del experimento.
2. Crear carpeta y estructura de preservación antes de la ejecución.
3. Ejecutar el motor y guardar inmediatamente código, configuración, logs y resultados.
4. Ejecutar tests y conservar tanto éxitos como fallos.
5. Corregir sin borrar el registro de la incidencia inicial; repetir y registrar la ejecución corregida.
6. Generar informe y manifiesto de hashes.
7. Subir los artefactos a GitHub y verificar que los archivos y el commit son accesibles.
8. Solo entonces declarar la ejecución archivada o el experimento cerrado.

## Integridad histórica

- No sobrescribir una ejecución anterior: crear una nueva versión o commit.
- No reconstruir código o datos de memoria y presentarlos como originales.
- Diferenciar código original, reconstruido y nuevo.
- Diferenciar resultados ejecutados, comunicados por terceros y no reproducidos.
- Si no se puede subir a GitHub, declarar el bloqueo y mantener el experimento sin cierre archivístico.
- Los resultados negativos, errores y controles fallidos también forman parte del registro.

## Regla de cierre

Un experimento puede tener sus pruebas superadas y su análisis científico concluido, pero no se considerará **archivado y reproducible** hasta que código, configuración, resultados, informe y hashes estén guardados y verificados en GitHub.

**Autoría:** José María Pérez Rodríguez (JMPR)
