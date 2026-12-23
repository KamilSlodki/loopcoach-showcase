# Informe semanal de ejemplo

> **DATOS SINTÉTICOS · Persona demo P-01 (ficticia) · semilla 20301.** Generado por `samples/generate_synthetic.py`. No describe a ninguna persona real y no es consejo de salud.

```
Semana 4 de la ventana de ejemplo
Registro: 4 de 7 días enteros · 1 a medias · 2 sin datos
Ingesta: 2008 kcal de media en los días enteros (objetivo 2200 kcal)
Proteína: 126 g de media · objetivo de 130 g alcanzado 2 de 4 días enteros
Peso: 70.6 kg de media con 3 pesajes
Entreno: 3 de 4 sesiones · 147 min
Falta: 3 días sin registro entero
```

Cómo leerlo:

- Una línea por bloque con dato. Lo que falta se dice junto, una vez.
- Las medias solo usan días registrados enteros. Un día a medias no baja la media: queda fuera y se cuenta como hueco.
- Si un bloque no tiene datos suficientes, el informe lo dice en lugar de dar una cifra.
- El informe diario observa; el semanal es el único que compara con el objetivo.
