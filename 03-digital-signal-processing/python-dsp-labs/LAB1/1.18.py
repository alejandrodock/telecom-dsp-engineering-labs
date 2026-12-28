import numpy as np
import sounddevice as sd

f = 1000  # Frecuencia de la señal
fs = 8000  # Tasa de muestreo
t = np.arange(0, 1, 1/fs)  # Genera un arreglo de tiempos
x = np.sin(2 * np.pi * f * t)  # Genera la señal senoidal

sd.play(x, fs)  # Reproduce la señal de audio
sd.wait()  # Espera a que termine la reproducción