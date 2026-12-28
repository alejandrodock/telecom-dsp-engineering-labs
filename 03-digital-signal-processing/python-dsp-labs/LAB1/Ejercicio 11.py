import numpy as np

import matplotlib.pyplot as plt

t1 = np.linspace(0, 1, 100)

# Definiendo las frecuencias de las señales
f1, f2, f3 = 0, 5, 10

# Generación de la señal-1
x1 = np.sin(2 * np.pi * f2 * t1)

# Generación de la señal-2
x2 = np.sin(2 * np.pi * f1 * t1)
x3 = np.sin(2 * np.pi * f3 * t1)

x = np.concatenate([x1, x2, x3])
y = np.concatenate([x3, x2, x1])

# Graficando el resultado
t = np.linspace(0, 1, 300)

plt.subplot(2, 1, 1), plt.plot(t, x), plt.xlabel('Tiempo (t)'), plt.ylabel('Amplitud (V)')

plt.title('Señal-1'), plt.subplot(2, 1, 2), plt.plot(t, y)

plt.xlabel('Tiempo (t)'), plt.ylabel('Amplitud (V)'), plt.title('Señal-2')

plt.tight_layout()
plt.show() 