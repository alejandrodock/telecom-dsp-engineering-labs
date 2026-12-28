import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0,1,1000)

# Generación de señales de tiempo continuo
fm = 10  # Frecuencia de la señal moduladora
fc = 100  # Frecuencia de la señal portadora
message = np.sin(2*np.pi*fm*t)
carrier = np.sin(2*np.pi*fc*t)

m = [0.25, 0.5, 1, 1.5]  # Índice de modulación

for i in range(len(m)):
    mod_sig = (1 + m[i]*message)*carrier
    plt.subplot(2, 2, i + 1)
    plt.plot(t, mod_sig)
    plt.xlabel('Tiempo')
    plt.ylabel('Amplitud')
    plt.title('Señal modulada con m = {}'.format(m[i]))
plt.tight_layout()
plt.show()