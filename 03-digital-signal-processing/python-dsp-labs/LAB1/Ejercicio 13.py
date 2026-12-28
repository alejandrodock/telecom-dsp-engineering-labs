# Onda cuadrada con un ciclo de trabajo diferente

import numpy as np
from scipy import signal
import matplotlib.pyplot as plt

t = np.linspace(0, 1, 100)
f = 5
duty = [0.15, 0.25, 0.5, 0.75]

for i in range(len(duty)):
    x = signal.square(2 * np.pi * f * t, duty[i])
    plt.subplot(2, 2, i + 1)
    plt.plot(t, x), plt.xlabel('Tiempo (t)'), plt.ylabel('Amplitud (V)')
    plt.ylim(-2, 2), plt.title('Onda cuadrada (duty={})'.format(duty[i]))
    plt.tight_layout()

plt.show() 