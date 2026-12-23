# samples

Todo lo que hay en esta carpeta es **sintético**. Ningún fichero procede del sistema real ni describe a una persona real.

| Fichero | Qué es |
|---|---|
| [`generate_synthetic.py`](generate_synthetic.py) | Script autocontenido (Python 3.11+ y matplotlib) con semilla fija. Inventa 28 días de una persona ficticia y genera las cuatro gráficas de `assets/screenshots/` y el informe semanal |
| [`informe-semanal-ejemplo.md`](informe-semanal-ejemplo.md) | Salida del script. Todas sus cifras las calcula el código |
| [`conversacion-coach-ejemplo.md`](conversacion-coach-ejemplo.md) | Conversación ilustrativa, escrita a mano, sobre las cifras del informe |

Reproducir:

```
python -m pip install matplotlib
python samples/generate_synthetic.py
```

Con la misma semilla, el informe sale idéntico. El script no forma parte del producto: es una maqueta del estilo de sus informes.
