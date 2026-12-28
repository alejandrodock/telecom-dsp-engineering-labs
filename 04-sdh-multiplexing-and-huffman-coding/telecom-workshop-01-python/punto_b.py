#TALLER1> ETN 1016
# INTEGRANTES:
# MENDOZA MENDOZA IVAN ALEJANDRO
# POMA CHAVEZ JOSUE IVAN
# PAUCARA CHOQUE MARIELA


import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 1) Definir el rango de t y las funciones escalón y rampa
t = np.arange(-5, 5, 0.01)

def u(x):
    return np.where(x >= 0, 1, 0)  # Escalón
def r(x):
    return np.where(x >= 0, x, 0)  # Rampa

# 2) Definir f(t)
f = 5*r(t+3) - 5*r(t+2) - u(t+1) + u(t-1) - 5*r(t-2) + 5*r(t-3)
fneg = -f  # Para la segunda subplot

# 3) Crear figura y ejes (subplots)
fig, axs = plt.subplots(2, 1, figsize=(8, 8))

# Subplot 1: f(t)
axs[0].set_title("Función Singular f(t)")
axs[0].set_xlabel("t")
axs[0].set_ylabel("f(t)")
axs[0].axhline(0, color='black', linewidth=0.8, linestyle="--")
axs[0].axvline(0, color='black', linewidth=0.8, linestyle="--")
axs[0].grid(True, linestyle="--", alpha=0.6)
(line_f,) = axs[0].plot([], [], color='skyblue', linewidth=3, label=r"$f(t)$")
axs[0].legend()

# Subplot 2: -f(t)
axs[1].set_title("Función Singular Invertida")
axs[1].set_xlabel("t")
axs[1].set_ylabel("-f(t)")
axs[1].axhline(0, color='black', linewidth=0.8, linestyle="--")
axs[1].axvline(0, color='black', linewidth=0.8, linestyle="--")
axs[1].grid(True, linestyle="--", alpha=0.6)
(line_fneg,) = axs[1].plot([], [], color='green', linewidth=3, label=r"$-f(t)$")
axs[1].legend()

# Ajustar límites de ejes
for ax in axs:
    ax.set_xlim(t[0], t[-1])  # De -5 a 5
# Ajustar ejes Y de forma automática
axs[0].set_ylim(-1, 6)
axs[1].set_ylim(-6, 1)

fig.tight_layout()

# 4) Funciones de la animación
def init():
    """Deja las líneas vacías antes de comenzar la animación."""
    line_f.set_data([], [])
    line_fneg.set_data([], [])
    return (line_f, line_fneg)

def update(frame):
    """En cada frame, dibujamos desde t[0..frame]."""
    line_f.set_data(t[:frame], f[:frame])
    line_fneg.set_data(t[:frame], fneg[:frame])
    return (line_f, line_fneg)

# 5) Crear la animación con FuncAnimation
frames_total = len(t)  # número de pasos en la animación
anim = FuncAnimation(
    fig,
    update,             # función que actualiza
    frames=frames_total,# cuántos frames mostrar
    init_func=init,     # función de inicialización
    interval=0.01,        # ms entre frames (aprox 50fps)
    repeat=True,        # al terminar, vuelve al inicio
    blit=False
)

plt.show()
