import numpy as np
import matplotlib.pyplot as plt

try:
    from scipy.integrate import quad
    SCIPY_OK = True
except ImportError:
    SCIPY_OK = False


# 1. Визначення функції та меж інтегрування
def f(x):
    return x**2


a = 0
b = 2


# 2. Побудова графіка та зафарбування площі
x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()
ax.plot(x, y, linewidth=2)

ix = np.linspace(a, b, 200)
iy = f(ix)
ax.fill_between(ix, iy, alpha=0.3)

ax.axvline(a, linestyle="--")
ax.axvline(b, linestyle="--")

ax.set_xlabel("x")
ax.set_ylabel("f(x)")
ax.set_title(f"Графік інтегрування f(x)=x² від {a} до {b}")
ax.grid(True)
plt.show()


# 3. Обчислення інтеграла методом Монте-Карло
N = 200_000
rng = np.random.default_rng(seed=42)

xs = rng.uniform(a, b, N)
mc_integral = (b - a) * np.mean(f(xs))

print(f"Метод Монте-Карло (N={N}): {mc_integral:.10f}")


# 4. Аналітичне значення
analytic = (b**3 - a**3) / 3
print(f"Аналитично:           {analytic:.10f}")
print(f"Абсолютна похибка:    {abs(mc_integral - analytic):.10f}")


# 5. Перевірка через SciPy quad (якщо доступно)
if SCIPY_OK:
    quad_val, quad_err = quad(f, a, b)
    print(f"SciPy quad:           {quad_val:.10f}")
