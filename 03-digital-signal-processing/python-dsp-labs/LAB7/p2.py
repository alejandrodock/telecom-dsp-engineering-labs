# instalacion windows: pip install numpy scipy matplotlib seaborn
# instalacion linux: pip3 install numpy scipy matplotlib seaborn

import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal
import seaborn as sns

# Configuración de estilo para las gráficas
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12

# Función para graficar la respuesta en frecuencia y la respuesta al impulso
def plot_filter_response(h, N, title, filter_type):
    # Calcular la respuesta en frecuencia
    w, H = signal.freqz(h, worN=512)
    omega = w / np.pi  # Normalizar la frecuencia a [0, 1]
    H_mag = 20 * np.log10(np.abs(H))  # Magnitud en dB
    H_phase = np.unwrap(np.angle(H))  # Fase en radianes

    # Crear figura con subgráficas
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 12))

    # Respuesta al impulso
    n = np.arange(N)
    ax1.stem(n, h, basefmt=" ")  # Eliminamos use_line_collection
    ax1.set_title(f'Respuesta al Impulso - {title}')
    ax1.set_xlabel('n')
    ax1.set_ylabel('h[n]')
    ax1.grid(True)

    # Magnitud
    ax2.plot(omega, H_mag, color='blue')
    ax2.set_title(f'Respuesta en Magnitud - {title}')
    ax2.set_xlabel(r'$\omega/\pi$')
    ax2.set_ylabel(r'$|H(e^{j\omega})|$ (dB)')
    ax2.grid(True)
    ax2.set_ylim([-100, 5])

    # Fase
    ax3.plot(omega, H_phase, color='green')
    ax3.set_title(f'Respuesta en Fase - {title}')
    ax3.set_xlabel(r'$\omega/\pi$')
    ax3.set_ylabel(r'$\phi(e^{j\omega})$ (radianes)')
    ax3.grid(True)

    plt.tight_layout()
    plt.savefig(f'{filter_type}_response.png', dpi=300)
    plt.show()

# Type-I FIR filter
f1 = [0, 0.5, 0.5, 1.0]  # Frecuencias normalizadas (w/pi)
m1 = [1, 1, 0, 0]        # Magnitudes deseadas
N1 = 51                   # Número de coeficientes (impar)
h1 = signal.firwin2(N1, f1, m1, antisymmetric=False)
plot_filter_response(h1, N1, 'Type-I FIR Filter', 'Type_I')

# Type-II FIR filter
f2 = [0, 0.6, 0.6, 1.0]
m2 = [1, 1, 0, 0]
N2 = 50
h2 = signal.firwin2(N2, f2, m2, antisymmetric=False)
plot_filter_response(h2, N2, 'Type-II FIR Filter', 'Type_II')

# Type-III FIR filter
f3 = [0, 0.2, 0.4, 0.6, 0.8, 1.0]
m3 = [0, 0, 1, 1, 0, 0]
N3 = 101
h3 = signal.firwin2(N3, f3, m3, antisymmetric=True)
plot_filter_response(h3, N3, 'Type-III FIR Filter', 'Type_III')

# Type-IV FIR filter
f4 = [0, 0.6, 0.6, 1.0]
m4 = [0, 0, 1, 1]
N4 = 150
h4 = signal.firwin2(N4, f4, m4, antisymmetric=True)
plot_filter_response(h4, N4, 'Type-IV FIR Filter', 'Type_IV')