# Génesis DIG 0.6 — índice de archivos

**Autor:** José María Pérez Rodríguez (JMPR)  
**Fecha:** 2 de diciembre de 2026

## Archivos versionados

- [Documento técnico](GENESIS_DIG_VERSION_06.md)
- [Código Python ejecutable](../simulations/genesis_dig_espacio_informacional_06.py)
- [Resultados numéricos de la ejecución](../results/genesis_dig_06_resultados.json)

## Visualizaciones

La ejecución genera automáticamente en el directorio de trabajo:

- `genesis_dig_espacio_informacional_06.png`: campo informacional y memoria espacial al final de la simulación.
- `genesis_dig_espacio_informacional_06.gif`: animación de la evolución del campo y las estructuras.

Para regenerarlas, instala NumPy y Matplotlib y ejecuta:

```bash
python genesis_dig_espacio_informacional_06.py
```

**Nota de archivo:** las visualizaciones PNG y GIF se generaron como artefactos de la sesión, pero no se incorporan como objetos binarios en este commit. El código fuente permite regenerarlas de forma local. Los tres archivos de texto (documentación, código y resultados) sí están versionados en GitHub.
