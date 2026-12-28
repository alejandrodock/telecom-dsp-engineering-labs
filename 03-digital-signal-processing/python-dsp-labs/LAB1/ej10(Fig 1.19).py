# Señal estacionaria y no estacionaria
import numpy as np
import matplotlib.pyplot as plt

# Paso 1: Generación de señales
t = np.linspace(0, 1, 1000)  # Tiempo de 0 a 1 segundos con 1000 muestras
f = 5  # Frecuencia base

# Señal estacionaria: frecuencia constante
x1 = np.sin(2 * np.pi * f * t)

# Señal no estacionaria: frecuencia variable con el tiempo
x2 = np.sin(2 * np.pi * f * t**2)

# Paso 2: Graficar las señales
plt.figure(figsize=(10, 5))

# Señal estacionaria
plt.subplot(2, 1, 1)
plt.plot(t, x1)
plt.xlabel('Tiempo (t)')
plt.ylabel('Amplitud')
plt.title('Señal Estacionaria')

# Señal no estacionaria
plt.subplot(2, 1, 2)
plt.plot(t, x2, 'r')
plt.xlabel('Tiempo (t)')
plt.ylabel('Amplitud')
plt.title('Señal No Estacionaria')

plt.tight_layout()
plt.show()
