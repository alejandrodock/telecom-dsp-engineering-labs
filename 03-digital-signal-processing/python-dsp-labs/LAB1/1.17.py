import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-10, 10, 1000)
mu = 0  # Valor medio
sigma = [0.1, 1, 2, 5]  # Desviación estándar

for i in range(len(sigma)):
    k = 1 / np.sqrt(2 * np.pi * sigma[i]**2)
    x = k * np.exp(-((t-mu)**2) / (2 * sigma[i]**2))
    plt.subplot(2, 2, i+1)
    plt.plot(t, x)
    plt.xlabel('Tiempo')
    plt.ylabel('Amplitud')
    plt.title('$\sigma = {}$'.format(sigma[i]))

plt.tight_layout()
plt.show()