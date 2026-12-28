import numpy as np
import matplotlib.pyplot as plt

# Señal de entrada (Input)

n_input = np.arange(0, 450)        # Muestras de 0 a 449
w0 = 0.6                           # Frecuencia angular (rad/muestra)

# Envolvente con dos pulsos gaussianos
envelope_input = (
    np.exp(-0.001 * (n_input - 75)**2) +
    np.exp(-0.002 * (n_input - 175)**2)
)

# Señal de entrada
x = 0.2 * envelope_input * np.cos(w0 * n_input)  # Amplitud máxima 0.2

# Señal de salida (Output)


n_output = np.arange(0, 400)
fc = 0.1                            # Frecuencia normalizada
mu = 120                            # Centro de la gaussiana
sigma = 30                          # Desviación estándar

# Envolvente gaussiana
envelope_output = np.exp(-0.5 * ((n_output - mu) / sigma) ** 2)
y_raw = envelope_output * np.sin(2 * np.pi * fc * n_output)

# Escalar la señal de salida a amplitud máxima 0.1
y = y_raw * (0.1 / np.max(np.abs(y_raw)))
fig, axs = plt.subplots(2, 1, figsize=(12, 6), sharex=False)
# Gráfica 1: Input
axs[0].plot(n_input, x, color='#1f77b4', linewidth=1.5)
axs[0].set_title('Input signal', fontsize=12, pad=10)
axs[0].set_ylabel('Amplitude', fontsize=10)
axs[0].set_xlim(0, 400)
axs[0].set_ylim(-0.22, 0.22)
axs[0].set_yticks([-0.2, -0.1, 0, 0.1, 0.2])
axs[0].tick_params(axis='both', labelsize=8)
axs[0].grid(True, linestyle='--', linewidth=0.5, alpha=0.7)

# Gráfica 2: Output
axs[1].plot(n_output, y, color='tab:orange', linewidth=1.5)
axs[1].set_title('Output signal', fontsize=12, pad=10)
axs[1].set_xlabel('Sample number (n)', fontsize=10)
axs[1].set_ylabel('$y[n]$', fontsize=10)
axs[1].set_xlim(0, 400)
axs[1].set_ylim(-0.2, 0.2)
axs[1].set_yticks(np.linspace(-0.2, 0.2, 5))
axs[1].set_xticks(np.arange(0, 401, 50))
axs[1].tick_params(axis='both', labelsize=8)
axs[1].grid(True, linestyle='--', linewidth=0.5, alpha=0.7)

plt.tight_layout()
plt.show()
