import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Parámetros del filtro Chebyshev II
fs = 100.0  # Frecuencia de muestreo (Hz)
wp = 15.0 / (fs / 2)  # Frecuencia de paso normalizada
ws = 20.0 / (fs / 2)  # Frecuencia de parada normalizada
Rp = 0.1  # Ondulación en banda de paso (dB)
Rs = 40.0  # Atenuación en banda de parada (dB)

# Diseño del filtro Chebyshev II
N, Wn = signal.cheb2ord(wp, ws, Rp, Rs, analog=False)
b, a = signal.cheby2(N, Rs, Wn, btype='low', analog=False, output='ba')

# Respuesta en frecuencia
w, h = signal.freqz(b, a, worN=4000, fs=fs)  # Aumentar resolución a 4000 puntos
magnitude = 20 * np.log10(np.abs(h) + 1e-10)
phase = np.unwrap(np.angle(h))
group_delay = -np.diff(phase) / np.diff(w)

# Respuesta al impulso
t, impulse_response = signal.impulse((b, a), T=None, N=200)  # Aumentar a 200 puntos

# Frecuencias exactas
w_exact = np.linspace(0, fs/2, 4000)
_, h_exact = signal.freqz(b, a, worN=w_exact)
magnitude_exact = 20 * np.log10(np.abs(h_exact) + 1e-10)
passband_edge = w_exact[np.where(magnitude_exact >= -Rp)[0][-1]]
stopband_edge = w_exact[np.where(magnitude_exact <= -Rs)[0][0]]

# Gráficos profesionales
plt.style.use('seaborn')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['axes.labelsize'] = 12
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['legend.fontsize'] = 10

# 1. Magnitud
plt.figure(1)
plt.plot(w, magnitude, 'b-', linewidth=2, label='Magnitud (dB)')
plt.axhline(0, color='gray', linestyle='-', linewidth=0.5, label='0 dB')
plt.axhline(-Rp, color='orange', linestyle='--', linewidth=1.5, label=f'-{Rp} dB')
plt.axhline(-Rs, color='green', linestyle='--', linewidth=1.5, label=f'-{Rs} dB')
plt.axvline(15, color='red', linestyle=':', linewidth=1.5, label='F_p = 15 Hz')
plt.axvline(20, color='purple', linestyle=':', linewidth=1.5, label='F_s = 20 Hz')
plt.axvline(passband_edge, color='cyan', linestyle='-.', linewidth=1.5, label=f'Borde Paso: {passband_edge:.2f} Hz')
plt.axvline(stopband_edge, color='magenta', linestyle='-.', linewidth=1.5, label=f'Borde Parada: {stopband_edge:.2f} Hz')
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Respuesta de Magnitud - Chebyshev II', color='navy')
plt.xlabel('Frecuencia (Hz)')
plt.ylabel('Magnitud (dB)')
plt.legend()
plt.ylim(-50, 1)  # Zoom ajustado para resaltar ondulación
plt.xlim(0, 30)  # Enfocar en 0-30 Hz
plt.savefig('cheby2_magnitude.png', dpi=300)
plt.close()

# 2. Log-Magnitud
plt.figure(2)
plt.semilogx(w, magnitude, 'b-', linewidth=2, label='Log-Magnitud (dB)')
plt.axhline(0, color='gray', linestyle='-', linewidth=0.5, label='0 dB')
plt.axhline(-Rp, color='orange', linestyle='--', linewidth=1.5, label=f'-{Rp} dB')
plt.axhline(-Rs, color='green', linestyle='--', linewidth=1.5, label=f'-{Rs} dB')
plt.axvline(15, color='red', linestyle=':', linewidth=1.5, label='F_p = 15 Hz')
plt.axvline(20, color='purple', linestyle=':', linewidth=1.5, label='F_s = 20 Hz')
plt.axvline(passband_edge, color='cyan', linestyle='-.', linewidth=1.5, label=f'Borde Paso: {passband_edge:.2f} Hz')
plt.axvline(stopband_edge, color='magenta', linestyle='-.', linewidth=1.5, label=f'Borde Parada: {stopband_edge:.2f} Hz')
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Respuesta Log-Magnitud - Chebyshev II', color='navy')
plt.xlabel('Frecuencia (Hz)')
plt.ylabel('Magnitud (dB)')
plt.legend()
plt.ylim(-50, 1)  # Zoom ajustado
plt.xlim(1, 50)  # Escala logarítmica con enfoque
plt.savefig('cheby2_log_magnitude.png', dpi=300)
plt.close()

# 3. Retardo de Grupo
plt.figure(3)
plt.plot(w[1:], group_delay, 'orange', linewidth=2, label='Retardo de Grupo')
plt.axvline(15, color='red', linestyle=':', linewidth=1.5, label='F_p = 15 Hz')
plt.axvline(20, color='purple', linestyle=':', linewidth=1.5, label='F_s = 20 Hz')
plt.axvline(passband_edge, color='cyan', linestyle='-.', linewidth=1.5, label=f'Borde Paso: {passband_edge:.2f} Hz')
plt.axvline(stopband_edge, color='magenta', linestyle='-.', linewidth=1.5, label=f'Borde Parada: {stopband_edge:.2f} Hz')
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Retardo de Grupo - Chebyshev II', color='navy')
plt.xlabel('Frecuencia (Hz)')
plt.ylabel('Retardo (muestras)')
plt.legend()
plt.ylim(0, 25)  # Ampliado para variaciones
plt.xlim(0, 30)  # Enfocado en 0-30 Hz
plt.savefig('cheby2_group_delay.png', dpi=300)
plt.close()

# 4. Respuesta al Impulso
plt.figure(4)
plt.plot(t[:50], impulse_response[:50], 'b-', linewidth=2, label='Respuesta al Impulso')  # Mostrar primeros 50 puntos
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Respuesta al Impulso - Chebyshev II', color='navy')
plt.xlabel('Tiempo (muestras)')
plt.ylabel('Amplitud')
plt.legend()
plt.savefig('cheby2_impulse_response.png', dpi=300)
plt.close()

# 5. Diagrama de Polos-Ceros
plt.figure(5)
zeros, poles, _ = signal.tf2zpk(b, a)
plt.scatter(np.real(poles), np.imag(poles), c='red', marker='x', s=100, label='Polos')
plt.scatter(np.real(zeros), np.imag(zeros), c='blue', marker='o', s=100, label='Ceros')
plt.axhline(0, color='black', linewidth=0.5, linestyle='--')
plt.axvline(0, color='black', linewidth=0.5, linestyle='--')
theta = np.linspace(0, 2*np.pi, 100)
plt.plot(np.cos(theta), np.sin(theta), 'k--', linewidth=0.5, label='Círculo Unitario')
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Diagrama de Polos-Ceros - Chebyshev II', color='navy')
plt.xlabel('Parte Real')
plt.ylabel('Parte Imaginaria')
plt.legend()
plt.axis('equal')
plt.xlim(-1.5, 1.5)
plt.ylim(-1.5, 1.5)  # Escala simétrica mejorada
plt.savefig('cheby2_zp_plot.png', dpi=300)
plt.close()

print(f"Orden del filtro: {N}")
print(f"Borde exacto de banda de paso: {passband_edge:.2f} Hz")
print(f"Borde exacto de banda de parada: {stopband_edge:.2f} Hz")
print("Gráficos guardados como: cheby2_magnitude.png, cheby2_log_magnitude.png, cheby2_group_delay.png, cheby2_impulse_response.png, cheby2_zp_plot.png")