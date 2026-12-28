#TALLER1> ETN 1016
# INTEGRANTES:
# MENDOZA MENDOZA IVAN ALEJANDRO
# POMA CHAVEZ JOSUE IVAN
# PAUCARA CHOQUE MARIELA

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Datos
x = np.linspace(-5, 5, 500)
y = np.exp(-np.abs(x)) * np.cos(2*np.pi * x)

# Crear figura y eje
fig, ax = plt.subplots()

# Configuración de ejes
(line,) = ax.plot([], [], color="orange", lw=2)
ax.set_xlim(-5, 5)
ax.set_ylim(y.min()*1.1, y.max()*1.1)
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)
ax.grid(True)

# Etiquetas y título
ax.set_xlabel("Tiempo (t)")
ax.set_ylabel("Amplitud")
ax.set_title(r"Animación de $f(x) = e^{-|x|} \cos(2\pi x)$")

# Función de inicialización
def init():
    line.set_data([], [])
    return (line,)

# Función de actualización
def update(frame):
    line.set_data(x[:frame], y[:frame])
    return (line,)


ani = FuncAnimation(
    fig, update, frames=len(x),
    init_func=init, interval=20,
    repeat=True, blit=False
)

plt.show()  