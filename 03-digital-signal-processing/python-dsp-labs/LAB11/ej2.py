import numpy as np
import scipy.signal as signal
import matplotlib.pyplot as plt

# Especificaciones del filtro
fp = 10000  # Frecuencia de banda de paso (Hz)
fs = 15000  # Frecuencia de banda de rechazo (Hz)
ap = 1      # Ripple en banda de paso (dB)
as_ = 50    # Atenuación en banda de rechazo (dB)
wp = 2 * np.pi * fp  # Frecuencia angular de banda de paso
ws = 2 * np.pi * fs  # Frecuencia angular de banda de rechazo

# Diseño del filtro elíptico
N, wn = signal.ellipord(wp, ws, ap, as_, analog=True)
b, a = signal.ellip(N, ap, as_, wn, btype='low', analog=True)
w, h = signal.freqs(b, a, worN=np.logspace(np.log10(wp/100), np.log10(ws*10), 1000))

# Respuesta al impulso
t, y = signal.impulse((b, a), T=np.linspace(0, 0.001, 1000))

# Retardo de grupo
phase = np.unwrap(np.angle(h))
group_delay = -np.diff(phase) / np.diff(w)

# Bordes exactos de las bandas
h_mag_db = 20 * np.log10(np.abs(h))
idx_fp = np.where(h_mag_db >= -ap)[0][-1]  # Último índice donde la atenuación es <= Ap
idx_fs = np.where(h_mag_db <= -as_)[0][0]  # Primer índice donde la atenuación es >= As
fp_exact = w[idx_fp] / (2 * np.pi)
fs_exact = w[idx_fs] / (2 * np.pi)

# Polos y ceros
zeros, poles, _ = signal.tf2zpk(b, a)

# Gráficas
plt.figure(figsize=(12, 12))

# Magnitud
plt.subplot(3, 2, 1)
plt.semilogx(w / (2 * np.pi), np.abs(h))
plt.axvline(fp, color='g', linestyle='--', label='Fp')
plt.axvline(fs, color='r', linestyle='--', label='Fs')
plt.title('Respuesta en Magnitud')
plt.xlabel('Frecuencia [Hz]')
plt.ylabel('Magnitud')
plt.grid(True, which="both", ls="--")
plt.legend()

# Log-Magnitud
plt.subplot(3, 2, 2)
plt.semilogx(w / (2 * np.pi), 20 * np.log10(np.abs(h)))
plt.axvline(fp, color='g', linestyle='--')
plt.axvline(fs, color='r', linestyle='--')
plt.axhline(-ap, color='b', linestyle=':', label=f'-{ap} dB')
plt.axhline(-as_, color='m', linestyle=':', label=f'-{as_} dB')
plt.title('Respuesta en Log-Magnitud')
plt.xlabel('Frecuencia [Hz]')
plt.ylabel('Magnitud [dB]')
plt.grid(True, which="both", ls="--")
plt.legend()

# Retardo de grupo
plt.subplot(3, 2, 3)
plt.semilogx(w[:-1] / (2 * np.pi), group_delay * 1000)  # En milisegundos
plt.axvline(fp, color='g', linestyle='--')
plt.axvline(fs, color='r', linestyle='--')
plt.title('Retardo de Grupo')
plt.xlabel('Frecuencia [Hz]')
plt.ylabel('Retardo [ms]')
plt.grid(True, which="both", ls="--")

# Respuesta al impulso
plt.subplot(3, 2, 4)
plt.plot(t * 1000, y)
plt.title('Respuesta al Impulso')
plt.xlabel('Tiempo [ms]')
plt.ylabel('Amplitud')
plt.grid(True)

# Diagrama de polos y ceros
plt.subplot(3, 2, 5)
plt.scatter(np.real(zeros), np.imag(zeros), marker='o', color='b', label='Ceros')
plt.scatter(np.real(poles), np.imag(poles), marker='x', color='r', label='Polos')
plt.axhline(0, color='k', linestyle='-', alpha=0.3)
plt.axvline(0, color='k', linestyle='-', alpha=0.3)
plt.title('Diagrama de Polos y Ceros')
plt.xlabel('Parte Real')
plt.ylabel('Parte Imaginaria')
plt.grid(True)
plt.legend()

plt.tight_layout()

# Guardar la figura
plt.savefig('elliptic_filter_plots.png')