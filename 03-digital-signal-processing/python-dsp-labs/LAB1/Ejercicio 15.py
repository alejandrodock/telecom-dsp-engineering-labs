# Generación de la función sinc

import numpy as np
import matplotlib.pyplot as plt

# Paso 1: Definición de la variable independiente
t = np.linspace(-10, 10, 1000)

# Paso 2: Generación de la función sinc
x = np.sinc(t)  # np.sinc en NumPy ya incluye la normalización por pi

# Paso 3: Graficando la función sinc
plt.figure(figsize=(8, 5))  # Definir tamaño de la figura
plt.plot(t, x, label=r'$\mathrm{sinc}(t)$', color='b')
plt.axhline(0, color='gray', linestyle='--', linewidth=0.8)  # Línea horizontal en y=0
plt.axvline(0, color='gray', linestyle='--', linewidth=0.8)  # Línea vertical en x=0
plt.xlabel('Tiempo')
plt.ylabel('Amplitud')
plt.title('Función sinc')
plt.legend()
plt.grid(True)  
plt.show()  
