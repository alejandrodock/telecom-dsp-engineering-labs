import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import cheby1

# Función para calcular los polos de Chebyshev manualmente
def chebyshev_poles_manual(N, epsilon=0.5, omega_c=1.0):
    poles = []
    phi = (1/N) * np.arcsinh(1/epsilon)
    for k in range(1, N + 1):
        theta_k = (2*k - 1) * np.pi / (2*N)
        real_part = -omega_c * np.sinh(phi) * np.sin(theta_k)
        imag_part = omega_c * np.cosh(phi) * np.cos(theta_k)
        s_k = real_part + 1j * imag_part
        poles.append(s_k)
    return poles

# Configuración para los gráficos
plt.figure(figsize=(12, 6))

# Gráficos para N = 8
N8 = 8
epsilon = 0.5
omega_c = 1.0

# Calcular polos manualmente
poles_cheby_8 = chebyshev_poles_manual(N8, epsilon, omega_c)
real_cheby_8 = [p.real for p in poles_cheby_8]
imag_cheby_8 = [p.imag for p in poles_cheby_8]

# Calcular los parámetros de la elipse
phi = (1/N8) * np.arcsinh(1/epsilon)
a = np.cosh(phi)  # Semieje mayor (eje imaginario)
b = np.sinh(phi)  # Semieje menor (eje real)
theta = np.linspace(0, 2*np.pi, 100)
ellipse_x = -b * np.cos(theta)  # Eje real (negativo para semiplano izquierdo)
ellipse_y = a * np.sin(theta)   # Eje imaginario

# Subplot para N = 8
plt.subplot(1, 2, 1)
plt.plot(ellipse_x, ellipse_y, 'b-', label='Elipse Chebyshev')
plt.plot(real_cheby_8, imag_cheby_8, 'rx', label='Polos Chebyshev')
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(True)
plt.title(f'Elipse de polos Chebyshev para N = {N8}, ε = {epsilon}')
plt.xlabel('Re(s)')
plt.ylabel('Im(s)')
plt.legend()
plt.axis('equal')

# Gráficos para N = 9
N9 = 9

# Calcular polos manualmente
poles_cheby_9 = chebyshev_poles_manual(N9, epsilon, omega_c)
real_cheby_9 = [p.real for p in poles_cheby_9]
imag_cheby_9 = [p.imag for p in poles_cheby_9]

# Calcular los parámetros de la elipse
phi = (1/N9) * np.arcsinh(1/epsilon)
a = np.cosh(phi)  # Semieje mayor
b = np.sinh(phi)  # Semieje menor
ellipse_x = -b * np.cos(theta)
ellipse_y = a * np.sin(theta)

# Subplot para N = 9
plt.subplot(1, 2, 2)
plt.plot(ellipse_x, ellipse_y, 'b-', label='Elipse Chebyshev')
plt.plot(real_cheby_9, imag_cheby_9, 'rx', label='Polos Chebyshev')
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(True)
plt.title(f'Elipse de polos Chebyshev para N = {N9}, ε = {epsilon}')
plt.xlabel('Re(s)')
plt.ylabel('Im(s)')
plt.legend()
plt.axis('equal')

# Ajustar el layout y mostrar el gráfico
plt.tight_layout()
plt.show()

# Verificación con scipy.signal.cheby1
print("Verificación con scipy.signal.cheby1:")
_, p8, _ = cheby1(N8, 20*np.log10(1 + epsilon), omega_c, 'low', analog=True, output='zpk')
print(f"Polos Chebyshev para N = {N8} (scipy): {p8}")
_, p9, _ = cheby1(N9, 20*np.log10(1 + epsilon), omega_c, 'low', analog=True, output='zpk')
print(f"Polos Chebyshev para N = {N9} (scipy): {p9}")