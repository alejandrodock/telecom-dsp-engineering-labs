# Multiplicación de una señal sinusoidal con una señal exponencial
import numpy as np
import matplotlib.pyplot as plt

# Paso 1: Definir el eje de tiempo
t = np.linspace(0, 1, 1000)  # De 0 a 1 segundos con 1000 muestras

# Paso 2: Definir los parámetros
a = 2   # Parámetro para la función exponencial creciente
b = -2  # Parámetro para la función exponencial decreciente

# Paso 3: Generación de las señales
x1 = np.sin(2 * np.pi * 5 * t)             # Señal sinusoidal pura
x2 = np.exp(a * t) * np.sin(2 * np.pi * 5 * t)  # Señal sinusoidal con crecimiento exponencial
x3 = np.exp(b * t) * np.sin(2 * np.pi * 5 * t)  # Señal sinusoidal con decaimiento exponencial

# Paso 4: Graficar las señales
plt.figure(figsize=(10, 7))

# Señal sinusoidal pura
plt.subplot(3, 1, 1)
plt.plot(t, x1)
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.title('Señal Sinusoidal')

# Señal sinusoidal con crecimiento exponencial
plt.subplot(3, 1, 2)
plt.plot(t, x2)
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.title('Señal Sinusoidal con Crecimiento Exponencial')

# Señal sinusoidal con decaimiento exponencial
plt.subplot(3, 1, 3)
plt.plot(t, x3)
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.title('Señal Sinusoidal con Decaimiento Exponencial')

plt.tight_layout()
plt.show()
