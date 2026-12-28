import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal
import seaborn as sns

# Configuración de estilo para las gráficas
sns.set(style="whitegrid")
plt.rcParams['font.size'] = 12

# Función para graficar la respuesta en frecuencia y la respuesta al impulso
def plot_filter_response(h, N, title, fs):
    # Calcular la respuesta en frecuencia
    w, H = signal.freqz(h, worN=512)
    freq = w * fs / (2 * np.pi)  # Convertir de radianes a Hz
    H_mag = 20 * np.log10(np.abs(H))  # Magnitud en dB

    # Crear figura con subgráficas
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

    # Respuesta al impulso
    n = np.arange(N)
    ax1.stem(n, h, basefmt=" ")
    ax1.set_title(f'Respuesta al Impulso - {title}')
    ax1.set_xlabel('n')
    ax1.set_ylabel('h[n]')
    ax1.grid(True)

    # Magnitud
    ax2.plot(freq, H_mag, color='blue')
    ax2.set_title(f'Respuesta en Magnitud - {title}')
    ax2.set_xlabel('Frecuencia (Hz)')
    ax2.set_ylabel('Ganancia (dB)')
    ax2.grid(True)
    ax2.set_ylim([-120, 5])

    plt.tight_layout()
    plt.show()

# Especificaciones comunes
fs = 1000  # Frecuencia de muestreo (Hz)
N = 125    # Número de coeficientes
trans_width = 25  # Ancho de la banda de transición (Hz)

# Lowpass filter design
fc_lp = 100  # Frecuencia de corte (Hz)
h_lp = signal.remez(N, [0, fc_lp, fc_lp + trans_width, fs/2], [1, 0], fs=fs)  # Cambiado Hz por fs
plot_filter_response(h_lp, N, 'Lowpass Filter (LPF)', fs)

# Highpass filter design
fc_hp = 200  # Frecuencia de corte (Hz)
h_hp = signal.remez(N, [0, fc_hp - trans_width, fc_hp, fs/2], [0, 1], fs=fs)  # Cambiado Hz por fs
plot_filter_response(h_hp, N, 'Highpass Filter (HPF)', fs)

# Bandpass filter design
band = [100, 200]  # Frecuencias de corte (Hz)
edges = [0, band[0] - trans_width, band[0], band[1], band[1] + trans_width, fs/2]
h_bpf = signal.remez(N, edges, [0, 1, 0], fs=fs)  # Cambiado Hz por fs
plot_filter_response(h_bpf, N, 'Bandpass Filter (BPF)', fs)

# Bandreject filter design
h_brf = signal.remez(N, edges, [1, 0, 1], fs=fs)  # Cambiado Hz por fs
plot_filter_response(h_brf, N, 'Bandreject Filter (BRF)', fs)