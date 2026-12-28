import numpy as np
import matplotlib.pyplot as plt

n = np.arange(0, 10)  # Valores discretos de n
n_cont = np.linspace(0, 10, 200)  # Valores continuos para una curva suave

y_n = (-1)**n * 2.0**(1 - n)  

envolvente_sup = 2.0**(1 - n_cont)
envolvente_inf = -2.0**(1 - n_cont)

plt.stem(n, y_n, basefmt=" ", markerfmt="bo", linefmt="b")  # Gráfico de puntos
plt.plot(n_cont, envolvente_sup, 'c', linestyle='dashed', linewidth=1.5)
plt.plot(n_cont, envolvente_inf, 'c', linestyle='dashed', linewidth=1.5)
plt.xlabel('n')
plt.ylabel('y[n]')
plt.title('Infinite Impulse Response - IIR')
plt.legend()
plt.grid(True)
plt.show()