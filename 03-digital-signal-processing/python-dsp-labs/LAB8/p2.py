import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# --- Parámetros del resonador digital ---
r1 = 0.95  # Radio del polo para el resonador del inciso a
r2 = 0.707  # Radio del polo para el resonador del inciso b
theta = np.pi / 2  # Fase del polo, determina la frecuencia de resonancia (ω_r = π/2)

# --- Coeficientes del denominador ---
# H(z) = 1 / (1 + a z^-2), donde a = r^2
a1 = r1**2  # Coeficiente para r = 0.95, a1 = 0.9025
a2 = r2**2  # Coeficiente para r = 0.707, a2 = 0.5

# --- Definición del período de muestreo ---
dt = 1.0  # Período de muestreo (normalizado)

# --- Definición de los sistemas IIR ---
# H(z) = 1 / (1 + a z^-2) => num = [1], den = [1, 0, a]
sys1 = signal.dlti([1], [1, 0, a1], dt=dt)  # Sistema para r = 0.95
sys2 = signal.dlti([1], [1, 0, a2], dt=dt)  # Sistema para r = 0.707

# --- Generación de la señal chirp ---
n_samples = 200  # Número de muestras para la señal
t = np.arange(n_samples)
f0 = 0.0  # Frecuencia inicial normalizada (0 a 1, donde 1 es la frecuencia de Nyquist)
f1 = 0.4  # Frecuencia final normalizada
chirp_signal = signal.chirp(t, f0, t[-1], f1, method='linear')

# --- Filtrado de la señal chirp ---
y1 = signal.lfilter(sys1.num, sys1.den, chirp_signal)  # Filtrado para r = 0.95
y2 = signal.lfilter(sys2.num, sys2.den, chirp_signal)  # Filtrado para r = 0.707

# --- Cálculo de la respuesta en frecuencia (se mantiene igual) ---
w, H1 = signal.freqz([1], [1, 0, a1], worN=512)  # Respuesta en frecuencia para r = 0.95
w, H2 = signal.freqz([1], [1, 0, a2], worN=512)  # Respuesta en frecuencia para r = 0.707
mag1 = 20 * np.log10(np.abs(H1))  # Magnitud en dB para r = 0.95
mag2 = 20 * np.log10(np.abs(H2))  # Magnitud en dB para r = 0.707
phase1 = np.unwrap(np.angle(H1))  # Fase en radianes para r = 0.95
phase2 = np.unwrap(np.angle(H2))  # Fase en radianes para r = 0.707
w_normalized = w / np.pi  # Frecuencia normalizada (ω/π)

# --- Definición de polos y ceros (se mantiene igual) ---
poles1 = [0.95j, -0.95j]  # Polos para r = 0.95
poles2 = [0.707j, -0.707j]  # Polos para r = 0.707
zeros = []  # No hay ceros en este sistema

# --- Cálculo del retardo de grupo y fase (se mantiene igual) ---
group_delay1 = -np.diff(phase1) / np.diff(w)  # Retardo de grupo para r = 0.95
group_delay2 = -np.diff(phase2) / np.diff(w)  # Retardo de grupo para r = 0.707
# Añadir un pequeño desplazamiento a w para evitar división por cero
w_shifted = w + 1e-10  # Desplazamiento para evitar w = 0
phase_delay1 = -phase1[:-1] / w_shifted[:-1]  # Retardo de fase para r = 0.95
phase_delay2 = -phase2[:-1] / w_shifted[:-1]  # Retardo de fase para r = 0.707
w_delay = w_normalized[:-1]  # Frecuencia para el retardo

# --- Gráficas para el inciso a (r = 0.95) ---
plt.figure(figsize=(12, 10))  # Tamaño de la figura

# Señal Chirp
plt.subplot(3, 2, 1)
plt.plot(t, chirp_signal)
plt.title('Señal Chirp de Entrada')
plt.xlabel('Tiempo (n)')
plt.ylabel('Amplitud')
plt.grid(True)

# Respuesta de la señal filtrada
plt.subplot(3, 2, 2)
plt.plot(t, y1)
plt.title('Respuesta al Chirp (r = 0.95)')
plt.xlabel('Tiempo (n)')
plt.ylabel('Amplitud')
plt.grid(True)

# Magnitud y Fase
plt.subplot(3, 2, 3)
plt.plot(w_normalized, mag1, label='Respuesta de Magnitud en dB', color='blue')
plt.plot(w_normalized, phase1, label='Fase en radianes', color='orange')
plt.title('Respuesta de Magnitud y Fase (r = 0.95)')
plt.xlabel('Frecuencia Normalizada')
plt.ylabel('Magnitud (dB) / Fase (rad)')
plt.legend()
plt.grid(True)

# Diagrama de Polos y Ceros
plt.subplot(3, 2, 4)
plt.scatter(np.real(poles1), np.imag(poles1), marker='x', color='red', label='Polos')
plt.scatter([], [], marker='o', color='blue', label='Ceros')  # No hay ceros
circle = plt.Circle((0, 0), 1, fill=False, color='black')
plt.gca().add_artist(circle)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.title('Diagrama de Polos y Ceros (r = 0.95)')
plt.xlabel('Re(z)')
plt.ylabel('Im(z)')
plt.legend()
plt.grid(True)
plt.axis('equal')

# Retardo de Grupo y Fase
plt.subplot(3, 2, 5)
plt.plot(w_delay, group_delay1, label='Retardo de Grupo (muestras)', color='blue')
plt.plot(w_delay, phase_delay1, label='Retardo de Fase (muestras)', color='orange')
plt.title('Retardo de Grupo y Fase (r = 0.95)')
plt.xlabel('Frecuencia Normalizada')
plt.ylabel('Retardo [n]')
plt.legend()
plt.grid(True)

# Ajustar el diseño
plt.tight_layout()
plt.show()

# --- Gráficas para el inciso b (r = 0.707) ---
plt.figure(figsize=(12, 10))  # Tamaño de la figura

# Señal Chirp
plt.subplot(3, 2, 1)
plt.plot(t, chirp_signal)
plt.title('Señal Chirp de Entrada')
plt.xlabel('Tiempo (n)')
plt.ylabel('Amplitud')
plt.grid(True)

# Respuesta de la señal filtrada
plt.subplot(3, 2, 2)
plt.plot(t, y2)
plt.title('Respuesta al Chirp (r = 0.707)')
plt.xlabel('Tiempo (n)')
plt.ylabel('Amplitud')
plt.grid(True)

# Magnitud y Fase
plt.subplot(3, 2, 3)
plt.plot(w_normalized, mag2, label='Respuesta de Magnitud en dB', color='blue')
plt.plot(w_normalized, phase2, label='Fase en radianes', color='orange')
plt.title('Respuesta de Magnitud y Fase (r = 0.707)')
plt.xlabel('Frecuencia Normalizada')
plt.ylabel('Magnitud (dB) / Fase (rad)')
plt.legend()
plt.grid(True)

# Diagrama de Polos y Ceros
plt.subplot(3, 2, 4)
plt.scatter(np.real(poles2), np.imag(poles2), marker='x', color='red', label='Polos')
plt.scatter([], [], marker='o', color='blue', label='Ceros')  # No hay ceros
circle = plt.Circle((0, 0), 1, fill=False, color='black')
plt.gca().add_artist(circle)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.title('Diagrama de Polos y Ceros (r = 0.707)')
plt.xlabel('Re(z)')
plt.ylabel('Im(z)')
plt.legend()
plt.grid(True)
plt.axis('equal')

# Retardo de Grupo y Fase
plt.subplot(3, 2, 5)
plt.plot(w_delay, group_delay2, label='Retardo de Grupo (muestras)', color='blue')
plt.plot(w_delay, phase_delay2, label='Retardo de Fase (muestras)', color='orange')
plt.title('Retardo de Grupo y Fase (r = 0.707)')
plt.xlabel('Frecuencia Normalizada')
plt.ylabel('Retardo [n]')
plt.legend()
plt.grid(True)

# Ajustar el diseño
plt.tight_layout()
plt.show()