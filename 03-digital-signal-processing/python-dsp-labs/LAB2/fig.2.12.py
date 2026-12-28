#MATERIA : PROCESAMIENTO DIGITAL DE SENALES ETN1016
#CONVOLUCION
import numpy as np
import matplotlib.pyplot as plt

# 1. Definir la secuencia de entrada x[n]
n_x = np.arange(0, 31)
x = 0.5 * np.ones_like(n_x)

# 2. Definir la respuesta al impulso h[n]
n_h = np.arange(0, 11)
h = 0.8 ** n_h

# 3. Calcular la salida y[n] = x[n] * h[n] mediante convolución
y = np.convolve(x, h)
n_y = np.arange(0, len(y))

# 4. Graficar las tres secuencias en subplots
plt.figure(figsize=(10, 8))

# Subplot 1: Secuencia de entrada x[n]
plt.subplot(3, 1, 1)
plt.stem(n_x, x, linefmt='r-', markerfmt='ro', basefmt='k-')
plt.title("Secuencia de entrada ")
plt.xlabel("n")
plt.ylabel("x[n]")
plt.xlim(-10, 50) 

# Subplot 2: Respuesta al impulso h[n]
plt.subplot(3, 1, 2)
plt.stem(n_h, h, linefmt='b-', markerfmt='bo', basefmt='k-')
plt.title("respuesta el impulso ")
plt.xlabel("n")
plt.ylabel("h[n]")
plt.xlim(-10, 50) 

# Subplot 3: Secuencia de salida y[n]
plt.subplot(3, 1, 3)
plt.stem(n_y, y, linefmt='m-', markerfmt='mo', basefmt='k-')
plt.title("Secuencia de salida y[n] = x[n] * h[n]")
plt.xlabel("n")
plt.ylabel("y[n]")
plt.xlim(-10, 50) 

plt.tight_layout()
plt.show()
