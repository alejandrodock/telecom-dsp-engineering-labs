import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Configuración general de las gráficas
fig, axs = plt.subplots(2, 4, figsize=(16, 8))

# Frecuencias normalizadas para las gráficas de respuesta en frecuencia
f = np.linspace(0, 0.5, 1000)

# --- Filtro a) Backward Difference (Diferenciador 1-z⁻¹) ---

# 1. Respuesta al Impulso
b_a = [1, -1]  # Numerador: 1 - z⁻¹
a_a = [1]      # Denominador: 1
impulse = np.zeros(20)
impulse[0] = 1
h_a = signal.lfilter(b_a, a_a, impulse)
axs[0, 0].stem(range(20), h_a, linefmt='r-', markerfmt='ro', basefmt='k-')
axs[0, 0].set_title('Diferenciador (1-z⁻¹), Resp. al Impulso')
axs[0, 0].set_xlabel('n')
axs[0, 0].set_ylabel('h[n]')
axs[0, 0].set_ylim(-1, 1)
axs[0, 0].grid(True)

# 2. Respuesta en Magnitud y Fase
w, H_a = signal.freqz(b_a, a_a, worN=f, fs=1)
axs[0, 1].plot(f, np.abs(H_a), 'b-', label='Respuesta en Magnitud')
axs[0, 1].set_ylabel('MAGNITUD', color='b')
axs[0, 1].set_ylim(0, 3)
axs[0, 1].tick_params(axis='y', labelcolor='b')
axs[0, 1].set_xlabel('Frecuencia Normalizada')
axs[0, 1].set_title('Respuesta en Magnitud y Fase')
axs[0, 1].grid(True)

axs_phase_a = axs[0, 1].twinx()
axs_phase_a.plot(f, np.angle(H_a), 'r-', label='Fase en radianes')
axs_phase_a.set_ylabel('FASE en radianes', color='r')
axs_phase_a.set_ylim(-1.5, 1.5)
axs_phase_a.tick_params(axis='y', labelcolor='r')

# 3. Diagrama de Polos y Ceros con grid circular
z, p, k = signal.tf2zpk(b_a, a_a)
# Asegurarse de que el polo en el origen esté presente
if len(p) == 0 or not np.any(np.abs(p) < 1e-10):  # Si no hay polo en el origen
    p = np.append(p, 0)

# Dibujar el fondo circular
theta = np.linspace(0, 2 * np.pi, 100)
for r in [0.5, 1.0]:  # Círculos concéntricos
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    axs[0, 2].plot(x, y, 'k--', linewidth=0.5)
for angle in np.linspace(0, 2 * np.pi, 8, endpoint=False):  # Líneas radiales
    x = [0, np.cos(angle)]
    y = [0, np.sin(angle)]
    axs[0, 2].plot(x, y, 'k--', linewidth=0.5)

# Dibujar polos y ceros
axs[0, 2].scatter(np.real(z), np.imag(z), marker='o', color='b', label='Ceros')
axs[0, 2].scatter(np.real(p), np.imag(p), marker='x', color='k', label='Polos')
axs[0, 2].set_xlim(-1.5, 1.5)
axs[0, 2].set_ylim(-1.5, 1.5)
axs[0, 2].set_xlabel('Re(z)')
axs[0, 2].set_ylabel('Im(z)')
axs[0, 2].set_title('Diagrama de Polos y Ceros')
axs[0, 2].set_aspect('equal')
axs[0, 2].grid(False)

# 4. Retardo de Grupo y Fase
_, group_delay_a = signal.group_delay((b_a, a_a), w=f, fs=1)
axs[0, 3].plot(f, group_delay_a, 'b-', label='Retardo de Grupo (muestras)')
axs[0, 3].set_ylabel('MUESTRAS', color='b')
axs[0, 3].set_ylim(0.4, 0.6)
axs[0, 3].tick_params(axis='y', labelcolor='b')
axs[0, 3].set_xlabel('Frecuencia Normalizada')
axs[0, 3].set_title('Retardo de Grupo y Fase')
axs[0, 3].grid(True)

axs_phase_delay_a = axs[0, 3].twinx()
phase_delay_a = -np.angle(H_a) / (2 * np.pi * f)
axs_phase_delay_a.plot(f, phase_delay_a, 'r-', label='Retardo de Fase (muestras)')
axs_phase_delay_a.set_ylabel('MUESTRAS', color='r')
axs_phase_delay_a.set_ylim(-300, 0)
axs_phase_delay_a.tick_params(axis='y', labelcolor='r')

# --- Filtro b) Trapezoidal Method (Corregido a (1-z⁻¹)/(1+z⁻¹)) ---

# 1. Respuesta al Impulso
b_b = [1, -1]  # Numerador: 1 - z⁻¹ (corregido para que el cero esté en z=1)
a_b = [1, 1]   # Denominador: 1 + z⁻¹
impulse = np.zeros(20)
impulse[0] = 1
h_b = signal.lfilter(b_b, a_b, impulse)
axs[1, 0].stem(range(20), h_b, linefmt='r-', markerfmt='ro', basefmt='k-')
axs[1, 0].set_title('Diferenciador (1-z⁻¹)/(1+z⁻¹), Resp. al Impulso')
axs[1, 0].set_xlabel('n')
axs[1, 0].set_ylabel('h[n]')
axs[1, 0].set_ylim(-4, 4)
axs[1, 0].grid(True)

# 2. Respuesta en Magnitud y Fase
w, H_b = signal.freqz(b_b, a_b, worN=f, fs=1)
axs[1, 1].plot(f, np.abs(H_b), 'b-', label='Respuesta en Magnitud')
axs[1, 1].set_ylabel('MAGNITUD', color='b')
axs[1, 1].set_ylim(0, 3)
axs[1, 1].tick_params(axis='y', labelcolor='b')
axs[1, 1].set_xlabel('Frecuencia Normalizada')
axs[1, 1].set_title('Respuesta en Magnitud y Fase')
axs[1, 1].grid(True)

axs_phase_b = axs[1, 1].twinx()
axs_phase_b.plot(f, np.angle(H_b), 'r-', label='Fase en radianes')
axs_phase_b.set_ylabel('FASE en radianes', color='r')
axs_phase_b.set_ylim(-1, 0)
axs_phase_b.tick_params(axis='y', labelcolor='r')

# 3. Diagrama de Polos y Ceros con grid circular
z, p, k = signal.tf2zpk(b_b, a_b)

# Dibujar el fondo circular
for r in [0.5, 1.0]:  # Círculos concéntricos
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    axs[1, 2].plot(x, y, 'k--', linewidth=0.5)
for angle in np.linspace(0, 2 * np.pi, 8, endpoint=False):  # Líneas radiales
    x = [0, np.cos(angle)]
    y = [0, np.sin(angle)]
    axs[1, 2].plot(x, y, 'k--', linewidth=0.5)

# Dibujar polos y ceros
axs[1, 2].scatter(np.real(z), np.imag(z), marker='o', color='b', label='Ceros')
axs[1, 2].scatter(np.real(p), np.imag(p), marker='x', color='k', label='Polos')
axs[1, 2].set_xlim(-1.5, 1.5)
axs[1, 2].set_ylim(-1.5, 1.5)
axs[1, 2].set_xlabel('Re(z)')
axs[1, 2].set_ylabel('Im(z)')
axs[1, 2].set_title('Diagrama de Polos y Ceros')
axs[1, 2].set_aspect('equal')
axs[1, 2].grid(False)

# 4. Retardo de Grupo y Fase
_, group_delay_b = signal.group_delay((b_b, a_b), w=f, fs=1)
axs[1, 3].plot(f, group_delay_b, 'b-', label='Retardo de Grupo (muestras)')
axs[1, 3].set_ylabel('MUESTRAS', color='b')
axs[1, 3].set_ylim(-0.1, 0.1)
axs[1, 3].tick_params(axis='y', labelcolor='b')
axs[1, 3].set_xlabel('Frecuencia Normalizada')
axs[1, 3].set_title('Retardo de Grupo y Fase')
axs[1, 3].grid(True)

axs_phase_delay_b = axs[1, 3].twinx()
phase_delay_b = -np.angle(H_b) / (2 * np.pi * f)
axs_phase_delay_b.plot(f, phase_delay_b, 'r-', label='Retardo de Fase (muestras)')
axs_phase_delay_b.set_ylabel('MUESTRAS', color='r')
axs_phase_delay_b.set_ylim(-150, 0)
axs_phase_delay_b.tick_params(axis='y', labelcolor='r')

# Ajustar el layout y mostrar
plt.tight_layout()
plt.show()