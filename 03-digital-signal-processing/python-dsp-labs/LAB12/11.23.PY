import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import cheby1, cheb1ord, freqz, group_delay, dimpulse

# === Parámetros de diseño ===
fs = 2
wp = [0.3 * np.pi, 0.5 * np.pi]   # Banda de paso
ws = [0.25 * np.pi, 0.6 * np.pi]  # Banda de rechazo
rp = 0.5  # Rizado en banda de paso (dB)
rs = 50   # Atenuación en banda de rechazo (dB)

# Normalización
wp_n = [w / np.pi for w in wp]
ws_n = [w / np.pi for w in ws]

# Diseño del filtro Chebyshev tipo 1
n, wn = cheb1ord(wp_n, ws_n, rp, rs)
b, a = cheby1(n, rp, wn, btype='bandpass')

# === Cálculo de respuestas ===
w, h = freqz(b, a, worN=2048)
freq = w / np.pi
db = 20 * np.log10(np.maximum(np.abs(h), 1e-8))

# Retardo de grupo
w_gd, gd = group_delay((b, a))
freq_gd = w_gd / np.pi

# Respuesta al impulso
t, imp = dimpulse((b, a, 1), n=100)
imp = np.array(imp[0]).flatten()
imp_max, imp_min = np.max(imp), np.min(imp)

# === Estilo gráfico ===
plt.figure(figsize=(14, 10))
plt.suptitle("Diseño de filtro Chebyshev Tipo 1 pasa-banda", fontsize=16, fontweight='bold')

# Líneas verticales de referencia
vlines = {
    'Borde stop': {'pos': [ws[0]/np.pi, ws[1]/np.pi], 'color': 'red'},
    'Borde paso': {'pos': [wp[0]/np.pi, wp[1]/np.pi], 'color': 'blue'},
    'Frecuencia corte': {'pos': wn, 'color': 'green'}
}

# 1. Respuesta en magnitud
plt.subplot(2, 2, 1)
plt.plot(freq, np.abs(h), color='darkblue')
plt.title("Respuesta en magnitud", fontweight='bold')
plt.xlabel(r'$\omega/\pi$')
plt.ylabel('Magnitud')
plt.grid(True)
for label, info in vlines.items():
    for p in info['pos']:
        plt.axvline(p, color=info['color'], linestyle='--', linewidth=1.5, label=f"{label}: {p:.2f}π")
plt.legend(loc='lower right')

# 2. Magnitud en dB
plt.subplot(2, 2, 2)
plt.plot(freq, db, color='darkred')
plt.title("Respuesta en magnitud (dB)", fontweight='bold')
plt.xlabel(r'$\omega/\pi$')
plt.ylabel('Decibeles (dB)')
plt.ylim(-80, 5)
plt.grid(True)
for label, info in vlines.items():
    for p in info['pos']:
        plt.axvline(p, color=info['color'], linestyle='--', linewidth=1.5, label=f"{label}: {p:.2f}π")
plt.legend(loc='lower right')

# 3. Retardo de grupo
plt.subplot(2, 2, 3)
plt.plot(freq_gd, gd, color='darkgreen')
plt.title("Respuesta de retardo de grupo", fontweight='bold')
plt.xlabel(r'$\omega/\pi$')
plt.ylabel('Muestras')
plt.ylim(0, 80)
plt.grid(True)
for label, info in vlines.items():
    for p in info['pos']:
        plt.axvline(p, color=info['color'], linestyle='--', linewidth=1.5, label=f"{label}: {p:.2f}π")
plt.legend(loc='upper right')

# 4. Respuesta al impulso
plt.subplot(2, 2, 4)
plt.stem(t, imp, linefmt='orange', markerfmt='o', basefmt='k')
plt.axhline(imp_max, color='blue', linestyle='--', linewidth=1.5, label=f"Max. amplitud")
plt.axhline(imp_min, color='red', linestyle='--', linewidth=1.5, label=f"Min. amplitud")
plt.title("Respuesta al impulso", fontweight='bold')
plt.xlabel('n (muestras)')
plt.ylabel('Amplitud')
plt.xlim(0, 50)
plt.grid(True)
plt.legend(loc='upper right')

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()

