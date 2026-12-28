import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Parámetros del filtro
N = 31  # Longitud del filtro
M = (N - 1) // 2  # Retraso (índice central)
n = np.arange(-M, M + 1)  # Índices de -15 a 15 (N = 31)
wc = np.pi / 4  # Frecuencia de corte (π/4)

# Respuesta al impulso ideal h_d[n]
hd = np.zeros(N)
for i in range(N):
    if i == M:
        hd[i] = wc / np.pi  # Caso especial para n = M
    else:
        hd[i] = np.sin(wc * (i - M)) / (np.pi * (i - M))

# Definir las ventanas
ventanas = {
    'Rectangular': np.ones(N),
    'Bartlett': 1 - 2 * np.abs(n) / (N - 1),
    'Hamming': 0.54 + 0.46 * np.cos(2 * np.pi * n / (N - 1)),
    'Hanning': 0.5 + 0.5 * np.cos(2 * np.pi * n / (N - 1)),
    'Blackman': 0.42 + 0.5 * np.cos(2 * np.pi * n / (N - 1)) + 0.08 * np.cos(4 * np.pi * n / (N - 1))
}

# Crear figuras para cada ventana
for nombre_ventana, w in ventanas.items():
    # Calcular el filtro final h[n] = h_d[n] * w[n]
    h = hd * w

    # Calcular la respuesta en frecuencia
    w_freq, H = signal.freqz(h, worN=512, whole=False)
    freq = w_freq / np.pi  # Normalizar la frecuencia a [0, 1] (ω/π)
    mag = 20 * np.log10(np.abs(H))  # Magnitud en dB

    # Crear la figura con dos subgráficos
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Gráfico de la ventana en el dominio del tiempo
    ax1.stem(n, w, basefmt=" ")
    ax1.set_title(f'Ventana {nombre_ventana}')
    ax1.set_xlabel('n')
    ax1.set_ylabel('w[n]')
    ax1.grid(True)

    # Gráfico de la respuesta en magnitud
    ax2.plot(freq, mag)
    ax2.set_title(f'Respuesta en magnitud (Ventana {nombre_ventana})')
    ax2.set_xlabel('Frecuencia normalizada (ω/π)')
    ax2.set_ylabel('Magnitud (dB)')
    ax2.set_ylim(-100, 5)  # Límite en dB para mejor visualización
    ax2.axvline(x=0.25, color='r', linestyle='--', label='ω = π/4')  # Línea en la frecuencia de corte
    ax2.grid(True)
    ax2.legend()

    # Ajustar el diseño
    plt.tight_layout()
    plt.show()