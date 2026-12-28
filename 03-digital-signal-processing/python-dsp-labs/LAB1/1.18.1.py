import numpy as np
import sounddevice as sd
import scipy.signal as sg

# Parámetros generales
fs = 8000  # Frecuencia de muestreo (Hz)
duration = 1  # Duración de la señal en segundos
t = np.arange(0, duration, 1/fs)  # Vector de tiempo
f = 500  # Frecuencia de la señal en Hz

# Generación de diferentes tipos de señales
sine_wave = np.sin(2 * np.pi * f * t)  # Onda senoidal
square_wave = sg.square(2 * np.pi * f * t)  # Onda cuadrada
triangle_wave = sg.sawtooth(2 * np.pi * f * t, 0.5)  # Onda triangular
sawtooth_wave = sg.sawtooth(2 * np.pi * f * t)  # Onda diente de sierra

# Menú para seleccionar la función a reproducir
print("Selecciona la función de audio para escuchar:")
print("1: Onda Senoidal")
print("2: Onda Cuadrada")
print("3: Onda Triangular")
print("4: Onda Diente de Sierra")

opcion = int(input("Ingresa el número de la función a reproducir: "))

# Seleccionar la señal a reproducir
if opcion == 1:
    signal = sine_wave
    print("Reproduciendo: Onda Senoidal")
elif opcion == 2:
    signal = square_wave
    print("Reproduciendo: Onda Cuadrada")
elif opcion == 3:
    signal = triangle_wave
    print("Reproduciendo: Onda Triangular")
elif opcion == 4:
    signal = sawtooth_wave
    print("Reproduciendo: Onda Diente de Sierra")
else:
    print("Opción inválida, reproduciendo Onda Senoidal por defecto.")
    signal = sine_wave

# Reproducir la señal seleccionada
sd.play(signal, fs)
sd.wait()

print("Reproducción terminada.")
