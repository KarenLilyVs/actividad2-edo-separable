"""
Actividad 2: Comparación solución analítica vs método de Euler

EDO separable elegida:
    dy/dt = -2 t y,   y(0) = 1

Solución analítica por separación de variables:
    dy/y = -2 t dt
    ln|y| = -t² + C
    y(t) = A e^(-t²),   y(0)=1 → A=1
    y(t) = e^(-t²)

Método de Euler:
    y_{n+1} = y_n + h · f(t_n, y_n)
    f(t, y) = -2 t y
    Intervalo: t ∈ [0, 1],  paso h = 0.2
"""

import numpy as np
import matplotlib.pyplot as plt


def f(t, y):
    return -2 * t * y


def euler(f, t0, y0, tf, h):
    n = int(round((tf - t0) / h)) + 1
    t = np.linspace(t0, tf, n)
    y = np.zeros(n)
    y[0] = y0
    for i in range(n - 1):
        y[i + 1] = y[i] + h * f(t[i], y[i])
    return t, y


# Parámetros
t0, tf, h = 0.0, 1.0, 0.2
y0 = 1.0

# Euler
t_e, y_e = euler(f, t0, y0, tf, h)

# Solución exacta evaluada en mismos puntos + curva fina
y_exacta_pts = np.exp(-t_e**2)
t_fina = np.linspace(t0, tf, 200)
y_exacta_curva = np.exp(-t_fina**2)

# Tabla comparativa
print(f"{'t':>5} {'Euler':>10} {'Exacta':>10} {'|error|':>10}")
print("-" * 40)
for ti, ye, yx in zip(t_e, y_e, y_exacta_pts):
    print(f"{ti:5.2f} {ye:10.5f} {yx:10.5f} {abs(ye - yx):10.5f}")

# Gráfica
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(t_fina, y_exacta_curva, "b-", lw=2, label="Exacta: y = e^(-t²)")
ax.plot(t_e, y_e, "ro-", markersize=7, label="Euler (h=0.2)")
ax.set_xlabel("t")
ax.set_ylabel("y(t)")
ax.set_title("EDO separable: dy/dt = -2ty, y(0)=1")
ax.legend()
ax.grid(alpha=0.3)
plt.savefig("comparacion_euler_exacta.png", dpi=150, bbox_inches="tight")
print("\nGráfica guardada: comparacion_euler_exacta.png")
