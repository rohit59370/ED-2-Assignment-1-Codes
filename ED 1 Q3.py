import matplotlib.pyplot as plt
import numpy as np

v_over_c = np.linspace(0, 0.9999, 1000)
tau_dash_over_tau = 1 / np.sqrt(1 - v_over_c**2)

v_points = np.array([0.01, 0.5, 0.9999])
gamma_points = 1 / np.sqrt(1 - v_points**2)

plt.figure(figsize=(7,5))
plt.plot(v_over_c, tau_dash_over_tau, color="red", linewidth=2, label=r"$\tau' / \tau$")
plt.scatter(v_points, gamma_points, color="blue", zorder=5, label="Given points")

for v, g in zip(v_points, gamma_points):
    plt.text(v, g+2, f"({v:.4f}, {g:.2f})", ha="center", fontsize=10)

plt.xlabel(r"$v/c$", fontsize=14)
plt.ylabel(r"$\tau' / \tau$", fontsize=14)
plt.title(r"Variation of $\tau' / \tau$ with $v/c$", fontsize=16)
plt.grid(True)
plt.legend()
plt.ylim(1, 80)
plt.show()
