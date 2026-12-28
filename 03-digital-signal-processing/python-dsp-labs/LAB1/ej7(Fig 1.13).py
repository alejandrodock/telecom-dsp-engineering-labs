# Señales exponenciales complejas
import numpy as np
import matplotlib.pyplot as plt

# Paso 1: Generación de las señales x1(t) y x2(t)
t = np.linspace(-1, 1, 100)  # Eje de tiempo de -1 a 1 con 100 muestras
f = 5  # Frecuencia de la señal

# Definición de las señales exponenciales complejas
x1 = np.exp(1j * 2 * np.pi * f * t)   # e^(j*2*pi*f*t)
x2 = np.exp(-1j * 2 * np.pi * f * t)  # e^(-j*2*pi*f*t)

# Paso 2: Graficar las señales, su magnitud y su fase
plt.figure(figsize=(10, 8))

# Señal x1(t)
plt.subplot(3, 2, 1)
plt.plot(t, x1.real)
plt.xlabel('Tiempo (t)')
plt.ylabel('Amplitud (V)')
plt.title(r'$e^{j\Omega t}$')

# Señal x2(t)
plt.subplot(3, 2, 2)
plt.plot(t, x2.real)
plt.xlabel('Tiempo (t)')
plt.ylabel('Amplitud (V)')
plt.title(r'$e^{-j\Omega t}$')

# Magnitud de x1(t)
plt.subplot(3, 2, 3)
plt.plot(t, np.abs(x1))
plt.xlabel('Tiempo (t)')
plt.ylabel('Magnitud (V)')
plt.title(r'$|e^{j\Omega t}|$')

# Magnitud de x2(t)
plt.subplot(3, 2, 4)
plt.plot(t, np.abs(x2))
plt.xlabel('Tiempo (t)')
plt.ylabel('Magnitud (V)')
plt.title(r'$|e^{-j\Omega t}|$')

# Fase de x1(t)
plt.subplot(3, 2, 5)
plt.plot(t, np.angle(x1) * 360 / (2 * np.pi))
plt.xlabel('Tiempo (t)')
plt.ylabel('Fase (°)')
plt.title(r'$\Phi_{x_1}(t)$')

# Fase de x2(t)
plt.subplot(3, 2, 6)
plt.plot(t, np.angle(x2) * 360 / (2 * np.pi))
plt.xlabel('Tiempo (t)')
plt.ylabel('Fase (°)')
plt.title(r'$\Phi_{x_2}(t)$')

plt.tight_layout()
plt.show()
