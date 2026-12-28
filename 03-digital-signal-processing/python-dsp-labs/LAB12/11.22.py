import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, buttord, freqz, group_delay, dimpulse

# Parámetros dados (normalizados a pi)
omegap = 0.7  # borde de banda pasante (0.7 * pi)
omegas = 0.5  # borde de banda de stop (0.5 * pi)
Ap = 1        # atenuación en la banda pasante (dB)
As = 40       # atenuación en la banda de stop (dB)

# Diseño del filtro Butterworth usando buttord para obtener orden y frecuencia de corte
N, omegac = buttord(omegap, omegas, Ap, As, analog=False)
print(f"Orden del filtro: {N}")
print(f"Frecuencia de corte (normalizada a pi): {omegac:.4f}")

# Diseño del filtro pasa-altos
b, a = butter(N, omegac, btype='high', analog=False)

# Respuesta en frecuencia
w, h = freqz(b, a, worN=8000)

# Retardo de grupo
w_gd, gd = group_delay((b, a), w=w)

# Respuesta al impulso
t, imp = dimpulse((b, a, 1), n=50)
imp = np.squeeze(imp)

# Colores profesionales
colors = {
    'magnitud': '#003f5c',         # azul oscuro
    'log_magnitud': '#7a0019',     # rojo oscuro
    'retardo_grupo': '#2f4b26',    # verde oscuro
    'impulso': '#d36e00',          # naranja
    'linea_omegas': '#e41a1c',     # rojo vivo
    'linea_omegap': '#377eb8',     # azul intenso
    'linea_omegac': '#4daf4a'      # verde fuerte
}
grosor_linea = 3
tamano_marcador = 8
estilo_linea_v = {'linestyle':'--', 'linewidth':2}

# Función para colocar leyendas en esquina superior izquierda
def leyendas_esquina_izquierda(ax, textos, colores):
    x_pos = 0.05
    y_pos = 0.95
    espacio = 0.07
    for i, (texto, color) in enumerate(zip(textos, colores)):
        ax.text(x_pos, y_pos - i*espacio, texto, color=color,
                fontsize=12, fontweight='bold', ha='left', va='top',
                transform=ax.transAxes,
                bbox=dict(facecolor='white', edgecolor=color, boxstyle='round,pad=0.3'))

# Función para colocar leyendas en esquina inferior derecha
def leyendas_esquina_inferior_derecha(ax, textos, colores):
    x_pos = 0.95
    y_pos = 0.05
    espacio = 0.07
    for i, (texto, color) in enumerate(zip(textos, colores)):
        ax.text(x_pos, y_pos + i*espacio, texto, color=color,
                fontsize=12, fontweight='bold', ha='right', va='bottom',
                transform=ax.transAxes,
                bbox=dict(facecolor='white', edgecolor=color, boxstyle='round,pad=0.3'))

# Crear figura y ejes
fig, axs = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle(f'Diseño de filtro Butterworth pasa-altos (Orden {N})', fontsize=20, weight='bold')

# --- Respuesta en magnitud ---
axs[0,0].plot(w/np.pi, np.abs(h), color=colors['magnitud'], lw=grosor_linea)
axs[0,0].axvline(omegas, color=colors['linea_omegas'], **estilo_linea_v)
axs[0,0].axvline(omegap, color=colors['linea_omegap'], **estilo_linea_v)
axs[0,0].axvline(omegac, color=colors['linea_omegac'], **estilo_linea_v)
axs[0,0].set_title('Respuesta en magnitud', fontsize=16, weight='bold')
axs[0,0].set_ylabel('Magnitud', fontsize=14)
axs[0,0].set_xlabel(r'$\omega / \pi$', fontsize=14)
axs[0,0].grid(True, linestyle='--', alpha=0.6)
axs[0,0].set_ylim([0, 1.1])
leyendas_esquina_izquierda(
    axs[0,0],
    [f'Borde stop: {omegas:.2f}π', f'Borde paso: {omegap:.2f}π', f'Frecuencia corte: {omegac:.2f}π'],
    [colors['linea_omegas'], colors['linea_omegap'], colors['linea_omegac']]
)

# --- Respuesta en magnitud (dB) ---
axs[0,1].plot(w/np.pi, 20 * np.log10(np.abs(h)), color=colors['log_magnitud'], lw=grosor_linea)
axs[0,1].axvline(omegas, color=colors['linea_omegas'], **estilo_linea_v)
axs[0,1].axvline(omegap, color=colors['linea_omegap'], **estilo_linea_v)
axs[0,1].axvline(omegac, color=colors['linea_omegac'], **estilo_linea_v)
axs[0,1].set_title('Respuesta en magnitud (dB)', fontsize=16, weight='bold')
axs[0,1].set_ylabel('Decibeles (dB)', fontsize=14)
axs[0,1].set_xlabel(r'$\omega / \pi$', fontsize=14)
axs[0,1].grid(True, linestyle='--', alpha=0.6)
axs[0,1].set_ylim([-80, 5])
axs[0,1].set_yticks(np.arange(-80, 6, 20))
leyendas_esquina_izquierda(
    axs[0,1],
    [f'Borde stop: {omegas:.2f}π', f'Borde paso: {omegap:.2f}π', f'Frecuencia corte: {omegac:.2f}π'],
    [colors['linea_omegas'], colors['linea_omegap'], colors['linea_omegac']]
)

# --- Respuesta de retardo de grupo ---
axs[1,0].plot(w_gd/np.pi, gd, color=colors['retardo_grupo'], lw=grosor_linea)
axs[1,0].axvline(omegas, color=colors['linea_omegas'], **estilo_linea_v)
axs[1,0].axvline(omegap, color=colors['linea_omegap'], **estilo_linea_v)
axs[1,0].axvline(omegac, color=colors['linea_omegac'], **estilo_linea_v)
axs[1,0].set_title('Respuesta de retardo de grupo', fontsize=16, weight='bold')
axs[1,0].set_ylabel('Muestras', fontsize=14)
axs[1,0].set_xlabel(r'$\omega / \pi$', fontsize=14)
axs[1,0].grid(True, linestyle='--', alpha=0.6)
axs[1,0].set_ylim([0, np.max(gd)*1.1])
leyendas_esquina_izquierda(
    axs[1,0],
    [f'Borde stop: {omegas:.2f}π', f'Borde paso: {omegap:.2f}π', f'Frecuencia corte: {omegac:.2f}π'],
    [colors['linea_omegas'], colors['linea_omegap'], colors['linea_omegac']]
)

# --- Respuesta al impulso ---
markerline, stemlines, baseline = axs[1,1].stem(t, imp, linefmt='-', markerfmt='o', basefmt='k-')
plt.setp(stemlines, color=colors['impulso'], linewidth=grosor_linea)
plt.setp(markerline, color=colors['impulso'], markersize=tamano_marcador)
axs[1,1].set_title('Respuesta al impulso', fontsize=16, weight='bold')
axs[1,1].set_ylabel('Amplitud', fontsize=14)
axs[1,1].set_xlabel('n (muestras)', fontsize=14)
axs[1,1].grid(True, linestyle='--', alpha=0.6)
axs[1,1].set_xlim([0, 50])
axs[1,1].set_ylim([min(imp)*1.1, max(imp)*1.1])

# Líneas horizontales para máximos y mínimos
axs[1,1].axhline(np.max(imp), color=colors['linea_omegap'], linestyle='--', linewidth=2)
axs[1,1].axhline(np.min(imp), color=colors['linea_omegas'], linestyle='--', linewidth=2)
leyendas_esquina_inferior_derecha(
    axs[1,1],
    ['Máx. amplitud', 'Mín. amplitud'],
    [colors['linea_omegap'], colors['linea_omegas']]
)

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()
