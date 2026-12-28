import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Parámetros del filtro
r = 0.9              # Radio de los polos
omega0 = np.pi / 3   # Frecuencia angular central (rad)
K = 8                # Orden del filtro
b0 = 1.0             # Ganancia máxima inicial (ajustada luego)

# Definir la función de transferencia H(z)
def hz_transfer_function(z, r, omega0, K, b0):
    denom = 1 - 2 * r * np.cos(omega0) * z**(-1) + r**2 * z**(-2)
    return b0 / (denom ** K)

# Generar la respuesta en frecuencia (aproximación para análisis)
n_freq = np.arange(-50, 51)  # Rango de tiempo simétrico para frecuencia
z = np.exp(1j * 2 * np.pi * np.linspace(0, 0.5, 500))  # Plano z (0 a π)
H = hz_transfer_function(z, r, omega0, K, b0)

# Ajustar b0 para ganancia máxima de 0 dB
b0 = 1 / np.max(np.abs(H))
H = hz_transfer_function(z, r, omega0, K, b0)

# Calcular magnitud y retardo de grupo
magnitude = 20 * np.log10(np.abs(H) + 1e-10)  # Magnitud en dB
w = 2 * np.pi * np.linspace(0, 0.5, 500)      # Frecuencia angular (0 a π)
group_delay = -np.diff(np.unwrap(np.angle(H))) / np.diff(w)  # Retardo de grupo

# Generar la señal de entrada: dos pulsos Gaussianos modulados
N_signal = 100
t_extended = np.arange(400)  # Vector de tiempo extendido a 400 muestras
mu = 0
sigma = 2
gaussian_pulse = (1 / np.sqrt(2 * np.pi * sigma**2)) * np.exp(-((t_extended[:N_signal] - mu)**2) / (2 * sigma**2))
omega1 = 0.34 * np.pi
omega2 = 0.6 * np.pi
modulated_signal = gaussian_pulse * (np.sin(omega1 * t_extended[:N_signal]) + np.cos(omega2 * t_extended[:N_signal]))
input_signal = np.concatenate([np.zeros(50), modulated_signal, np.zeros(250)])  # 400 muestras totales

# Calcular la salida filtrada
system = signal.lti([b0], [1, -2 * r * np.cos(omega0), r**2])  # Sistema LTI de segundo orden
t_out, y_out, _ = signal.lsim(system, input_signal, t_extended)

# Gráficos con estilo resaltante
plt.style.use('seaborn')  # Estilo base atractivo

# 1. Respuesta de magnitud y retardo de grupo
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(w / np.pi, magnitude, 'b-', linewidth=2, label='Magnitud [dB]')
plt.axvline(omega0 / np.pi, color='orange', linestyle='--', linewidth=1.5, label=f'ω₀ = {omega0/np.pi:.2f}π')
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Respuesta de Magnitud del Filtro', fontsize=14, color='navy')
plt.xlabel('Frecuencia Normalizada (π rad)', fontsize=12)
plt.ylabel('Magnitud (dB)', fontsize=12)
plt.legend(fontsize=10)
plt.ylim(-40, 5)

plt.subplot(1, 2, 2)
plt.plot(w[1:] / np.pi, group_delay, 'orange', linewidth=2, label='Retardo de Grupo')
plt.axvline(omega0 / np.pi, color='b', linestyle='--', linewidth=1.5, label=f'ω₀ = {omega0/np.pi:.2f}π')
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Retardo de Grupo del Filtro', fontsize=14, color='navy')
plt.xlabel('Frecuencia Normalizada (π rad)', fontsize=12)
plt.ylabel('Retardo de Grupo (muestras)', fontsize=12)
plt.legend(fontsize=10)
plt.ylim(0, 40)
plt.tight_layout()
plt.savefig('magnitude_group_delay.png', dpi=300)
plt.close()

# 2. Espectro de la señal de entrada
freqs = np.fft.fftfreq(len(input_signal)) * 2 * np.pi
fft_input = np.fft.fft(input_signal)
magnitude_spectrum = 20 * np.log10(np.abs(fft_input) + 1e-10)

plt.figure(figsize=(8, 5))
plt.plot(freqs[:len(freqs)//2] / np.pi, magnitude_spectrum[:len(freqs)//2], 'b-', linewidth=2, label='Espectro')
plt.axvline(omega1 / np.pi, color='orange', linestyle='--', linewidth=1.5, label=f'ω₁ = {omega1/np.pi:.2f}π')
plt.axvline(omega2 / np.pi, color='orange', linestyle='--', linewidth=1.5, label=f'ω₂ = {omega2/np.pi:.2f}π')
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Espectro de la Señal de Entrada', fontsize=14, color='navy')
plt.xlabel('Frecuencia Normalizada (π rad)', fontsize=12)
plt.ylabel('Magnitud (dB)', fontsize=12)
plt.legend(fontsize=10)
plt.ylim(-60, 10)
plt.tight_layout()
plt.savefig('input_spectrum.png', dpi=300)
plt.close()

# 3. Señales de entrada y salida
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(t_extended, input_signal, 'b-', linewidth=2, label='Señal de Entrada')
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Señal de Entrada (Pulsos Gaussianos Modulados)', fontsize=14, color='navy')
plt.xlabel('Muestra (n)', fontsize=12)
plt.ylabel('Amplitud', fontsize=12)
plt.legend(fontsize=10)
plt.ylim(-0.3, 0.3)

plt.subplot(1, 2, 2)
plt.plot(t_out, y_out, 'orange', linewidth=2, label='Señal de Salida')
plt.grid(True, linestyle=':', linewidth=0.5)
plt.title('Señal de Salida (Filtrada)', fontsize=14, color='navy')
plt.xlabel('Tiempo (s)', fontsize=12)
plt.ylabel('Amplitud', fontsize=12)
plt.legend(fontsize=10)
plt.ylim(-0.3, 0.3)
plt.tight_layout()
plt.savefig('input_output_signals.png', dpi=300)
plt.close()

print("Análisis completado. Gráficos guardados como: magnitude_group_delay.png, input_spectrum.png, input_output_signals.png")