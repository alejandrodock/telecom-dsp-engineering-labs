# Generación de señal sinusoidal
import numpy as np
import matplotlib.pyplot as plt

# Paso 1: Generación del fasor rotatorio
t = np.linspace(0, 1, 100)  # Eje de tiempo de 0 a 1 segundos con 100 muestras
f = 5  # Frecuencia de la señal

# Definición de fasores complejos
x1 = np.exp(1j * 2 * np.pi * f * t)   # e^(j*2*pi*f*t)
x2 = np.exp(-1j * 2 * np.pi * f * t)  # e^(-j*2*pi*f*t)

# Paso 2: Generación de las ondas seno y coseno
x_cos = (x1 + x2) / 2  # Componente coseno
x_sin = (x1 - x2) / (2j)  # Componente seno

# Paso 3: Graficar el resultado
plt.figure(figsize=(10, 5))

# Onda coseno
plt.subplot(2, 1, 1)
plt.plot(t, x_cos.real)
plt.xlabel('Tiempo (t)')
plt.ylabel('Amplitud (V)')
plt.title('Onda Coseno')

# Onda seno
plt.subplot(2, 1, 2)
plt.plot(t, x_sin.real)
plt.xlabel('Tiempo (t)')
plt.ylabel('Amplitud (V)')
plt.title('Onda Seno')

plt.tight_layout()
plt.show()
