import numpy as np
import matplotlib.pyplot as plt

# Función para calcular los polos de un filtro Butterworth
def butterworth_poles(N, omega_c=1.0):
    poles = []
    for k in range(1, 2*N + 1):
        theta_k = np.pi / 2 + (2*k - 1) * np.pi / (2*N)
        s_k = omega_c * (np.cos(theta_k) + 1j * np.sin(theta_k))
        poles.append(s_k)
    return poles

# Configuración para los gráficos
plt.figure(figsize=(12, 6))

# Gráficos para N = 8 (orden par)
N8 = 8
poles_8 = butterworth_poles(N8)
real_8 = [p.real for p in poles_8]
imag_8 = [p.imag for p in poles_8]

plt.subplot(1, 2, 1)
theta = np.linspace(0, 2*np.pi, 100)
circle_x = np.cos(theta)
circle_y = np.sin(theta)
plt.plot(circle_x, circle_y, 'b-', label='Círculo unitario')
plt.plot(real_8, imag_8, 'rx', label='Polos')
plt.plot([real_8[i] for i in range(0, 2*N8, 2)], [imag_8[i] for i in range(0, 2*N8, 2)], 'bo', label='Polos estables')
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(True)
plt.title(f'Ubicación de polos para N = {N8}')
plt.xlabel('Re(s)')
plt.ylabel('Im(s)')
plt.legend()
plt.axis('equal')

# Gráficos para N = 9 (orden impar)
N9 = 9
poles_9 = butterworth_poles(N9)
real_9 = [p.real for p in poles_9]
imag_9 = [p.imag for p in poles_9]

plt.subplot(1, 2, 2)
plt.plot(circle_x, circle_y, 'b-', label='Círculo unitario')
plt.plot(real_9, imag_9, 'rx', label='Polos')
plt.plot([real_9[i] for i in range(0, 2*N9, 2)], [imag_9[i] for i in range(0, 2*N9, 2)], 'bo', label='Polos estables')
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(True)
plt.title(f'Ubicación de polos para N = {N9}')
plt.xlabel('Re(s)')
plt.ylabel('Im(s)')
plt.legend()
plt.axis('equal')

# Ajustar el layout y mostrar el gráfico
plt.tight_layout()
plt.show()

# Opcional: Imprimir los polos para verificar
print(f"Polos para N = {N8}: {poles_8}")
print(f"Polos estables para N = {N8}: {[poles_8[i] for i in range(0, 2*N8, 2)]}")
print(f"Polos para N = {N9}: {poles_9}")
print(f"Polos estables para N = {N9}: {[poles_9[i] for i in range(0, 2*N9, 2)]}")