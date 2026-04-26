# Actividad 2 — Comparación: Solución Analítica vs Método de Euler

Comparación entre la solución exacta de una ecuación diferencial separable y la aproximación obtenida con el método numérico de Euler.

## Problema

Se eligió la EDO separable:

$$\frac{dy}{dt} = -2ty, \qquad y(0) = 1$$

Esta ecuación describe un decaimiento que depende del tiempo (por ejemplo, una versión modificada de un proceso de relajación con coeficiente variable). La velocidad de cambio es proporcional tanto al estado actual `y` como al tiempo `t`.

## Solución analítica (separación de variables)

Separando variables:

$$\frac{dy}{y} = -2t\,dt$$

Integrando ambos lados:

$$\ln|y| = -t^2 + C$$

Despejando `y`:

$$y(t) = A\,e^{-t^2}$$

Aplicando la condición inicial `y(0) = 1` se obtiene `A = 1`. Solución exacta:

$$\boxed{\,y(t) = e^{-t^2}\,}$$

## Aproximación numérica (método de Euler)

Fórmula iterativa:

$$y_{n+1} = y_n + h \cdot f(t_n, y_n)$$

donde `f(t, y) = -2 t y`.

Parámetros usados:
- Intervalo: `t ∈ [0, 1]`
- Paso: `h = 0.2`
- Condición inicial: `y(0) = 1`

## Resultados

| t    | Euler (h=0.2) | Exacta   | \|error\| |
|------|---------------|----------|-----------|
| 0.00 | 1.00000       | 1.00000  | 0.00000   |
| 0.20 | 1.00000       | 0.96079  | 0.03921   |
| 0.40 | 0.92000       | 0.85214  | 0.06786   |
| 0.60 | 0.77280       | 0.69768  | 0.07512   |
| 0.80 | 0.58733       | 0.52729  | 0.06004   |
| 1.00 | 0.39938       | 0.36788  | 0.03150   |

El error máximo aparece en torno a `t = 0.6`, donde la pendiente de la solución exacta cambia más rápidamente. Euler subestima inicialmente porque parte con pendiente cero (en `t = 0`, `f = 0`), aunque la solución real ya está disminuyendo por curvatura.

![Comparación Euler vs solución exacta](comparacion_euler_exacta.png)

## Conclusiones

- Euler captura la tendencia global del decaimiento, pero introduce error por linealización local.
- El error es proporcional a `h` (orden 1). Reducir `h` mejora la precisión a costa de más cómputo.
- Cerca del origen el error es mayor porque la pendiente es subestimada (parte plana inicial, mientras la curva real ya cae).
- La solución analítica revela la estructura `e^(-t²)` (gaussiana), información que el numérico no aporta.

## Estructura del repositorio

```
.
├── actividad2_separable_vs_euler.py   # Script principal
├── comparacion_euler_exacta.png       # Gráfica generada
└── README.md                          # Este archivo
```

## Cómo ejecutar

```bash
pip install numpy matplotlib
python3 actividad2_separable_vs_euler.py
```
