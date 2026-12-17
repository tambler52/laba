import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, root_scalar
import matplotlib.pyplot as plt


times = np.array([0.0, 2.0, 5.0, 8.0, 11.0, 14.0, 17.0, 20.0, 22.0, 24.0])
temps = np.array([17.5, 16.2, 15.8, 19.4, 24.5, 27.8, 25.0, 21.3, 19.6, 18.0])

spline = CubicSpline(times, temps)

hours = np.arange(0.0, 25.0, 1.0)
hourly_temps = spline(hours)

for h, t in zip(hours, hourly_temps):
    print(f"{int(h):02d}:00 - {t:.2f} C")

def neg_temp(x):
    return -float(spline(x))

min_res = minimize_scalar(spline, bounds=(0.0, 24.0), method="bounded")
max_res = minimize_scalar(neg_temp, bounds=(0.0, 24.0), method="bounded")
min_time = float(min_res.x)
min_temp = float(min_res.fun)
max_time = float(max_res.x)
max_temp = float(-max_res.fun)

area, _ = quad(spline, 0.0, 24.0)
avg_temp = area / 24.0
norm = 22.0

def diff_norm(x):
    return float(spline(x)) - norm

def fmt_time(h):
    total_mins = int(round(h * 60))
    hh = total_mins // 60
    mm = total_mins % 60
    return f"{hh:02d}:{mm:02d}"

root_up = root_scalar(diff_norm, bracket=(8.0, 11.0), method="brentq")
root_down = root_scalar(diff_norm, bracket=(17.0, 20.0), method="brentq")

cross_times = [float(root_up.root), float(root_down.root)]

print(f"Минимум: {min_temp:.2f} C в {min_time:.2f} ч ({fmt_time(min_time)})")
print(f"Максимум: {max_temp:.2f} C в {max_time:.2f} ч ({fmt_time(max_time)})")
print(f"Средняя за сутки: {avg_temp:.2f} C")
print(f"Пересечение 22 C: {cross_times[0]:.2f} ч ({fmt_time(cross_times[0])}) и {cross_times[1]:.2f} ч ({fmt_time(cross_times[1])})")


x_plot = np.linspace(0.0, 24.0, 300)
y_plot = spline(x_plot)

plt.figure(figsize=(9, 5))
plt.plot(x_plot, y_plot, label="Сплайн")
plt.scatter(times, temps, color="black", label="Замеры")
plt.axhline(norm, color="green", linestyle="--", label="Норма 22 C")
plt.scatter([min_time], [min_temp], color="blue", label="Минимум")
plt.scatter([max_time], [max_temp], color="red", label="Максимум")
plt.scatter(cross_times, [norm, norm], color="orange", label="Пересечение 22 C")
plt.xlabel("Час")
plt.ylabel("Температура, C")
plt.grid(True)
plt.legend()
plt.show()