import numpy as np
import matplotlib.pyplot as plt

vels = [0.01, 0.5, 0.9999]
labels = ['v = 0.01c', 'v = 0.5c', 'v = 0.9999c']

X = 5.0
CT = 5.0
num = 201

for v, lab in zip(vels, labels):
    fig, ax = plt.subplots(figsize=(6,6))
    
    ax.axhline(0, linewidth=1, color="black")
    ax.axvline(0, linewidth=1, color="black")
    
    x_vals = np.linspace(-X, X, num)
    ax.plot(x_vals, x_vals, linestyle='--', linewidth=0.8, color="gray")
    ax.plot(x_vals, -x_vals, linestyle='--', linewidth=0.8, color="gray")
    
    ct_t = np.linspace(-CT, CT, num)
    x_t = v * ct_t
    ax.plot(x_t, ct_t, linewidth=2, label="t'-axis")
    
    x_x = np.linspace(-X, X, num)
    ct_x = v * x_x
    ax.plot(x_x, ct_x, linewidth=2, label="x'-axis")
    
    alpha = np.degrees(np.arctan(v))
    angle_text = f"α = {alpha:.2f}°"
    
    theta = np.linspace(0, np.arctan(v), 50)
    arc_radius = 1.0
    arc_x = arc_radius * np.sin(theta)
    arc_ct = arc_radius * np.cos(theta)
    ax.plot(arc_x, arc_ct, color="red")
    
    ax.text(1.2*np.sin(np.arctan(v)/2), 
            1.2*np.cos(np.arctan(v)/2), 
            angle_text, color="red", fontsize=10)
    
    ax.set_xlabel('x')
    ax.set_ylabel('ct')
    ax.set_xlim(-X, X)
    ax.set_ylim(-CT, CT)
    ax.set_aspect('equal', adjustable='box')
    ax.set_title(f"Spacetime diagram for {lab}")
    ax.grid(True, linewidth=0.3)
    ax.legend(loc='upper left', fontsize='small')
    
    plt.show()
