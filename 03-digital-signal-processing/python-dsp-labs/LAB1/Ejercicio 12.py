# Generación de señales chirp

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import chirp

# Paso 1: Generación de la señal chirp
t = np.linspace(0, 10, 10000)
x1 = chirp(t, f0=10, f1=1, t1=10, method='linear')
x2 = chirp(t, f0=10, f1=1, t1=10, method='quadratic')
x3 = chirp(t, f0=10, f1=1, t1=10, method='logarithmic')
x4 = chirp(t, f0=10, f1=1, t1=10, method='hyperbolic')

# Paso 2: Graficando las señales
plt.subplot(2, 2, 1), plt.plot(t, x1), plt.xlabel('Tiempo (t)'), plt.ylabel('Amplitud (V)'),
plt.title('Chirp lineal'), plt.subplot(2, 2, 2), plt.plot(t, x2), plt.xlabel('Tiempo (t)'),
plt.ylabel('Amplitud (V)'), plt.title('Chirp cuadrático'), plt.subplot(2, 2, 3),
plt.plot(t, x3), plt.xlabel('Tiempo (t)'), plt.ylabel('Amplitud (V)'),
plt.title('Chirp logarítmico'), plt.subplot(2, 2, 4), plt.plot(t, x4), plt.xlabel('Tiempo (t)'),
plt.ylabel('Amplitud (V)'), plt.title('Chirp hiperbólico')

plt.tight_layout()

plt.show() 