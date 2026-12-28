#TALLER1> ETN 1016
# INTEGRANTES:
# MENDOZA MENDOZA IVAN ALEJANDRO
# POMA CHAVEZ JOSUE IVAN
# PAUCARA CHOQUE MARIELA

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==================================================
# 1. Generación de datos
# ==================================================
dt = 0.01
tmax = 9.0
t = np.arange(0, tmax, dt)

# Definimos f(t) y g(t)
def f_func(t):
    # Pulso de altura 2 desde t=0 hasta t=5
    return np.where((t >= 0) & (t < 5), 2.0, 0.0)

def g_func(t):
    # Rampa con pendiente 0.5 desde t=0 hasta t=4
    return np.where((t >= 0) & (t < 4), 0.5 * t, 0.0)

f = f_func(t)
g = g_func(t)

# Convolución (discreta) y eje de tiempo para la convolución
conv_fg = np.convolve(f, g, mode='full') * dt
t_conv = np.arange(len(conv_fg)) * dt

# Para la animación:
# necesitamos saber cuántos frames máximos vamos a mostrar:
max_len = len(conv_fg)  # la convolución es la señal "más larga"


# ==================================================
# 2. Creación de la figura y ejes (subplots)
# ==================================================
fig, axes = plt.subplots(3, 1, figsize=(7, 8))

# Subplot 1: f(t)
axes[0].set_xlim(0, tmax)
axes[0].set_ylim(f.min() - 0.5, f.max() + 0.5)
axes[0].set_title("f(t)")
axes[0].set_xlabel("t")
axes[0].set_ylabel("f(t)")
axes[0].grid(True)
(line_f,) = axes[0].plot([], [], label="f(t)", color="blue", lw=2)
axes[0].legend()

# Subplot 2: g(t)
axes[1].set_xlim(0, tmax)
axes[1].set_ylim(g.min() - 0.5, g.max() + 0.5)
axes[1].set_title("g(t)")
axes[1].set_xlabel("t")
axes[1].set_ylabel("g(t)")
axes[1].grid(True)
(line_g,) = axes[1].plot([], [], label="g(t)", color="orange", lw=2)
axes[1].legend()

# Subplot 3: Convolución f*g
axes[2].set_xlim(0, t_conv[-1])  # se extiende hasta len(conv_fg)*dt
axes[2].set_ylim(conv_fg.min() - 0.5, conv_fg.max() + 0.5)
axes[2].set_title("Convolución f*g")
axes[2].set_xlabel("t")
axes[2].set_ylabel("f*g")
axes[2].grid(True)
(line_conv,) = axes[2].plot([], [], label="f*g", color="red", lw=2)
axes[2].legend()

fig.tight_layout()


# ==================================================
# 3. Funciones para la animación
# ==================================================
def init():
    # Deja todo vacío
    line_f.set_data([], [])
    line_g.set_data([], [])
    line_conv.set_data([], [])
    return (line_f, line_g, line_conv)

def update(frame):

    # Para f(t):
    idx_f = min(frame, len(f))
    line_f.set_data(t[:idx_f], f[:idx_f])
    
    # Para g(t):
    idx_g = min(frame, len(g))
    line_g.set_data(t[:idx_g], g[:idx_g])

    # Para la convolución:
    idx_c = min(frame, len(conv_fg))
    line_conv.set_data(t_conv[:idx_c], conv_fg[:idx_c])

    return (line_f, line_g, line_conv)

# ==================================================
# 4. Creamos la animación con FuncAnimation
# ==================================================
anim = FuncAnimation(
    fig,
    update,
    frames=np.arange(0,max_len, 5),  # hasta len(conv_fg)
    init_func=init,
    interval=0.6,     # ms entre frames (menor intervalo ,mas rapido)
    repeat=True,     # volver a iniciar al terminar
    blit=False
)

plt.show()
