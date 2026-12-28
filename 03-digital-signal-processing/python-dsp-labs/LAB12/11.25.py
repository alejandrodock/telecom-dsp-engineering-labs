import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from matplotlib.patches import Circle

# --- Parámetros del filtro (de Ejemplo 11.25) ---
omegap = np.array([0.3, 0.6])  # Frecuencias de la banda de paso (normalizadas por pi)
omegas = np.array([0.2, 0.7])  # Frecuencias de la banda de rechazo (normalizadas por pi)
Ap = 0.1                      # Rizado en la banda de paso (dB)
As = 60                       # Atenuación en las bandas de rechazo (dB)

# --- Diseño del filtro elíptico ---
# ellipord determina el orden mínimo del filtro y las frecuencias de corte
N, omegac = signal.ellipord(omegap, omegas, Ap, As, analog=False)
print(f"Orden del filtro (N): {N}") # N en ellipord es la mitad del orden total para pasabanda
# El orden total del filtro es 2*N para pasabanda

# ellip diseña el filtro elíptico digital
# Para un filtro pasabanda, ellip devuelve un filtro de orden 2*N
B, A = signal.ellip(N, Ap, As, omegac, btype='bandpass', analog=False)

# --- Cálculo de las respuestas del filtro ---
# Frecuencias para el análisis
w, H = signal.freqz(B, A, worN=2048) # Respuesta en frecuencia
w_norm_pi = w / np.pi               # Frecuencias normalizadas por pi

# Magnitud en dB
magnitude_db = 20 * np.log10(np.abs(H))

# Retardo de grupo
# El retardo de grupo se calcula como -d(fase)/d(frecuencia)
# scipy.signal.group_delay devuelve el retardo de grupo en muestras
w_gd, gd = signal.group_delay((B, A), w)

# Respuesta al impulso
# Generamos una respuesta al impulso de 100 muestras
impulse_response = signal.lfilter(B, A, signal.unit_impulse(101))

# --- Polos y Ceros ---
zeros = np.roots(B)
poles = np.roots(A)

# --- Gráficas ---
plt.figure(figsize=(12, 10))

# 1. Magnitud Respuesta
plt.subplot(3, 2, 1)
plt.plot(w_norm_pi, np.abs(H))
plt.title('Magnitude Response')
plt.xlabel(r'$\omega/\pi$')
plt.ylabel('Magnitude')
plt.grid(True)
# Añadir líneas verticales para las bandas de interés
plt.axvline(0.2, color='gray', linestyle='--', alpha=0.7)
plt.axvline(0.3, color='gray', linestyle='--', alpha=0.7)
plt.axvline(0.6, color='gray', linestyle='--', alpha=0.7)
plt.axvline(0.7, color='gray', linestyle='--', alpha=0.7)
plt.ylim(0, 1.1)

# 2. Log-Magnitud Respuesta (Decibeles)
plt.subplot(3, 2, 2)
plt.plot(w_norm_pi, magnitude_db)
plt.title('Log-Magnitude Response')
plt.xlabel(r'$\omega/\pi$')
plt.ylabel('Decibels')
plt.grid(True)
# Añadir líneas verticales para las bandas de interés
plt.axvline(0.2, color='gray', linestyle='--', alpha=0.7)
plt.axvline(0.3, color='gray', linestyle='--', alpha=0.7)
plt.axvline(0.6, color='gray', linestyle='--', alpha=0.7)
plt.axvline(0.7, color='gray', linestyle='--', alpha=0.7)
plt.ylim(-80, 5) # Ajustar límites para mejor visualización como en la figura
plt.yticks([-80, -60, 0]) # Ajustar ticks del eje y

# 3. Group-Delay Response
plt.subplot(3, 2, 3)
plt.plot(w_gd / np.pi, gd)
plt.title('Group-Delay Response')
plt.xlabel(r'$\omega/\pi$')
plt.ylabel('Samples')
plt.grid(True)
# Añadir líneas verticales para las bandas de interés
plt.axvline(0.2, color='gray', linestyle='--', alpha=0.7)
plt.axvline(0.3, color='gray', linestyle='--', alpha=0.7)
plt.axvline(0.6, color='gray', linestyle='--', alpha=0.7)
plt.axvline(0.7, color='gray', linestyle='--', alpha=0.7)
plt.ylim(0, 50) # Ajustar límites para mejor visualización

# 4. Impulse Response
plt.subplot(3, 2, 4)
plt.stem(np.arange(len(impulse_response)), impulse_response)
plt.title('Impulse Response')
plt.xlabel('n')
plt.ylabel('Amplitude')
plt.grid(True)
plt.xlim(0, 100)
plt.ylim(-0.4, 0.4) # Ajustar límites para mejor visualización

# 5. Polos y Ceros
plt.subplot(3, 2, (5, 6)) # Ocupa las dos posiciones inferiores
unit_circle = Circle((0, 0), 1, color='black', fill=False, linestyle='--')
ax = plt.gca()
ax.add_patch(unit_circle)
ax.plot(np.real(zeros), np.imag(zeros), 'o', markersize=9, label='Zeros', fillstyle='none') # Ceros
ax.plot(np.real(poles), np.imag(poles), 'x', markersize=9, label='Poles') # Polos
ax.set_title('Poles and Zeros Plot')
ax.set_xlabel('Real')
ax.set_ylabel('Imaginary')
ax.grid(True)
ax.set_aspect('equal', adjustable='box') # Asegurar que el círculo unitario se vea como un círculo
plt.xlim([-1.2, 1.2])
plt.ylim([-1.2, 1.2])
plt.legend()

plt.tight_layout()
plt.show()