import numpy as np
import matplotlib.pyplot as plt

#definir el eje del tiempo
t = np.linspace(0,80,10) # de 0 a 80 horas en 10 puntos
#definir parametros
A0 = 400
T = 24

# ecuacion de decaimiento radiactivo
A = A0 *np.exp(-t/T)

# graficar las caracteristicas
plt.plot(t,A)
plt.xlabel('Tiempo en horas')
plt.ylabel('cuentas por segundo')
plt.title('decaimiento radiactivo')
plt.grid(True)
plt.show()
