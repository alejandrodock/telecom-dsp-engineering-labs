import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Parámetros del filtro
N = 7  # Orden del filtro
fc = 20  # Frecuencia de corte en Hz (3 dB)
omega_c = 2 * np.pi * fc  # Frecuencia de corte angular en rad/s

# (a) Determinar y graficar las ubicaciones de los polos de Hc(s)
# Calcular los polos usando scipy.signal.butter
sos = signal.butter(N, omega_c, btype='low', analog=True, output='sos')
poles = signal.sos2zpk(sos)[1]  # Extraer los polos

# Preparar la figura para los polos
plt.figure(figsize=(10, 10))
plt.plot([p.real for p in poles], [p.imag for p in poles], 'rx', markersize=12, label='Polos')
plt.plot(0, 0, 'bo', markersize=10, label='Origen')
circle = plt.Circle((0, 0), omega_c, fill=False, color='b', linestyle='--', label=f'Círculo de radio {fc} Hz ({omega_c:.0f} rad/s)')
ax = plt.gca()
ax.add_artist(circle)
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)
ax.grid(True, which='both', linestyle=':', linewidth=0.5)
ax.set_title('Ubicaciones de los Polos del Filtro Butterworth de Orden 7', fontsize=14, pad=15)
ax.set_xlabel('Parte Real (rad/s)', fontsize=12)
ax.set_ylabel('Parte Imaginaria (rad/s)', fontsize=12)
ax.legend(fontsize=10)
ax.axis('equal')
plt.tight_layout()
plt.savefig('pole_locations.png', dpi=300)
plt.close()

# (b) Graficar las respuestas de magnitud y log-magnitud en el rango [0, 100] Hz
# Generar vector de frecuencias
frequencies = np.linspace(0, 100, 1000)  # Rango de 0 a 100 Hz
omega = 2 * np.pi * frequencies  # Convertir a rad/s

# Calcular la respuesta en frecuencia usando freqs (para filtros analógicos)
w, h = signal.freqs(signal.sos2tf(sos)[0], signal.sos2tf(sos)[1], worN=omega)

# Convertir la respuesta a magnitud y log-magnitud
magnitude = np.abs(h)  # Magnitud
log_magnitude_db = 20 * np.log10(np.abs(h) + 1e-10)  # Log-magnitud en dB (evitar log(0))

# Preparar la figura para las respuestas
plt.figure(figsize=(14, 6))

# Gráfico de magnitud lineal
plt.subplot(1, 2, 1)
plt.plot(frequencies, magnitude, 'b-', label='Magnitud |H(jω)|', linewidth=2)
plt.axvline(fc, color='r', linestyle='--', label=f'fc = {fc} Hz (-3 dB)')
plt.axhline(0.707, color='g', linestyle=':', label='0.707 (-3 dB)', linewidth=1.5)
plt.axhline(0.5, color='m', linestyle='-.', label='0.5 (-6 dB)', linewidth=1.5)
plt.grid(True, which='both', linestyle=':', linewidth=0.5)
plt.title('Respuesta de Magnitud del Filtro Butterworth', fontsize=14, pad=10)
plt.xlabel('Frecuencia (Hz)', fontsize=12)
plt.ylabel('Magnitud', fontsize=12)
plt.legend(fontsize=10)
plt.ylim(0, 1.2)

# Gráfico de log-magnitud
plt.subplot(1, 2, 2)
plt.semilogx(frequencies, log_magnitude_db, 'b-', label='Log-Magnitud |H(jω)| [dB]', linewidth=2)
plt.axvline(fc, color='r', linestyle='--', label=f'fc = {fc} Hz (-3 dB)')
plt.axhline(-3, color='g', linestyle=':', label='-3 dB', linewidth=1.5)
plt.axhline(-10, color='m', linestyle='-.', label='-10 dB', linewidth=1.5)
plt.axhline(-20, color='c', linestyle='-.', label='-20 dB', linewidth=1.5)
plt.grid(True, which='both', linestyle=':', linewidth=0.5)
plt.title('Respuesta de Log-Magnitud del Filtro Butterworth', fontsize=14, pad=10)
plt.xlabel('Frecuencia (Hz)', fontsize=12)
plt.ylabel('Magnitud (dB)', fontsize=12)
plt.legend(fontsize=10)
plt.ylim(-50, 5)
plt.savefig('magnitude_responses.png', dpi=300)
plt.close()

# (c) Determinar las frecuencias donde la atenuación es 20 dB, 30 dB y 40 dB
attenuations_db = [-20, -30, -40]  # Niveles de atenuación en dB
frequencies_at_attenuation = []

for att_db in attenuations_db:
    # Encontrar la frecuencia donde log_magnitude_db ≈ att_db
    freq_idx = np.argmin(np.abs(log_magnitude_db - att_db))
    freq_at_att = frequencies[freq_idx]
    frequencies_at_attenuation.append(freq_at_att)
    print(f"Frecuencia para atenuación de {abs(att_db)} dB: {freq_at_att:.2f} Hz")

# Calcular magnitudes correspondientes
magnitudes_at_att = 10 ** (np.array(attenuations_db) / 20)

# Preparar la figura para la comparativa de atenuación
plt.figure(figsize=(12, 6))

# Gráfico de log-magnitud con frecuencias de atenuación
plt.subplot(1, 2, 1)
plt.semilogx(frequencies, log_magnitude_db, 'b-', label='Log-Magnitud |H(jω)| [dB]', linewidth=2)
plt.axvline(fc, color='r', linestyle='--', label=f'fc = {fc} Hz (-3 dB)')
for freq, att in zip(frequencies_at_attenuation, attenuations_db):
    plt.axvline(freq, color='g', linestyle='-', linewidth=2, label=f'{abs(att)} dB @ {freq:.2f} Hz')
plt.grid(True, which='both', linestyle=':', linewidth=0.5)
plt.title('Respuesta de Log-Magnitud con Frecuencias de Atenuación', fontsize=14, pad=10)
plt.xlabel('Frecuencia (Hz)', fontsize=12)
plt.ylabel('Magnitud (dB)', fontsize=12)
plt.legend(fontsize=10)
plt.ylim(-50, 5)

# Gráfico de magnitud con frecuencias de atenuación
plt.subplot(1, 2, 2)
plt.plot(frequencies, magnitude, 'b-', label='Magnitud |H(jω)|', linewidth=2)
plt.axvline(fc, color='r', linestyle='--', label=f'fc = {fc} Hz (-3 dB)')
for freq, mag in zip(frequencies_at_attenuation, magnitudes_at_att):
    plt.axvline(freq, color='g', linestyle='-', linewidth=2, label=f'Magnitud {mag:.3f} @ {freq:.2f} Hz')
plt.grid(True, which='both', linestyle=':', linewidth=0.5)
plt.title('Respuesta de Magnitud con Frecuencias de Atenuación', fontsize=14, pad=10)
plt.xlabel('Frecuencia (Hz)', fontsize=12)
plt.ylabel('Magnitud', fontsize=12)
plt.legend(fontsize=10)
plt.ylim(0, 1.2)
plt.savefig('attenuation_frequencies.png', dpi=300)
plt.close()