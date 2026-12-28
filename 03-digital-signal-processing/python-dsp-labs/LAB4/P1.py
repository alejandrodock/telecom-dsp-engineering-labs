import numpy as np
import matplotlib.pyplot as plt

def gibbs_phenomenon(fc, N):
    """
    Visualiza el fenómeno de Gibbs en filtros FIR truncados.
    
    Parámetros:
    fc (float): Frecuencia de corte normalizada (0 < fc < 0.5)
    N (int): Longitud del filtro (número de coeficientes)
    """
    
    # Generación de la respuesta al impulso del filtro ideal (sinc)
    n = np.arange(-N//2, N//2 + 1)  # Simetría alrededor de n=0
    h = 2 * fc * np.sinc(2 * fc * n)  # Fórmula teórica del filtro ideal
    
    # Respuesta en frecuencia ideal (escalón rectangular)
    w = np.linspace(-0.5, 0.5, 1000)  # Eje de frecuencia normalizada
    H_ideal = np.where(np.abs(w) <= fc, 1, 0)  # Filtro paso bajo ideal
    
    # FFT del filtro truncado (simula la respuesta real)
    H_real = np.fft.fftshift(np.fft.fft(h, 1000))  # FFT de 1000 puntos
    
    # Configuración de gráficos
    fig, axs = plt.subplots(2, 2, figsize=(10, 6))
    
    # Gráfica 1: Respuesta al impulso para N original
    axs[0,0].stem(n, h)
    axs[0,0].set_title(f'Respuesta al impulso (N={N})')
    axs[0,0].set_xlabel('Muestras (n)')
    
    # Gráfica 2: Respuesta en frecuencia comparativa
    axs[0,1].plot(w, H_ideal, 'k', label='Ideal')
    axs[0,1].plot(w, np.abs(H_real), 'r', label='Real')
    axs[0,1].set_title('Respuesta en frecuencia')
    axs[0,1].set_ylabel(r'$|H(e^{j\omega})|$')  # Notación LaTeX cruda
    axs[0,1].legend()
    
    # Repite el proceso para N aumentado (muestra efecto de longitud)
    N2 = 2*N - 1
    n2 = np.arange(-N2//2, N2//2 + 1)
    h2 = 2 * fc * np.sinc(2 * fc * n2)
    H_real2 = np.fft.fftshift(np.fft.fft(h2, 1000))
    
    # Gráficas inferiores (misma estructura que superiores)
    axs[1,0].stem(n2, h2)
    axs[1,0].set_title(f'Respuesta al impulso (N={N2})')
    
    axs[1,1].plot(w, H_ideal, 'k')
    axs[1,1].plot(w, np.abs(H_real2), 'r')
    
    plt.tight_layout()
    plt.show()

# Demo con parámetros típicos (observar oscilaciones ~9% en picos)
gibbs_phenomenon(fc=0.2, N=21)