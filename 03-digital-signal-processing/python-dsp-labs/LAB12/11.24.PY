import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import cheby2, freqz, cheb2ord, dimpulse, dlti, group_delay
from numpy import angle

# Frecuencias normalizadas (π = 1)
wp = [0.2, 0.75]  # Bandas de paso
ws = [0.3, 0.6]   # Bandas de rechazo

# Parámetros
gpass = 0.5   # ripple en la banda de paso (dB)
gstop = 40    # atenuación en la banda de rechazo (dB)

# Obtener el orden mínimo del filtro y las frecuencias críticas
N, Wn = cheb2ord(wp, ws, gpass, gstop)
print(f"Orden del filtro: {N}")

# Diseñar el filtro Chebyshev Tipo II
b, a = cheby2(N, gstop, Wn, btype='bandstop')

# Respuesta en frecuencia
w, h = freqz(b, a, worN=1024)
w_norm = w / np.pi
h_dB = 20 * np.log10(np.maximum(abs(h), 1e-5))

# Respuesta al impulso
system = dlti(b, a)
t, imp = dimpulse(system, n=50)
imp = np.squeeze(imp)

# Retardo de grupo
w_gd, gd = group_delay((b, a))
w_gd_norm = w_gd / np.pi

# Polos y ceros
z = np.roots(b)
p = np.roots(a)

# Gráficas
plt.figure(figsize=(12, 12))

# 1. Respuesta en magnitud (lineal)
plt.subplot(5, 1, 1)
plt.plot(w_norm, np.abs(h))
plt.title("Linear Magnitude Response")
plt.xlabel(r'$\omega/\pi$')
plt.ylabel('Magnitude')
plt.grid(True)
plt.ylim([0, 1.1])

# 2. Respuesta en magnitud (dB)
plt.subplot(5, 1, 2)
plt.plot(w_norm, h_dB)
plt.title("Log-Magnitude Response")
plt.xlabel(r'$\omega/\pi$')
plt.ylabel("Decibels")
plt.grid(True)
plt.ylim([-80, 5])

# 3. Respuesta al impulso
plt.subplot(5, 1, 3)
plt.stem(t, imp, basefmt=" ")
plt.title("Impulse Response")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)

# 4. Retardo de grupo
plt.subplot(5, 1, 4)
plt.plot(w_gd_norm, gd)
plt.title("Group Delay Response")
plt.xlabel(r'$\omega/\pi$')
plt.ylabel("Samples")
plt.grid(True)

# 5. Diagrama de Polos y Ceros
plt.subplot(5, 1, 5)
theta = np.linspace(0, 2*np.pi, 300)
plt.plot(np.cos(theta), np.sin(theta), 'k--')  # Círculo unidad
plt.plot(np.real(z), np.imag(z), 'go', label='Zeros')
plt.plot(np.real(p), np.imag(p), 'rx', label='Poles')
plt.title("Poles and Zeros in Z-plane")
plt.xlabel("Re")
plt.ylabel("Im")
plt.grid(True)
plt.axis('equal')
plt.legend()

plt.tight_layout()
plt.show()