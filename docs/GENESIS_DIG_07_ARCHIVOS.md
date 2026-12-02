# Archivos de Génesis DIG 0.7

Autor: José María Pérez Rodríguez (JMPR)

- `docs/GENESIS_DIG_VERSION_07.md`: planteamiento, reglas, parámetros, resultados y límites.
- `simulations/genesis_dig_espacio_informacional_07.py`: código reproducible.
- `results/genesis_dig_07_resultados.json`: resumen numérico de la ejecución.

La ejecución local del script genera además `genesis_dig_espacio_informacional_07.png` y `genesis_dig_espacio_informacional_07.gif`.

Dependencias: `numpy` y `matplotlib`. Ejecutar desde el directorio deseado:

```bash
python genesis_dig_espacio_informacional_07.py
```

Los PNG y GIF son resultados derivados regenerables desde el código; el conector utilizado aquí admite archivos de texto, por lo que se versionan el código, el JSON y la documentación, no los binarios.
