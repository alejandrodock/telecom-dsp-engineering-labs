import numpy as np
import sounddevice as sd

f = 1000  # Frecuencia de la señal
fs = 8000  # Tasa de muestreo
a = -5  # Factor de decaimiento
b = 5  # Factor de crecimiento
t = np.linspace(0, 1, fs)

x1 = np.exp(a*t)*np.sin(2*np.pi*f*t)
x2 = np.exp(b*t)*np.sin(2*np.pi*f*t)

sd.play(x1, fs)
sd.wait()
sd.play(x2, fs)
sd.wait()

