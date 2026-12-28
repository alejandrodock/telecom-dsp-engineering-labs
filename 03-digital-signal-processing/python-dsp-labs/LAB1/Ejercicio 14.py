# Onda diente de sierra con diferente ancho

import numpy as np
from scipy import signal
import matplotlib.pyplot as plt

t = np.linspace(0, 1, 1000)
f = 5
width = [0.1, 0.2, 0.5, 0.8]

for i in range(len(width)):
    x = signal.sawtooth(2 * np.pi * f * t, width[i])
    plt.subplot(2, 2, i + 1)
    plt.plot(t, x), plt.xlabel('Tiempo (t)'), plt.ylabel('Amplitud (V)')
    plt.ylim(-2, 2), plt.title('Onda diente de sierra (ancho={})'.format(width[i]))
    plt.tight_layout()

plt.show() 