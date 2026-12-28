import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, freqz

# Parámetros del filtro
fs = 1000  # Frecuencia de muestreo (Hz)
fpass1 = 100  # Frecuencia de corte inferior (Hz)
fpass2 = 200  # Frecuencia de corte superior (Hz)
order = 30  # Orden del filtro (longitud de la respuesta al impulso)

# Normalizar las frecuencias de corte respecto a la frecuencia de Nyquist (fs/2)
nyq = fs / 2
wp = [fpass1 / nyq, fpass2 / nyq]

# Diseñar el filtro pasabanda usando la ventana Hamming
taps = firwin(order + 1, wp, pass_zero=False, window='hamming')

# Calcular la respuesta en frecuencia del filtro
w, h = freqz(taps, worN=8000)
magnitude_db = 20 * np.log10(abs(h))  # Respuesta en magnitud en dB
phase_rad = np.angle(h)  # Respuesta en fase en radianes

# Calcular el retraso de grupo
group_delay = -np.diff(np.unwrap(phase_rad)) / np.diff(w)

# Calcular los ceros del filtro (los polos son siempre [0] para filtros FIR)
zeros = np.roots(taps)  # Ceros del filtro
poles = np.zeros(len(zeros))  # Polos siempre en [0] para filtros FIR

# Filtrar ceros que estén fuera del círculo unitario
zeros = zeros[np.abs(zeros) <= 1.01]  # Tolerancia pequeña para errores numéricos

# Función para graficar el diagrama de polos y ceros
def plot_zplane(zeros, poles):
    # Configurar el gráfico polar
    ax = plt.gca()
    ax.set_aspect('equal')
    ax.grid(True, which='both', linestyle='--', color='gray', linewidth=0.5)
    
    # Dibujar círculos concéntricos
    for r in np.linspace(0.2, 1, 5):
        circle = plt.Circle((0, 0), r, fill=False, edgecolor='gray', linestyle='--', linewidth=0.5)
        ax.add_artist(circle)
    
    # Dibujar líneas radiales
    theta = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    for angle in theta:
        x = np.cos(angle)
        y = np.sin(angle)
        plt.plot([0, x], [0, y], 'k--', linewidth=0.5)
    
    # Graficar ceros y polos
    plt.scatter(zeros.real, zeros.imag, marker='o', facecolors='none', edgecolors='b', label='Ceros')
    plt.scatter(poles.real, poles.imag, marker='x', color='r', label='Polos')
    
    # Etiquetas y leyenda
    plt.axvline(0, color='gray', linewidth=0.8)
    plt.axhline(0, color='gray', linewidth=0.8)
    plt.legend()
    plt.xlabel('Parte Real ($z$)')
    plt.ylabel('Parte Imaginaria ($z$)')
    plt.title(r'Diagrama de Polos y Ceros: $H(z) = \sum_{n=0}^{M-1} h[n] z^{-n}$')

# Graficar los resultados en un formato de 2x2
plt.figure(figsize=(12, 10))
plt.suptitle("Análisis Completo del Filtro Pasabanda", fontsize=16, fontweight='bold')  # Título general

# Subplot 1: Respuesta al impulso
plt.subplot(2, 2, 1)
plt.stem(range(len(taps)), taps, linefmt='g-', markerfmt='go', basefmt='k-')  # Verde para la respuesta al impulso
plt.title(r'Respuesta al Impulso $h[n]$: $h[n] = \frac{\sin(\omega_2 n) - \sin(\omega_1 n)}{\pi n} \cdot w[n]$')
plt.xlabel('Muestra ($n$)')
plt.ylabel('Amplitud')
plt.grid(True)

# Subplot 2: Respuesta en magnitud y fase
plt.subplot(2, 2, 2)
plt.plot(w / np.pi * nyq, magnitude_db, 'b-', label='Magnitud en dB')  # Azul para magnitud
plt.plot(w / np.pi * nyq, phase_rad, 'm--', label='Fase en radianes')  # Morado para fase
plt.title(r'Respuesta en Frecuencia: $H(e^{j\omega}) = \sum_{n=0}^{M-1} h[n] e^{-j\omega n}$')
plt.xlabel('Frecuencia Normalizada (Hz)')
plt.ylabel('Magnitud [dB] / Fase [rad]')
plt.legend()
plt.grid(True)

# Subplot 3: Diagrama de polos-ceros
plt.subplot(2, 2, 3)
plot_zplane(zeros, poles)

# Subplot 4: Retraso de grupo y fase
plt.subplot(2, 2, 4)
plt.plot(w[:-1] / np.pi * nyq, group_delay, 'c-', label='Retraso de Grupo (muestras)')  # Cyan para retraso de grupo
plt.plot(w[1:] / np.pi * nyq, np.unwrap(phase_rad[1:]) / w[1:], 'y--', label='Retraso de Fase (muestras)')  # Amarillo para retraso de fase
plt.title(r'Retraso de Grupo y Fase: $\tau_g(\omega) = -\frac{d}{d\omega} \angle H(e^{j\omega})$')
plt.xlabel('Frecuencia Normalizada (Hz)')
plt.ylabel('Muestras ($n$)')
plt.legend()
plt.grid(True)

# Ajustar layout
plt.tight_layout(rect=[0, 0, 1, 0.95])  # Deja espacio para el título general

# Mostrar la figura
plt.show()